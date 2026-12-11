"""Conformance tests for wellmanifest/menu."""

from __future__ import annotations

import copy
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "standard"))

import menu_check  # noqa: E402


class MenuCheckTest(unittest.TestCase):
    def setUp(self):
        self.example = menu_check.load_config(ROOT / "examples" / "oqlos-menu.json")
        self.icons = ROOT / "icons"

    def assertFinding(self, candidate, code, icons=None):
        findings = menu_check.check_config(candidate, icons or self.icons)
        self.assertTrue(any(entry["code"] == code for entry in findings), findings)

    def test_reference_menu_is_conformant(self):
        self.assertEqual(menu_check.check_config(self.example, self.icons), [])

    def test_emoji_is_rejected(self):
        candidate = copy.deepcopy(self.example)
        candidate["items"][0]["labelKey"] = "\U0001F4CA"
        self.assertFinding(candidate, "MENU-EMOJI")

    def test_missing_icon_is_rejected(self):
        candidate = copy.deepcopy(self.example)
        candidate["items"][0]["icon"] = "missing-icon"
        self.assertFinding(candidate, "MENU-ICON-MISSING")

    def test_duplicate_item_id_is_rejected(self):
        candidate = copy.deepcopy(self.example)
        candidate["items"][1]["id"] = candidate["items"][0]["id"]
        self.assertFinding(candidate, "MENU-ITEM-ID")

    def test_invalid_orientation_and_toggle_are_rejected(self):
        candidate = copy.deepcopy(self.example)
        candidate["orientation"] = "diagonal"
        self.assertFinding(candidate, "MENU-ORIENTATION")
        candidate = copy.deepcopy(self.example)
        candidate.pop("toggle")
        self.assertFinding(candidate, "MENU-TOGGLE")

    def test_unknown_override_id_is_rejected(self):
        candidate = copy.deepcopy(self.example)
        candidate["roleOverrides"]["operator"]["hide"] = ["not-a-menu-item"]
        self.assertFinding(candidate, "MENU-OVERRIDES")

    def test_missing_group_label_is_rejected(self):
        candidate = copy.deepcopy(self.example)
        candidate["groupLabels"].pop("motion")
        self.assertFinding(candidate, "MENU-GROUP-LABEL")

    def test_icon_contract(self):
        with tempfile.TemporaryDirectory() as name:
            icons = Path(name) / "icons"
            shutil.copytree(self.icons, icons)
            (icons / "status.svg").write_text('<svg viewBox="0 0 24 24" fill="#fff"><path d="M0 0"/></svg>')
            self.assertFinding(self.example, "MENU-ICON-HARDCOLOR", icons)
            (icons / "status.svg").write_text('<svg viewBox="0 0 24 24"><path d="M0 0"/></svg>')
            self.assertFinding(self.example, "MENU-ICON-COLOR", icons)
            (icons / "status.svg").write_text('<svg viewBox="0 0 32 32"><path d="M0 0" fill="currentColor"/></svg>')
            self.assertFinding(self.example, "MENU-ICON-VIEWBOX", icons)

    def test_self_test(self):
        menu_check.self_test()


if __name__ == "__main__":
    unittest.main()
