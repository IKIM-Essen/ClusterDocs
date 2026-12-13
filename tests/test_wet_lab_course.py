import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class WetLabCourseTests(unittest.TestCase):
    def test_course_and_instrument_guides_exist(self):
        required = [
            ROOT / "docs/course/class-16-wet-lab-data-workflows.md",
            ROOT / "docs/data/instrument-data-options.md",
            ROOT / "docs/data/legacy-storage-windows.md",
            ROOT / "docs/data/legacy-storage-macos.md",
            ROOT / "docs/connecting/stable-endpoints.md",
        ]
        for path in required:
            self.assertTrue(path.is_file(), path)

    def test_wet_lab_course_has_safe_handoff_and_completion_gate(self):
        page = (ROOT / "docs/course/class-16-wet-lab-data-workflows.md").read_text().lower()
        for phrase in [
            "authoritative original",
            "verify before deleting",
            "primary identifying",
            "completion gate",
            "project, not a home directory",
            "verified coscine archive set",
            "lab network",
            "general direct internet connectivity",
            "explicitly approved server endpoints",
            "http proxy",
            "analysis → notebook",
            "analysis → workflow",
            "! -path ./checksums.sha256",
            "biological samples, sequencing runs and clinical episodes",
        ]:
            self.assertIn(phrase, page)

    def test_navigation_keeps_class_numbering(self):
        mkdocs = (ROOT / "mkdocs.yml").read_text()
        builder = (ROOT / "tools/build_site.py").read_text()
        self.assertIn("Class 16 · Wet-lab instrument data", mkdocs)
        self.assertIn("Class 16 · Wet-lab instrument data", builder)

    def test_endpoint_page_uses_stable_login_and_shellhost_services(self):
        page = (ROOT / "docs/connecting/stable-endpoints.md").read_text()
        self.assertIn("login.ikim.uk-essen.de", page)
        self.assertIn("shellhost.ikim.uk-essen.de", page)
        self.assertIn("ProxyJump login.ikim.uk-essen.de", page)
        self.assertIn(
            "scp -J YOUR_RCC_USERNAME@login.ikim.uk-essen.de YOUR_RCC_USERNAME@shellhost.ikim.uk-essen.de:/groups/<group>/demo.test1 .",
            page,
        )
        self.assertNotIn("HostName login1", page)
        self.assertNotIn("HostName login2", page)
        self.assertNotIn("HostName is-2", page)
        self.assertNotIn("HostName is2-2", page)

    def test_existing_mount_guides_give_direct_user_instructions(self):
        for name in ["legacy-storage-windows.md", "legacy-storage-macos.md"]:
            page = " ".join((ROOT / "docs/data" / name).read_text().lower().split())
            self.assertIn("optional historical reference", page)
            self.assertIn("rcc files", page)
            self.assertIn("do not copy", page)
            self.assertIn("current rcc configuration", page)
            self.assertIn("supplied by rcc", page)
            self.assertIn("do not use it for", page)


if __name__ == "__main__":
    unittest.main()
