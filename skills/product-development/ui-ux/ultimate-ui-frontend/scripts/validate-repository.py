#!/usr/bin/env python3
"""Validate internal links, metadata schemas, SKILL.md frontmatter, submodules, and doc hygiene."""
from __future__ import annotations

import configparser
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_RESOURCE_KEYS = {
    "id",
    "name",
    "category",
    "type",
    "source",
    "entrypoint",
    "use_when",
    "skip_when",
    "integration",
    "verified_commit",
    "verification_status",
    "license",
    "local_reference",
}

SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
HTML_ATTR_RE = re.compile(r"""(?:href|src)=["']([^"']+)["']""")
PLACEHOLDER_RE = re.compile(r"\b(?:TODO|TBD|FIXME|lorem ipsum)\b", re.IGNORECASE)
AT_HANDLE_RE = re.compile(r"(?<![A-Za-z0-9._/`-])@([A-Za-z0-9_]{2,})(?![A-Za-z0-9_/-])")
ALLOWED_AT_TOKENS = {
    "theme",
    "media",
    "supports",
    "container",
    "property",
    "keyframes",
    "font",
    "cult",
    "skiper",
    "heydamir",
}

errors: list[str] = []
warnings: list[str] = []


def is_ignored_path(path: Path) -> bool:
    parts = path.relative_to(ROOT).parts
    return ".git" in parts or (len(parts) >= 2 and parts[0] == "upstream" and parts[1] == "ui-frontend")


def strip_code_blocks(text: str) -> str:
    text = re.sub(r"```[\s\S]*?```", "", text)
    text = re.sub(r"`[^`\n]+`", "", text)
    return text


def check_directories_and_placeholders() -> None:
    for path in sorted(ROOT.rglob("*")):
        if is_ignored_path(path):
            continue
        if path.is_dir():
            if not (path / "README.md").is_file():
                errors.append(f"Missing README.md in directory: {path.relative_to(ROOT)}")
            continue

        if path.suffix in {".md", ".json", ".html", ".css", ".js", ".py"}:
            content = path.read_text(encoding="utf-8")
            if len(content.strip()) < 40 and path.name != ".gitignore":
                errors.append(f"Near-empty file (<40 chars): {path.relative_to(ROOT)}")
            if path.name != "validate-repository.py" and path.name != "SOURCE_REGISTRY.md":
                if PLACEHOLDER_RE.search(strip_code_blocks(content)):
                    errors.append(f"Placeholder marker (TODO/TBD/FIXME/lorem) in: {path.relative_to(ROOT)}")

            if path.suffix == ".md" and path.name not in {"SOURCE_REGISTRY.md", "LICENSES.md"}:
                prose = strip_code_blocks(content)
                for match in AT_HANDLE_RE.finditer(prose):
                    handle = match.group(1).lower()
                    if handle not in ALLOWED_AT_TOKENS:
                        warnings.append(f"Unexpected @handle '@{match.group(1)}' in {path.relative_to(ROOT)}")


def parse_frontmatter(md_text: str) -> dict[str, str] | None:
    if not md_text.startswith("---\n"):
        return None
    end = md_text.find("\n---\n", 4)
    if end == -1:
        return None
    raw = md_text[4:end]
    data: dict[str, str] = {}
    current_key = None
    for line in raw.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith("  ") and current_key:
            continue
        if ":" in line:
            key, val = line.split(":", 1)
            current_key = key.strip()
            data[current_key] = val.strip().strip('"').strip("'")
    return data


def check_skills() -> set[str]:
    found_skills: set[str] = set()
    for skill_file in sorted(ROOT.rglob("SKILL.md")):
        if is_ignored_path(skill_file):
            continue
        rel = skill_file.relative_to(ROOT)
        parent_name = skill_file.parent.name
        fm = parse_frontmatter(skill_file.read_text(encoding="utf-8"))
        if not fm:
            errors.append(f"Missing or malformed YAML frontmatter: {rel}")
            continue
        name = fm.get("name", "")
        desc = fm.get("description", "")
        if not name:
            errors.append(f"Missing required 'name' in frontmatter: {rel}")
        else:
            if len(name) > 64 or not SKILL_NAME_RE.match(name):
                errors.append(f"Invalid skill name '{name}' in {rel}")
            if name != parent_name:
                errors.append(f"Skill name '{name}' does not match parent directory '{parent_name}' in {rel}")
            if name in found_skills:
                errors.append(f"Duplicate local skill name '{name}'")
            found_skills.add(name)
        if not desc or len(desc) > 1024:
            errors.append(f"Invalid or missing 'description' (1-1024 chars) in {rel}")
    return found_skills


def check_json_files(found_skills: set[str]) -> None:
    parsed: dict[str, object] = {}
    for jf in sorted(ROOT.rglob("*.json")):
        if is_ignored_path(jf):
            continue
        rel = str(jf.relative_to(ROOT))
        try:
            parsed[rel] = json.loads(jf.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {rel}: {exc}")
            return

    res_doc = parsed.get("index/resource-index.json")
    if not isinstance(res_doc, dict) or not isinstance(res_doc.get("resources"), list):
        errors.append("index/resource-index.json must contain a 'resources' array")
    else:
        seen_ids: set[str] = set()
        for entry in res_doc["resources"]:
            missing = REQUIRED_RESOURCE_KEYS - set(entry.keys())
            if missing:
                errors.append(f"Resource '{entry.get('id', '?')}' missing keys: {sorted(missing)}")
            rid = entry.get("id")
            if rid in seen_ids:
                errors.append(f"Duplicate resource id '{rid}' in index/resource-index.json")
            seen_ids.add(rid)
            if entry.get("verification_status") == "pending":
                errors.append(f"Resource '{rid}' still has verification_status='pending'")
            if entry.get("verification_status") == "verified" and not entry.get("use_when"):
                errors.append(f"Verified resource '{rid}' has empty 'use_when'")
            if not entry.get("skip_when"):
                errors.append(f"Resource '{rid}' has empty 'skip_when'")
            local_ref = entry.get("local_reference")
            if local_ref and not (ROOT / local_ref).exists():
                errors.append(f"Missing local_reference '{local_ref}' for resource '{rid}'")

    readme_text = (ROOT / "README.md").read_text(encoding="utf-8")
    for top_dir in sorted(ROOT.iterdir()):
        if top_dir.is_dir() and not is_ignored_path(top_dir) and top_dir.name != ".git":
            if f"{top_dir.name}/" not in readme_text:
                errors.append(f"Top-level directory '{top_dir.name}/' not listed in root README.md")

    skill_doc = parsed.get("index/skill-index.json")
    if not isinstance(skill_doc, dict):
        errors.append("index/skill-index.json missing or not an object")
    else:
        indexed_local = {s["name"]: s for s in skill_doc.get("local_skills", [])}
        if set(indexed_local.keys()) != found_skills:
            errors.append(
                f"Skill index mismatch: indexed={sorted(indexed_local)} vs disk={sorted(found_skills)}"
            )
        for s in skill_doc.get("local_skills", []):
            if not (ROOT / s["path"]).is_file():
                errors.append(f"Indexed skill path missing: {s['path']}")
        for g in skill_doc.get("domain_guides", []):
            gp = ROOT / g["path"]
            if not gp.is_file():
                errors.append(f"Indexed domain guide missing: {g['path']}")
            elif not parse_frontmatter(gp.read_text(encoding="utf-8")):
                errors.append(f"Domain guide missing YAML frontmatter: {g['path']}")
        for s in skill_doc.get("upstream_skills", []):
            loc = s.get("location", "")
            if not loc.startswith("http") and not (ROOT / loc).exists():
                errors.append(f"Upstream skill path missing: {loc}")

    schema = parsed.get("preferences/schema.json")
    example = parsed.get("preferences/design-preferences.example.json")
    if isinstance(schema, dict) and isinstance(example, dict):
        props = schema.get("properties", {})
        for req_key in schema.get("required", []):
            if req_key not in example:
                errors.append(f"Example preferences missing required schema field '{req_key}'")
        for k, v in example.items():
            if k not in props and schema.get("additionalProperties") is False:
                errors.append(f"Example preferences has unknown field '{k}'")
            elif k in props and "enum" in props[k] and v not in props[k]["enum"]:
                errors.append(f"Example preferences '{k}={v}' not in enum {props[k]['enum']}")


def resolve_local_target(source_file: Path, raw_target: str) -> None:
    target = unquote(raw_target.strip().split()[0])
    if not target or target.startswith(("http://", "https://", "mailto:", "tel:", "#")):
        return
    clean_path = target.split("#", 1)[0].split("?", 1)[0]
    if not clean_path:
        return
    resolved = (source_file.parent / clean_path).resolve()
    try:
        resolved.relative_to(ROOT.resolve())
    except ValueError:
        errors.append(f"Relative path escapes repository root in {source_file.relative_to(ROOT)}: {raw_target}")
        return
    if not resolved.exists():
        errors.append(f"Broken link in {source_file.relative_to(ROOT)}: {raw_target}")


def check_links() -> None:
    for md in sorted(ROOT.rglob("*.md")):
        if is_ignored_path(md):
            continue
        text = re.sub(r"```[\s\S]*?```", "", md.read_text(encoding="utf-8"))
        text = re.sub(r"`[^`\n]+`", "", text)
        for match in MD_LINK_RE.finditer(text):
            resolve_local_target(md, match.group(1))

    for html in sorted((ROOT / "gallery").rglob("*.html")):
        text = html.read_text(encoding="utf-8")
        for match in HTML_ATTR_RE.finditer(text):
            resolve_local_target(html, match.group(1))


def check_textures_and_submodules() -> None:
    styles_dir = ROOT / "backgrounds-and-textures" / "styles"
    style_files = sorted(styles_dir.glob("[0-9][0-9]-*.md"))
    if len(style_files) != 22:
        errors.append(f"Expected 22 background style files, found {len(style_files)}")
    guide = (ROOT / "backgrounds-and-textures" / "selection-guide.md").read_text(encoding="utf-8")
    for sf in style_files:
        if sf.name not in guide:
            errors.append(f"Background style {sf.name} not referenced in selection-guide.md")

    gitmodules = ROOT / ".gitmodules"
    if gitmodules.is_file():
        cp = configparser.ConfigParser()
        cp.read(gitmodules)
        sub_paths = [cp[sec].get("path") for sec in cp.sections() if sec.startswith("submodule ")]
        if "upstream/ui-frontend" not in sub_paths:
            errors.append("Submodule 'upstream/ui-frontend' missing from .gitmodules")

    manifest_path = ROOT / "references" / "upstream-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    pinned = manifest.get("submodules", [{}])[0].get("pinned_commit", "")
    if not re.fullmatch(r"[0-9a-f]{40}", pinned):
        errors.append(f"Invalid upstream pinned_commit in upstream-manifest.json: '{pinned}'")
    if (ROOT / "upstream" / "ui-frontend" / "README.md").is_file():
        res = subprocess.run(
            ["git", "-C", str(ROOT / "upstream" / "ui-frontend"), "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
        )
        if res.returncode == 0 and res.stdout.strip() != pinned:
            errors.append(
                f"Submodule HEAD {res.stdout.strip()} differs from manifest pinned_commit {pinned}"
            )


def main() -> int:
    check_directories_and_placeholders()
    found_skills = check_skills()
    check_json_files(found_skills)
    check_links()
    check_textures_and_submodules()

    print(f"Validation summary: {len(errors)} error(s), {len(warnings)} warning(s)")
    for w in warnings:
        print(f"  WARN: {w}")
    for e in errors:
        print(f"  ERROR: {e}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
