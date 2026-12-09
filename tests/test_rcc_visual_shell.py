import unittest
import importlib.util
import json
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
BUILDER = (ROOT / "tools/build_site.py").read_text(encoding="utf-8")


class RCCVisualShellTests(unittest.TestCase):
    def test_global_shell_matches_the_rcc_surface_contract(self):
        for token in (
            'aria-label="RCC services"',
            '>Home <small>not yet released</small>',
            '>Files <small>not yet released</small>',
            'aria-current="page" href="{{ root }}index.html">Documentation',
            '>RCC Admin <small>not yet released</small>',
            'My RCC · not yet released',
        ):
            with self.subTest(token=token):
                self.assertIn(token, BUILDER)

    def test_shell_does_not_link_withdrawn_browser_services(self):
        for host in (
            "https://rcc.ikim.uk-essen.de/",
            "https://files.ikim.uk-essen.de/",
            "https://rcc-admin.ikim.uk-essen.de/",
        ):
            with self.subTest(host=host):
                self.assertNotIn(host, BUILDER)

    def test_new_rcc_header_and_service_rail_are_present(self):
        for token in (
            ".topbar { background:var(--navy)",
            ".sidebar-card { min-height:100%;",
            "background:linear-gradient(180deg,var(--navy)",
            'class="global-nav"',
            "#1262b0",
            "#3ab0ff",
            "Compute · Data · Projects",
        ):
            with self.subTest(token=token):
                self.assertIn(token, BUILDER)

    def test_documentation_navigation_survives_desktop_and_mobile(self):
        self.assertIn('class="sidebar-section documentation-tree"', BUILDER)
        self.assertIn('class="mobile-nav"', BUILDER)
        self.assertIn("{% for group,items in nav_groups %}", BUILDER)
        self.assertIn('aria-label="Documentation navigation"', BUILDER)
        self.assertIn('aria-label="Mobile documentation navigation"', BUILDER)

    def test_breadcrumbs_and_heading_scale_follow_the_design_system(self):
        self.assertIn('aria-label="Breadcrumb"', BUILDER)
        self.assertIn(".content-card h1 { margin:.1rem 0 1.2rem; font-size:1.75rem", BUILDER)
        self.assertIn(".home .content-card h1 { font-size:clamp(2.5rem,5.6vw,4.5rem)", BUILDER)



class ClusterDocsSearchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        spec = importlib.util.spec_from_file_location("clusterdocs_search_builder", ROOT / "tools/build_site.py")
        cls.builder = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.builder)

    def test_published_shell_has_keyboard_accessible_local_search(self):
        page = self.builder.PAGE
        for marker in ('role="search"', 'type="search"', 'aria-controls="site-search-results"',
                       'role="status" aria-live="polite"', 'assets/site-search.js',
                       'assets/search-index.json'):
            self.assertIn(marker, page)
        script = (ROOT / "docs/assets/site-search.js").read_text(encoding="utf-8")
        self.assertIn('textContent', script)
        self.assertIn('credentials: "same-origin"', script)
        self.assertIn('event.key === "Escape"', script)
        self.assertIn('event.key === "Enter"', script)
        self.assertNotIn('innerHTML', script)
        self.assertNotIn('eval(', script)
        self.assertNotIn('https://', script)

    def test_static_index_only_contains_approved_public_navigation(self):
        with tempfile.TemporaryDirectory() as temporary:
            docs = Path(temporary) / "public"
            docs.mkdir()
            (docs / "assets").mkdir()
            (docs / "assets/site-search.js").write_bytes((ROOT / "docs/assets/site-search.js").read_bytes())
            (docs / "index.md").write_text("# Front page\\nUnique discoverable marker here.\\n", encoding="utf-8")
            (docs / "private-draft.md").write_text("# Unreleased\\nSECRET_NOT_PUBLISHED\\n", encoding="utf-8")
            output = Path(temporary) / "generated"
            with patch.object(self.builder, "DOCS", docs), \\
                 patch.object(self.builder, "NAV", [("Overview", "Home", "index.md")]), \\
                 patch.object(sys, "argv", ["build_site.py", "--output", str(output)]):
                self.builder.main()
            index = json.loads((output / "assets/search-index.json").read_text(encoding="utf-8"))
            self.assertEqual(len(index), 1)
            self.assertEqual(index[0]["url"], "index.html")
            self.assertEqual(index[0]["title"], "Home")
            self.assertIn("Unique discoverable marker", index[0]["body"])
            self.assertNotIn("SECRET_NOT_PUBLISHED", json.dumps(index))
            html = (output / "index.html").read_text(encoding="utf-8")
            self.assertIn('data-index="assets/search-index.json"', html)
            self.assertIn('data-root=""', html)
            self.assertEqual((output / "assets/site-search.js").read_bytes(),
                             (docs / "assets/site-search.js").read_bytes())


if __name__ == "__main__":
    unittest.main()
