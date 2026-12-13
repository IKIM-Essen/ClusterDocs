from __future__ import annotations

import re
import unittest

import yaml
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
GUIDE = DOCS / "connecting" / "pikvm-headscale.md"


class HeadscalePiKVMDocsTests(unittest.TestCase):
    def test_institutional_control_and_encrypted_connection_are_explicit(self):
        text = re.sub(r"\s+", " ", GUIDE.read_text(encoding="utf-8").lower())
        for phrase in (
            "headscale replaces the hosted tailscale control plane",
            "tailscale-compatible client",
            "no personal tailscale saas account",
            "already encrypted traffic",
            "named administrators and approved devices",
            "does not provide general access",
        ):
            self.assertIn(phrase, text)

    def test_public_page_excludes_enrollment_secrets_and_commands(self):
        text = GUIDE.read_text(encoding="utf-8").lower()
        for forbidden in ("--authkey", "hskey-auth-", "preauthkeys create"):
            self.assertNotIn(forbidden, text)

    def test_obsolete_hosted_service_license_warnings_are_absent(self):
        corpus = "\n".join(
            page.read_text(encoding="utf-8", errors="replace")
            for page in DOCS.rglob("*.md")
        )
        for pattern in (
            r"free\s*\(for private use\)",
            r"tailscale (?:paid )?(?:license|plan) (?:is )?required",
            r"tailscale (?:saas )?subscription (?:is )?required",
            r"tailscale account (?:is )?required",
        ):
            self.assertIsNone(re.search(pattern, corpus, flags=re.IGNORECASE), pattern)

    def test_lost_device_and_connection_failure_have_a_recovery_route(self):
        text = re.sub(r"\s+", " ", GUIDE.read_text(encoding="utf-8").lower())
        self.assertIn("report a lost or untrusted computer immediately", text)
        self.assertIn("revoke its access", text)
        self.assertIn("do not change network routes, disable pikvm authentication", text)
        self.assertNotIn("not yet released", text)

    def test_navigation_builder_and_public_status_include_the_guide(self):
        self.assertIn("connecting/pikvm-headscale.md", (ROOT / "mkdocs.yml").read_text())
        self.assertIn(
            "connecting/pikvm-headscale.md",
            (ROOT / "tools/build_site.py").read_text(),
        )
        config = yaml.safe_load((ROOT / "config/public.yml").read_text())
        self.assertEqual(config["lab_remote_access_name"], "RCC Headscale")
        self.assertIn(
            config["feature_status"]["headscale_pikvm_access"],
            {"ready_now", "in_service", "on_request", "in_service_on_request"},
        )

    def test_publication_lint_limits_pikvm_to_reviewed_guides(self):
        lint = (ROOT / "tools/publication_lint.py").read_text()
        self.assertIn("obsolete Tailscale licensing warning", lint)
        self.assertIn("docs/connecting/pikvm-headscale.md", lint)


if __name__ == "__main__":
    unittest.main()
