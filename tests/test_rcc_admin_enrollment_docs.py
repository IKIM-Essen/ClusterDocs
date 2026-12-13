import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


def normalized(path):
    return " ".join(path.read_text(encoding="utf-8").lower().replace("**", "").split())


class RccAdminEnrollmentDocsTests(unittest.TestCase):
    def test_request_separates_identity_affiliation_and_project_access(self):
        page = normalized(DOCS / "getting-started/account-enrollment.md")
        for statement in (
            "institutional email address",
            "request an account",
            "my group is not listed",
            "primary group",
            "project membership is a separate decision",
            "do not choose a username, upload an ssh key, or request a project",
            "if you already have an rcc account",
            "do not submit duplicates",
        ):
            self.assertIn(statement, page)
        self.assertRegex(page, r"submitting the form does not .*grant access to project data")

    def test_activation_uses_offered_sign_in_and_same_account_recovery(self):
        page = normalized(DOCS / "getting-started/account-enrollment.md")
        self.assertIn("sign-in options shown by rcc are authoritative", page)
        self.assertIn("do not edit or forward an invitation or activation link", page)
        self.assertRegex(page, r"setup link or activation code can expire.*only once")
        self.assertIn("replacement for the same account", page)
        self.assertIn("private key", page)
        self.assertIn("recovery code", page)
        self.assertIn("remote files smb password is separate from browser sign-in", page)
        for stale_contract in (
            "not yet released",
            "withdrawn on 3 october 2026",
            "never need a password",
            "rcc never asks you for a password",
        ):
            self.assertNotIn(stale_contract, page)

    def test_browser_onboarding_keeps_ssh_optional(self):
        page = normalized(DOCS / "getting-started/account-enrollment.md")
        self.assertRegex(page, r"browser work .*does not require an ssh key")
        self.assertIn("public ssh key only if you need command-line access", page)
        self.assertIn("[your first 15 minutes](index.md)", page)
        self.assertIn("files", page)
        self.assertIn("rcc analysis", page)

    def test_enrollment_is_in_both_navigation_systems(self):
        mkdocs = normalized(ROOT / "mkdocs.yml")
        custom_site = normalized(ROOT / "tools/build_site.py")
        path = "getting-started/account-enrollment.md"
        self.assertIn(path, mkdocs)
        self.assertIn(path, custom_site)

    def test_access_page_links_enrollment_and_support(self):
        page = normalized(DOCS / "reference/access-ssh-vscode.md")
        self.assertIn("getting-started/account-enrollment.md", page)
        self.assertIn("ikim cluster channel on mattermost", page)
        self.assertNotIn("self-service portal is not yet released", page)


if __name__ == "__main__":
    unittest.main()
