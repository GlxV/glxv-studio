"""Offline checks for structural and translation boundaries."""
import tempfile
import unittest
from pathlib import Path

from validate import ROOT, compare, links, load, skill_info, unique


class Validation(unittest.TestCase):
    def test_duplicate_identifier(self):
        skill = next(ROOT.glob("plugins/*/skills/*"))
        with self.assertRaisesRegex(ValueError, "duplicate"):
            skill_info(skill, {skill.name})

    def test_duplicate_key(self):
        with self.assertRaises(ValueError):
            unique([("version", "1"), ("version", "2")])

    def test_link_scope(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            doc = root / "guide.md"
            for url in ("missing.md", "../", "%2e%2e/"):
                doc.write_text(f"[test]({url})", encoding="utf8")
                with self.assertRaises(ValueError):
                    links(doc, root)

    def test_drift(self):
        for key in ("script.py", "manifest", "metadata"):
            with self.subTest(key=key), self.assertRaises(ValueError):
                compare(("en", {key: "1"}), ("pt-br", {key: "2"}))
        with self.assertRaises(ValueError):
            compare(("en", {"file": None}), ("pt-br", {}))

    def test_declared_sources(self):
        for item in load(ROOT / ".agents/plugins/marketplace.json")["plugins"]:
            path = ROOT / item["source"]["path"]
            self.assertEqual(load(path / ".codex-plugin/plugin.json")["name"], item["name"])
