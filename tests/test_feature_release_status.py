import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'


def normalized(path):
    return ' '.join(path.read_text(encoding='utf-8').lower().split())


class FeatureReleaseStatusTests(unittest.TestCase):
    def test_feature_registry_describes_the_completed_rollout_edition(self):
        config = yaml.safe_load((ROOT / 'config/public.yml').read_text())
        self.assertEqual('completed_rollout', config['documentation_edition'])
        self.assertTrue(config['feature_status'])
        self.assertLessEqual(set(config['feature_status'].values()),
                             {'ready', 'in_service_on_request'})
        # Authoring future user behaviour does not supply a deployment receipt.
        self.assertIn(config['site_status'], {'staging', 'production'})
        self.assertIn('not live deployment receipts',
                      (ROOT / 'config/public.yml').read_text())

    def test_user_pages_do_not_mix_in_obsolete_rollout_status(self):
        obsolete = re.compile(r'not\s+yet\s+released|service\s+status\s*[—:-]\s*validating|'
                              r'rollout\s+draft|when\s+(?:the\s+service\s+is\s+)?released', re.I)
        for page in DOCS.rglob('*.md'):
            if page.relative_to(DOCS).parts[0] == 'maintainers':
                continue
            with self.subTest(page=str(page.relative_to(ROOT))):
                self.assertIsNone(obsolete.search(page.read_text()))

    def test_available_services_keep_project_and_device_boundaries(self):
        files = normalized(DOCS / 'concepts/rcc-files.md')
        instruments = normalized(DOCS / 'data/instrument-data-options.md')
        apps = normalized(DOCS / 'course/class-08-vhosts.md')
        self.assertIn('project', files)
        self.assertIn('member', files)
        self.assertIn('approved', instruments)
        self.assertIn('device', instruments)
        self.assertIn('request', apps)
        self.assertIn('project', apps)

    def test_browser_and_advanced_paths_remain_available(self):
        intro = normalized(DOCS / 'getting-started/index.md')
        access = normalized(DOCS / 'reference/access-ssh-vscode.md')
        self.assertIn('files', intro)
        self.assertIn('analysis', intro)
        self.assertIn('browser', intro)
        self.assertIn('ssh', access)
        self.assertIn('does not require', access)

    def test_ssh_configuration_names_the_public_jump_host(self):
        for page in DOCS.rglob('*.md'):
            self.assertNotIn('VALUE_FROM_THE_APPROVED_RCC_CONFIGURATION', page.read_text(), str(page))
        self.assertIn('HostName login.ikim.uk-essen.de',
                      (DOCS / 'getting-started/macos.md').read_text())

    def test_overviews_are_task_guides_not_availability_tables(self):
        for page in (DOCS / 'index.md', DOCS / 'tldr.md'):
            text = normalized(page)
            self.assertNotIn('| capability | status |', text)
            self.assertIn('analysis', text)
            self.assertIn('project', text)
            self.assertIn('analysis/seqdata.md', text)
            self.assertIn('analysis/local-and-rcc-ai.md', text)


if __name__ == '__main__':
    unittest.main()
