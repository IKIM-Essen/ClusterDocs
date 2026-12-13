import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class DataLifecycleCourseTests(unittest.TestCase):
    def test_course_and_archive_flow_exist(self):
        required = [
            ROOT / "docs/course/class-17-data-lifecycle.md",
            ROOT / "docs/data/data-lifecycle-tldr.md",
            ROOT / "docs/data/rcc-project-to-coscine.md",
        ]
        for path in required:
            self.assertTrue(path.is_file(), path)

    def test_course_covers_coscine_and_safe_archive_acceptance(self):
        page = (ROOT / "docs/course/class-17-data-lifecycle.md").read_text().lower()
        for phrase in [
            "coscine as an archive option",
            "approved destination and transfer route",
            "authoritative copy",
            "completion gate",
            "before removing an rcc copy",
            "why project data must not live in a user's home directory",
            "instrument acquisition",
            "verified, approved coscine archive set",
        ]:
            self.assertIn(phrase, page)

    def test_archive_flow_has_required_control_points(self):
        page = (ROOT / "docs/data/rcc-project-to-coscine.md").read_text().lower()
        for phrase in [
            "separately authorized rcc approver",
            "eligibility decision",
            "freeze and describe",
            "verify and accept",
            "keep the rcc source",
            "instrument or facility produces authoritative data",
            "do not use a user's home",
        ]:
            self.assertIn(phrase, page)

    def test_navigation_keeps_class_numbering_and_flow_link(self):
        mkdocs = (ROOT / "mkdocs.yml").read_text()
        builder = (ROOT / "tools/build_site.py").read_text()
        self.assertIn("Class 17 · Research data lifecycle", mkdocs)
        self.assertIn("Class 17 · Research data lifecycle", builder)
        self.assertIn("data/rcc-project-to-coscine.md", mkdocs)
        self.assertIn("data/rcc-project-to-coscine.md", builder)

    def test_tldr_summarises_the_complete_lifecycle_and_is_in_navigation(self):
        page = (ROOT / "docs/data/data-lifecycle-tldr.md").read_text().lower()
        for phrase in [
            "research data belongs to a governed project",
            "not a user's home directory",
            "job-local storage",
            "verified and accepted coscine archive",
            "keep the rcc source until verification",
            "five checks before you finish",
            "consider the lab network",
            "limited outbound web access",
        ]:
            self.assertIn(phrase, page)

        mkdocs = (ROOT / "mkdocs.yml").read_text()
        builder = (ROOT / "tools/build_site.py").read_text()
        self.assertIn("TL;DR · Instrument to Coscine", mkdocs)
        self.assertIn("TL;DR · Instrument to Coscine", builder)
        self.assertIn("data/data-lifecycle-tldr.md", mkdocs)
        self.assertIn("data/data-lifecycle-tldr.md", builder)
        self.assertNotIn("  - Instrument data:", mkdocs)
        self.assertNotIn("('Instrument data',", builder)

    def test_coursectl_accepts_class_eighteen(self):
        coursectl = (ROOT / "tools/coursectl.py").read_text()
        self.assertIn("choices=range(1,19)", coursectl)


if __name__ == "__main__":
    unittest.main()
