"""Smoke tests for the bundled scripts of each plugin. Standard library only."""
import json
import os
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIX = os.path.join(ROOT, "tests", "fixtures")
LEAK = os.path.join(ROOT, "plugins", "leak-audit", "skills", "leak-audit")
BRIEF = os.path.join(ROOT, "plugins", "seo-brief", "skills", "seo-brief")
HUM = os.path.join(ROOT, "plugins", "seo-humanizer", "skills")


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def run(args, cwd):
    return subprocess.run([sys.executable] + args, cwd=cwd, capture_output=True, text=True, timeout=60)


class Manifests(unittest.TestCase):
    def test_marketplace_entries_match_plugins(self):
        m = load(os.path.join(ROOT, ".claude-plugin", "marketplace.json"))
        self.assertEqual(m["name"], "blackcat-seo")
        for p in m["plugins"]:
            path = os.path.join(ROOT, p["source"])
            manifest = load(os.path.join(path, ".claude-plugin", "plugin.json"))
            self.assertEqual(manifest["name"], p["name"])
            self.assertTrue(os.listdir(os.path.join(path, "skills")))

    def test_every_skill_has_front_matter(self):
        for dirpath, _, files in os.walk(os.path.join(ROOT, "plugins")):
            if "SKILL.md" in files:
                head = read(os.path.join(dirpath, "SKILL.md")).split("---")[1]
                self.assertIn("name: " + os.path.basename(dirpath), head)
                self.assertIn("description: ", head)


class LeakAudit(unittest.TestCase):
    def test_lookup_known_attribute(self):
        r = run(["scripts/lookup.py", "siteAuthority"], LEAK)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("leak-atlas/#siteAuthority", r.stdout)

    def test_lookup_unknown_attribute_fails(self):
        self.assertEqual(run(["scripts/lookup.py", "domainAuthority"], LEAK).returncode, 1)

    def test_checklists_cite_only_atlas_ids(self):
        import re
        ids = {a["id"] for a in load(os.path.join(LEAK, "references", "atlas.json"))["attributs"]}
        for name in ("checklist.en.md", "checklist.fr.md"):
            text = read(os.path.join(LEAK, "references", name))
            cited = set(re.findall(r"leak-atlas/#([A-Za-z.]+)\)", text))
            self.assertTrue(cited)
            self.assertEqual(cited - ids, set(), name)

    def test_page_check_fixture(self):
        r = run(["scripts/page_check.py", os.path.join(FIX, "article.fr.html"), "--url",
                 "https://www.climatique-nord.example/blog/thermopompe-grand-froid", "--json"], LEAK)
        self.assertEqual(r.returncode, 0, r.stderr)
        d = json.loads(r.stdout)
        self.assertEqual(len(d["h1"]), 1)
        self.assertIn("Julie Martin", d["authors"])
        self.assertEqual(d["images_without_alt"], 1)


class SeoBrief(unittest.TestCase):
    def test_examples_validate(self):
        r = run(["-m", "seomd", "--strict", "../references/examples", "../references/template.md"],
                os.path.join(BRIEF, "scripts"))
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


class Humanizer(unittest.TestCase):
    def test_both_skills_score_the_example(self):
        for skill in ("humanize", "humanize-fr"):
            r = run([os.path.join("scripts", "scan.py"), "--json", os.path.join(FIX, "fr-avant.md")],
                    os.path.join(HUM, skill))
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertLess(json.loads(r.stdout)["score"], 40)


if __name__ == "__main__":
    unittest.main()
