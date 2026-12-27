#!/usr/bin/env python3
"""Verify or refresh local skill discovery metadata against index/skill-index.json."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def parse_frontmatter(md_text: str) -> dict[str, str]:
    if not md_text.startswith("---\n"):
        return {}
    end = md_text.find("\n---\n", 4)
    if end == -1:
        return {}
    data: dict[str, str] = {}
    for line in md_text[4:end].splitlines():
        if ":" in line and not line.startswith("  "):
            k, v = line.split(":", 1)
            data[k.strip()] = v.strip().strip('"').strip("'")
    return data


def discover_local_skills() -> list[dict[str, str]]:
    items: list[dict[str, str]] = []
    for skill_md in sorted(ROOT.rglob("SKILL.md")):
        rel = skill_md.relative_to(ROOT)
        if "upstream" in rel.parts or ".git" in rel.parts:
            continue
        fm = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        items.append(
            {
                "name": fm.get("name", skill_md.parent.name),
                "path": str(rel),
                "category": rel.parts[0],
                "description": fm.get("description", ""),
            }
        )
    return items


def main() -> int:
    parser = argparse.ArgumentParser(description="Check or sync index/skill-index.json local skill entries.")
    parser.add_argument("--check", action="store_true", help="Exit non-zero if local skills differ from skill-index.json.")
    parser.add_argument("--write", action="store_true", help="Update paths/categories in skill-index.json for discovered skills.")
    args = parser.parse_args()

    index_path = ROOT / "index" / "skill-index.json"
    data = json.loads(index_path.read_text(encoding="utf-8"))
    discovered = discover_local_skills()
    existing_by_name = {s["name"]: s for s in data.get("local_skills", [])}

    disc_names = {d["name"] for d in discovered}
    idx_names = set(existing_by_name.keys())
    guide_files = sorted(ROOT.rglob("GUIDE.md"))
    existing_guides = {g["name"]: g for g in data.get("domain_guides", [])}

    if args.check:
        mismatches = []
        if disc_names != idx_names:
            mismatches.append(f"Name mismatch: disk={sorted(disc_names)} vs index={sorted(idx_names)}")
        for d in discovered:
            ex = existing_by_name.get(d["name"])
            if ex and ex.get("path") != d["path"]:
                mismatches.append(f"Path mismatch for {d['name']}: {ex.get('path')} vs {d['path']}")
        disc_guide_names = {g.parent.name for g in guide_files}
        if disc_guide_names != set(existing_guides.keys()):
            mismatches.append(f"Guide mismatch: disk={sorted(disc_guide_names)} vs index={sorted(existing_guides)}")
        for g in guide_files:
            ex_g = existing_guides.get(g.parent.name)
            if ex_g and ex_g.get("path") != str(g.relative_to(ROOT)):
                mismatches.append(f"Guide path mismatch for {g.parent.name}: {ex_g.get('path')} vs {g.relative_to(ROOT)}")
        if mismatches:
            for m in mismatches:
                print("ERROR:", m)
            return 1
        print(
            f"Index check passed: {len(discovered)} packaged skill, "
            f"{len(guide_files)} domain guides, "
            f"{len(data.get('upstream_skills', []))} upstream skills, "
            f"{len(list((ROOT / 'backgrounds-and-textures' / 'styles').glob('[0-9][0-9]-*.md')))} surface treatments, "
            f"{len(list((ROOT / 'product-patterns').glob('*.md'))) - 1} product playbooks."
        )
        return 0

    if args.write:
        updated = []
        for d in discovered:
            entry = existing_by_name.get(d["name"], {"use_when": [], "skip_when": [], "delegates_to": [], "role": "specialized-skill"})
            entry["name"] = d["name"]
            entry["path"] = d["path"]
            entry["category"] = d["category"]
            updated.append(entry)
        data["local_skills"] = updated
        index_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        print(f"Updated {index_path.relative_to(ROOT)} with {len(updated)} local skills.")
        return 0

    print(json.dumps({"local_skills": discovered}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
