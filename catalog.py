"""Install a recursive selection from the catalog, preserving canonical paths."""
import argparse
import json
import os
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILLS = ROOT / "skills"


def fail(message):
    raise SystemExit(message)


def inventory():
    skills, groups = {}, {}
    for entry in sorted(SKILLS.rglob("SKILL.md")):
        source = entry.parent
        name = source.name
        if name in skills:
            fail(f"Duplicate skill name: {name}")
        skills[name] = source
        for parent in source.relative_to(SKILLS).parents:
            if parent != Path("."):
                groups.setdefault(parent.as_posix(), set()).add(name)
    for branch, names in json.loads((ROOT / "collections.json").read_text()).items():
        if branch not in groups or set(names) - skills.keys():
            fail(f"Invalid collection: {branch}")
        for key in groups:
            if branch == key or branch.startswith(key + "/"):
                groups[key].update(names)
    groups["all"] = set(skills)
    return skills, groups


def select(categories, skills, groups):
    selected = set()
    for raw in categories or ["all"]:
        key = "-".join(raw.lower().replace("_", " ").split()).strip("/")
        matches = [g for g in groups if g.split("/")[-1] == key]
        if key in groups:
            selected.update(groups[key])
        elif len(matches) == 1:
            selected.update(groups[matches[0]])
        elif key in skills:
            selected.add(key)
        else:
            fail(f"Unknown or ambiguous selection {raw!r}. Run --list.")
    return sorted(selected)


def validate_path(base, path):
    current = base
    for part in path.relative_to(base).parts:
        current /= part
        if current.is_symlink() or (current != path and current.exists() and not current.is_dir()):
            fail(f"Unsafe destination: {current}")


def contents(folder):
    result = {}
    for file in folder.rglob("*"):
        if file.is_symlink():
            fail(f"Refusing symlink: {file}")
        if not file.is_dir():
            if not file.is_file():
                fail(f"Unexpected file type: {file}")
            result[file.relative_to(folder)] = file.read_bytes()
    return result


def instructions(target, template):
    doc = target / "AGENTS.md"
    validate_path(target, doc)
    if doc.exists() and not doc.is_file():
        fail(f"Invalid instructions file: {doc}")
    block = (ROOT / "workflows" / template).read_text().replace("@CATALOG@", str(ROOT)).strip()
    start, end = block.splitlines()[0], block.splitlines()[-1]
    old = doc.read_bytes() if doc.exists() else b""
    text = old.decode()
    if start in text or end in text:
        if text.count(start) != 1 or text.count(end) != 1 or block not in text:
            fail(f"Existing managed instructions differ in {doc}. Review before merging.")
        return None
    return doc, old + (b"\n\n" if old else b"") + block.encode() + b"\n"


def write_doc(change):
    if change:
        doc, data = change
        doc.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=doc.parent, delete=False) as tmp:
            tmp.write(data)
        if doc.exists():
            shutil.copymode(doc, tmp.name)
        os.replace(tmp.name, doc)
        print("Updated", doc)


def install(target, skills, names, interview=False, dry=False):
    dest = target / ".agents" / "skills"
    validate_path(target, dest)
    if not target.is_dir() or (dest.exists() and not dest.is_dir()):
        fail(f"Invalid project or skills directory: {target}")
    if target == ROOT or SKILLS in target.parents or target == SKILLS:
        fail("Choose a project outside the catalog skills tree.")
    existing = {}
    for entry in dest.rglob("SKILL.md"):
        existing.setdefault(entry.parent.name, []).append(entry.parent)
    pending = []
    for name in names:
        source = skills[name]
        data = contents(source)
        output = dest / source.relative_to(SKILLS)
        validate_path(target, output)
        previous = existing.get(name, [])
        flat = dest / name
        if flat.is_symlink() or (flat.exists() and flat not in previous):
            fail(f"Conflicting flat installation: {flat}")
        if previous or output.exists():
            if len(previous) != 1 or (output.exists() and output != previous[0]) or contents(previous[0]) != data:
                fail(f"Conflicting installation of {name}. No skills copied.")
            continue
        pending.append((source, output))
    change = instructions(target, "interview-AGENTS.md") if interview else None
    for source, output in pending:
        if not dry:
            shutil.copytree(source, output)
        print("Would install" if dry else "Installed", output.relative_to(target))
    if not dry:
        write_doc(change)
    print(f"{len(names)} selected, {len(pending)} new, {len(names)-len(pending)} already present.")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("project", nargs="?", type=Path)
    p.add_argument("-c", "--category", action="append", help="branch, unique short name, skill or all. Repeat to combine.")
    p.add_argument("--list", action="store_true")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--global-agents", action="store_true", help="append the personal Codex workflow block only")
    args = p.parse_args()
    if args.global_agents:
        if args.project or args.category or args.list or args.dry_run:
            p.error("Use --global-agents by itself.")
        home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser()
        if home.is_symlink():
            fail(f"Refusing symlink: {home}")
        if (home / "AGENTS.override.md").exists():
            fail("AGENTS.override.md may shadow the global file. Review it first.")
        write_doc(instructions(home, "global-AGENTS.md"))
        print("Global instructions ready in", home)
        return
    skills, groups = inventory()
    if args.list:
        for key, names in sorted(groups.items()):
            print(f"{key} ({len(names)})  " + ", ".join(sorted(names)))
        return
    names = select(args.category, skills, groups)
    install((args.project or Path.cwd()).resolve(), skills, names,
            interview=not args.category, dry=args.dry_run)


if __name__ == "__main__":
    main()
