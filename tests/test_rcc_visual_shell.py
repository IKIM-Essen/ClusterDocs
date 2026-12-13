import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml

ROOT = Path(__file__).resolve().parents[1]


def load_builder():
    spec = importlib.util.spec_from_file_location('rcc_docs_builder', ROOT / 'tools/build_site.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class RCCVisualShellTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temporary = tempfile.TemporaryDirectory()
        cls.output = Path(cls.temporary.name) / 'site'
        subprocess.run([
            sys.executable, str(ROOT / 'tools/build_site.py'), '--output', str(cls.output),
            '--site-name', 'RCC Documentation', '--no-status-badge',
            '--color-scheme', 'system', '--analysis-live',
            '--legal-link', 'Legal=https://support.example/legal',
            '--legal-link', 'Privacy=https://support.example:8443/privacy',
        ], cwd=ROOT, check=True, capture_output=True, text=True)
        cls.home = (cls.output / 'index.html').read_text()
        cls.config = yaml.safe_load((ROOT / 'config/public.yml').read_text())

    @classmethod
    def tearDownClass(cls):
        cls.temporary.cleanup()

    def test_completed_edition_links_configured_surfaces_on_both_menus(self):
        for key, label in (
            ('rcc_home_url', 'Home'), ('transfer_service_url', 'Files'),
            ('analysis_service_url', 'Analysis'), ('account_service_url', 'My RCC'),
        ):
            with self.subTest(service=key):
                self.assertGreaterEqual(self.home.count(f'<a href="{self.config[key]}">{label}</a>'), 2)
        self.assertIn('aria-label="RCC services"', self.home)
        self.assertIn('aria-label="Mobile documentation navigation"', self.home)
        self.assertNotIn('not yet released', self.home.lower())
        self.assertNotIn('In preparation', self.home)

    def test_deployment_branding_scheme_and_legal_options_survive(self):
        self.assertIn('data-rcc-color-scheme="system"', self.home)
        self.assertIn('content="light dark"', self.home)
        self.assertIn('RCC Documentation</title>', self.home)
        self.assertNotIn('class="stage-badge"', self.home)
        self.assertIn('<a href="https://support.example/legal">Legal</a>', self.home)
        self.assertIn('<a href="https://support.example:8443/privacy">Privacy</a>', self.home)
        self.assertIn('src="' + self.config['site_logo_url'] + '"', self.home)
        self.assertNotIn('https://www.uk-essen.de/wp-content/', self.home)

    def test_navigation_accessibility_and_contributions_are_rendered(self):
        for marker in ('class="skip"', 'id="content"', 'aria-label="Breadcrumb"',
                       'aria-label="Documentation navigation"',
                       'aria-current="page"', 'assets/research-workspace.css',
                       'https://github.com/IKIM-Essen/ClusterDocs/edit/main/docs/index.md',
                       'https://github.com/IKIM-Essen/ClusterDocs/issues/new?title='):
            self.assertIn(marker, self.home)
        deep = (self.output / 'analysis/seqdata/index.html').read_text()
        self.assertIn('href="../../index.html"', deep)
        self.assertIn('data-index="../../assets/search-index.json"', deep)

    def test_build_refuses_invalid_legal_links_before_creating_output(self):
        for url in ('https:///privacy', 'https://support.example:invalid/privacy',
                    'https://support.example:70000/privacy', 'https://support.example:0/privacy',
                    'http://support.example/privacy'):
            with self.subTest(url=url), tempfile.TemporaryDirectory() as temporary:
                output = Path(temporary) / 'site'
                result = subprocess.run([
                    sys.executable, str(ROOT / 'tools/build_site.py'), '--output', str(output),
                    '--legal-link', 'Privacy=' + url,
                ], capture_output=True, text=True)
                self.assertNotEqual(0, result.returncode)
                self.assertIn('--legal-link', result.stderr)
                self.assertFalse(output.exists())

    def test_site_owned_overlay_is_added_and_cannot_replace_a_shared_page(self):
        builder = load_builder()
        with tempfile.TemporaryDirectory() as temporary:
            overlay = Path(temporary) / 'overlay'
            overlay.mkdir()
            (overlay / 'local.md').write_text('# Site resources\nAsk the site owner.\n')
            (overlay / 'nav.yml').write_text(yaml.safe_dump({'pages': [{
                'group': 'Reference', 'label': 'Site resources', 'path': 'local.md',
                'after': 'reference/resources.md',
            }]}))
            merged, nav = builder.apply_overlay(overlay, builder.NAV)
            self.addCleanup(__import__('shutil').rmtree, merged.parent)
            self.assertEqual((overlay / 'local.md').read_bytes(), (merged / 'local.md').read_bytes())
            anchor = next(i for i, row in enumerate(nav) if row[2] == 'reference/resources.md')
            self.assertEqual('local.md', nav[anchor + 1][2])
            (overlay / 'local.md').rename(overlay / 'index.md')
            spec = yaml.safe_load((overlay / 'nav.yml').read_text())
            spec['pages'][0].update(path='index.md', group='Overview', after='index.md')
            (overlay / 'nav.yml').write_text(yaml.safe_dump(spec))
            with self.assertRaisesRegex(SystemExit, 'must not replace'):
                builder.apply_overlay(overlay, builder.NAV)


class ClusterDocsSearchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.builder = load_builder()

    def test_search_is_keyboard_accessible_and_local(self):
        for marker in ('role="search"', 'type="search"', 'aria-controls="site-search-results"',
                       'role="status" aria-live="polite"', 'assets/site-search.js',
                       'assets/search-index.json'):
            self.assertIn(marker, self.builder.PAGE)
        script = (ROOT / 'docs/assets/site-search.js').read_text()
        for marker in ('textContent', 'credentials: "same-origin"',
                       'event.key === "Escape"', 'event.key === "Enter"'):
            self.assertIn(marker, script)
        for forbidden in ('innerHTML', 'eval(', 'https://'):
            self.assertNotIn(forbidden, script)

    def test_static_index_only_contains_public_navigation(self):
        with tempfile.TemporaryDirectory() as temporary:
            docs = Path(temporary) / 'public'
            docs.mkdir()
            (docs / 'assets').mkdir()
            (docs / 'index.md').write_text('# Front page\nUnique discoverable marker here.\n')
            (docs / 'unlisted.md').write_text('# Unlisted\nNOT_IN_SEARCH_INDEX\n')
            output = Path(temporary) / 'generated'
            with patch.object(self.builder, 'DOCS', docs), \
                 patch.object(self.builder, 'NAV', [('Overview', 'Home', 'index.md')]), \
                 patch.object(sys, 'argv', ['build_site.py', '--output', str(output)]):
                self.builder.main()
            index = json.loads((output / 'assets/search-index.json').read_text())
            self.assertEqual(1, len(index))
            self.assertEqual('index.html', index[0]['url'])
            self.assertIn('Unique discoverable marker', index[0]['body'])
            self.assertNotIn('NOT_IN_SEARCH_INDEX', json.dumps(index))
            page = (output / 'index.html').read_text()
            self.assertIn('data-index="assets/search-index.json"', page)
            self.assertIn('data-root=""', page)


if __name__ == '__main__':
    unittest.main()
