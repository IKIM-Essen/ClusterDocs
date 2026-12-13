from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "docs" / "reference"


class ReferenceGuideTests(unittest.TestCase):
    def test_expected_reference_guides_exist(self):
        expected = {
            "index.md",
            "terminology.md",
            "users-groups-projects.md",
            "account-starter-setups.md",
            "access-ssh-vscode.md",
            "storage-transfer.md",
            "data-sharing.md",
            "software-workflows.md",
            "slurm.md",
            "how-shared-compute-works.md",
            "opportunistic-capacity.md",
            "troubleshooting.md",
            "resources.md",
            "ai-data-science.md",
            "authentication-lifecycle.md",
            "publications-and-rcc-credit.md",
            "usage-accounting.md",
        }
        self.assertEqual(expected, {p.name for p in REF.glob("*.md")})

    def test_migrated_guides_keep_safe_boundaries(self):
        text = "\n".join(p.read_text() for p in REF.glob("*.md")).lower()
        self.assertNotIn("nc -vl", text)
        self.assertNotIn("stricthostkeychecking no", text)
        self.assertNotIn("chmod -r a+r", text)
        self.assertIn("forwardagent no", text)
        self.assertIn("cuda_visible_devices", text)

    def test_user_group_and_project_model(self):
        text = (REF / "users-groups-projects.md").read_text().lower()
        self.assertIn("every user has exactly one primary group", text)
        self.assertIn("affiliation assigned during enrollment", text)
        self.assertIn("external collaborators still need explicit project membership", text)
        self.assertIn("users from different primary groups can exchange data", text)
        self.assertIn("explicit project membership", text)
        self.assertIn("organizational affiliation and unix groups are different records", text)
        self.assertIn("setgid alone does not grant group write access", " ".join(text.split()))

    def test_storage_docs_keep_posix_and_direct_s3_distinct(self):
        reference = (REF / "storage-transfer.md").read_text()
        course = (ROOT / "docs" / "course" / "class-15-storage-architecture.md").read_text()
        narration = (ROOT / "narration" / "RCC_Onboarding_Class_15_Video_Narration.md").read_text()
        for text in (reference, course, narration):
            self.assertIn("JuiceFS", text)
            self.assertIn("S3", text)
        self.assertIn("does **not** get direct S3", reference)
        self.assertIn("Direct S3 is a separate, optional RCC project capability", course)
        self.assertIn("do not automatically receive S3 credentials", narration)
        # The retained narration is historical media evidence, not the current
        # entitlement contract. User pages specify the actual scoped capability.
        self.assertIn("OIDC", narration)
        self.assertNotIn("ordinary project access is S3", (reference + course + narration).lower())
        self.assertIn("with its own endpoint, authorization policy, and credential", reference)
        self.assertIn("does not itself grant direct s3 access", " ".join(course.lower().split()))
        self.assertIn("alternate route around the filesystem permission model", reference)
        for text in (reference, course):
            self.assertNotIn("OIDC or STS can be used", text)
            self.assertNotIn("OIDC/STS may be the mechanism", text)

    def test_courses_link_to_reference_guides(self):
        linked = "\n".join(p.read_text() for p in (ROOT / "docs" / "course").glob("*.md"))
        for name in (
            "access-ssh-vscode.md",
            "storage-transfer.md",
            "software-workflows.md",
            "slurm.md",
            "troubleshooting.md",
        ):
            self.assertIn(name, linked)


if __name__ == "__main__":
    unittest.main()
