import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from catalog import ROOT, SKILLS, inventory, select


class CatalogTests(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.project = Path(d.name)
        self.env = dict(os.environ, CODEX_HOME=str(self.project / ".codex"))

    def run_tool(self, *args, ok=True):
        p = subprocess.run([ROOT / "install.sh", *args], cwd=self.project, env=self.env,
                           capture_output=True, text=True)
        self.assertEqual(p.returncode == 0, ok, p.stdout + p.stderr)
        return p.stdout

    def test_all_branches(self):
        skills, groups = inventory()
        self.assertEqual(len(skills), 40)
        for key in groups:
            folder = self.project / key.replace("/", "-")
            folder.mkdir()
            self.run_tool("-c", key, folder)
            self.assertEqual(select([key.split("/")[-1]], skills, groups), sorted(groups[key]))
            files = list((folder / ".agents/skills").rglob("SKILL.md"))
            self.assertEqual(len(files), len(groups[key]))
            for name in groups[key]:
                source = skills[name]
                for f in source.rglob("*"):
                    if f.is_file():
                        self.assertEqual((folder / ".agents" / f.relative_to(ROOT)).read_bytes(), f.read_bytes())
            self.assertFalse((folder / "AGENTS.md").exists())

    def test_mixed_repeat_and_conflicts(self):
        self.run_tool("-c", "Product Development", "--dry-run")
        self.run_tool("-c", "learning", "-c", "typo", ok=False)
        self.assertFalse((self.project / ".agents").exists())
        self.run_tool("-c", "code-review", "-c", "pull-requests")
        self.assertEqual(len(list(self.project.rglob("prepare-pr/SKILL.md"))), 1)
        self.assertIn("0 new,", self.run_tool("-c", "code-review"))
        next(self.project.rglob("prepare-pr/SKILL.md")).write_text("local")
        self.run_tool("-c", "product-development", ok=False)
        self.assertFalse(list(self.project.rglob("build/SKILL.md")))

    def test_global_and_legacy(self):
        for doc, args in [(self.project / ".codex/AGENTS.md", ["--global-agents"]),
                          (self.project / "AGENTS.md", [])]:
            doc.parent.mkdir(exist_ok=True)
            doc.write_text("Keep my settings.")
            self.run_tool(*args)
            first = doc.read_text()
            self.assertTrue(first.startswith("Keep my settings."))
            self.assertNotIn("@CATALOG@", first)
            self.run_tool(*args)
            self.assertEqual(doc.read_text(), first)
            doc.write_text(first.replace("BEGIN", "EDITED"))
            self.run_tool(*args, ok=False)

    def test_symlinks(self):
        root = self.project / ".agents/skills"
        root.mkdir(parents=True)
        (root / "learning").symlink_to(self.project)
        self.run_tool("-c", "learning", ok=False)
        self.assertFalse((self.project / "lessons").exists())

    def test_frontend(self):
        skills, groups = inventory()
        self.assertEqual(groups["product-development/frontend"], {"design", "redesign"})
        self.assertTrue({"design", "redesign"} <= groups["product-development"])
        self.run_tool("-c", "frontend")
        previews = []
        for letter in "ABC":
            draft = self.project / (letter + ".html")
            draft.write_text(f"<title>{letter} &amp; details</title><p>Example</p>")
            previews.append(draft)
        boards = []
        for name in ("design", "redesign"):
            folder = self.project / ".agents" / skills[name].relative_to(ROOT)
            out = self.project / (name + ".html")
            cmd = [sys.executable, folder / "scripts/compare.py", *previews, "-o", out]
            subprocess.run(cmd, check=True)
            page = out.read_text()
            self.assertEqual(page.count("<iframe sandbox"), 3)
            self.assertIn("A &amp; details", page)
            self.assertIn("BIN0806/ultimate-ui-frontend", (folder / "SKILL.md").read_text())
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
            boards.append(page)
        self.assertEqual(*boards)

    def test_docs(self):
        for f in ("README.md", "SKILLS.md", "skills/README.md"):
            path = ROOT / f
            for link in re.findall(r'\]\(([^)]+)\)', path.read_text()):
                if not link.startswith(("http", "#")):
                    self.assertTrue((path.parent / link.split("#")[0]).exists(), link)
        for source in json.loads((ROOT / "sources.json").read_text())["sources"]:
            self.assertTrue((ROOT / source["license"]).exists())
        for path, sha in json.loads((ROOT / "docs/security-manifest.json").read_text())["files"].items():
            self.assertEqual(hashlib.sha256((ROOT / path).read_bytes()).hexdigest(), sha)
        for entry in SKILLS.rglob("SKILL.md"):
            self.assertIn(str(entry.relative_to(ROOT)), (ROOT / "SKILLS.md").read_text())


if __name__ == "__main__":
    unittest.main()
