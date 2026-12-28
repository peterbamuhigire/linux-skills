import unittest
from pathlib import Path
from workspace_plan import plan


class Selection(unittest.TestCase):
    def setUp(self):
        self.sheet = dict(as_of="2026-01-04T00:00:00Z", hours=72,
                          selected={"Skills": ["demo/tool"]}, sites=[],
                          repositories=[dict(full_name="demo/tool", group="Skills",
                                             website=False, pushed_at="2026-01-01T00:00:00Z")])

    def test_android_baseline_survives_empty_selection(self):
        self.sheet["selected"] = {}
        self.assertEqual(list(plan(self.sheet)), [])
        guide = Path(__file__).resolve().parents[1] / "01-provisioning-and-bootstrap/linux-server-provisioning/workspace.md"
        instructions = guide.read_text(encoding="utf-8")
        for term in ("including when no mobile", "Android Studio is optional", "adb version",
                     "ANDROID_HOME", "android.jar", "aapt2 version"):
            self.assertIn(term, instructions)

    def test_boundary(self):
        self.assertEqual(list(plan(self.sheet)), ["demo/tool"])
        self.sheet["hours"] = 71
        self.assertFalse(list(plan(self.sheet)))

    def test_missing_date_and_exclusion(self):
        self.sheet["repositories"][0]["pushed_at"] = None
        self.assertFalse(list(plan(self.sheet)))
        self.sheet["age_exempt"] = ["demo/tool"]
        self.assertEqual(list(plan(self.sheet)), ["demo/tool"])
        self.sheet["exclude"] = ["demo/tool"]
        self.assertFalse(list(plan(self.sheet)))

    def test_site_requires_explicit_allowlist(self):
        self.sheet["repositories"][0]["website"] = True
        self.sheet["age_exempt"] = ["demo/tool"]
        self.assertFalse(list(plan(self.sheet)))
        self.sheet["sites"] = ["demo/tool"]
        self.assertEqual(list(plan(self.sheet)), ["demo/tool"])
        self.sheet["selected"] = {}
        self.assertFalse(list(plan(self.sheet)))

    def test_collision(self):
        self.sheet["repositories"].append(dict(full_name="other/TOOL", group="Books"))
        with self.assertRaises(ValueError):
            list(plan(self.sheet))


if __name__ == "__main__":
    unittest.main()
