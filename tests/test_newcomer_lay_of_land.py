import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


def normalized(path):
    return " ".join(path.read_text().lower().replace("**", "").split())


class NewcomerLayOfLandTests(unittest.TestCase):
    def test_reference_explains_the_complete_plain_language_model(self):
        page = normalized(DOCS / "reference/terminology.md")
        for phrase in (
            "your personal badge",
            "organizational affiliation",
            "people from different primary groups",
            "project samba share",
            "project vhost",
            "verifies the deposited copy and records acceptance",
            "ordinary project storage is not published through these shares",
        ):
            self.assertIn(phrase, page)

    def test_homepage_links_the_terminology_reference(self):
        page = normalized(DOCS / "index.md")
        self.assertIn("(reference/terminology.md)", page)

    def test_main_tldr_connects_identity_projects_instruments_and_services(self):
        page = normalized(DOCS / "tldr.md")
        for phrase in (
            "primary group describes your affiliation",
            "do not infer collaboration rights",
            "project's membership controls",
            "external collaborators use their own approved identities",
            "project-scoped samba shares",
            "supported vendor export",
            "project membership",
            "protected application needs a named project owner",
            "checksums",
            "archive acceptance and rcc cleanup are separate decisions",
            "keep the rcc copy until the archive and retention decision are complete",
        ):
            self.assertIn(phrase, page)
        for target in (
            "reference/users-groups-projects.md",
            "data/instrument-data-options.md",
            "course/class-08-vhosts.md",
            "data/rcc-project-to-coscine.md",
        ):
            self.assertIn(f"({target})", page)

    def test_data_tldr_is_understandable_without_it_background(self):
        page = normalized(DOCS / "data/data-lifecycle-tldr.md")
        for phrase in (
            "primary group says where you belong",
            "project membership says which collaborative data you may use",
            "samba share",
            "normal network folder",
            "vendor-supported integration",
            "archive acceptance",
            "rcc retention or deletion decision",
        ):
            self.assertIn(phrase, page)

    def test_project_is_the_common_boundary(self):
        page = normalized(DOCS / "reference/users-groups-projects.md")
        for phrase in (
            "account = your badge",
            "primary group = your organizational home",
            "project = the shared project room",
            "each protected project vhost belongs to one project",
            "samba share",
            "coscine",
        ):
            self.assertIn(phrase, page)

    def test_application_and_instrument_pages_keep_project_scope(self):
        vhost = normalized(DOCS / "course/class-08-vhosts.md")
        instrument = normalized(DOCS / "data/instrument-data-options.md")
        self.assertIn("every application belongs to one project", vhost)
        self.assertIn("project membership", vhost)
        self.assertIn("accountable owner", vhost)
        self.assertIn("exposes no filesystem tree", vhost)
        self.assertIn("/apps/<name>/", vhost)
        self.assertIn("project's samba share", instrument)
        self.assertIn("registered instrument -> project samba share", instrument)
        self.assertIn("ardia", instrument)


if __name__ == "__main__":
    unittest.main()
