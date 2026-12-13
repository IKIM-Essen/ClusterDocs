from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "docs" / "reference" / "account-starter-setups.md"


class AccountSetupTests(unittest.TestCase):
    def test_optional_patterns_do_not_reintroduce_the_removed_installer(self):
        text = " ".join(GUIDE.read_text().split())
        self.assertIn("configuration patterns, not an installer", text)
        self.assertIn("Browser-only Files and Analysis work does not require them", text)
        for obsolete in ("examples/account-setup", "install.sh", "rcc-conda-init"):
            self.assertNotIn(obsolete, text)

    def test_startup_changes_are_reviewed_and_preserve_project_permissions(self):
        text = " ".join(GUIDE.read_text().split())
        self.assertIn("Test one change in one interactive shell first", text)
        self.assertIn("preserve any existing configuration", text)
        self.assertIn("without an explicit review", text)
        self.assertIn("Do not install a global `umask` override", text)
        self.assertIn("project's intended sharing", text)

    def test_guidance_keeps_scheduled_private_development_boundaries(self):
        text = " ".join(GUIDE.read_text().split())
        for phrase in (
            "through Slurm",
            "CPU, memory, and time limits",
            "127.0.0.1",
            "A development tunnel is not a published service",
            "governed publication route",
            "environment declaration or lock file",
        ):
            self.assertIn(phrase, text)
        self.assertNotIn("0.0.0.0", text)
        self.assertNotIn("curl | bash", text)

    def test_patterns_link_to_existing_setup_and_software_guides(self):
        targets = re.findall(r"\[[^\]]+\]\(([^)#]+\.md)(?:#[^)]*)?\)", GUIDE.read_text())
        self.assertTrue(targets)
        for target in targets:
            with self.subTest(target=target):
                self.assertTrue((GUIDE.parent / target).is_file())
        self.assertIn("software-workflows.md", targets)
        self.assertIn("../course/class-11-shiny.md", targets)
        self.assertIn("access-ssh-vscode.md", targets)


if __name__ == "__main__":
    unittest.main()
