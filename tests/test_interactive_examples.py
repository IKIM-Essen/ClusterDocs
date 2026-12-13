import subprocess, sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class InteractiveExamples(unittest.TestCase):
 def test_validation_script_passes(self):
  result=subprocess.run([sys.executable, str(ROOT/'exercises/interactive/validate-interactive-examples.py')], cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
  self.assertEqual(result.returncode,0,result.stdout+result.stderr)
 def test_browser_and_manual_examples_keep_their_environment_boundaries(self):
  text=' '.join((ROOT/'docs/examples/python-r-shiny-jupyter-reference.md').read_text().split())
  for phrase in ('RCC Analysis', 'registered Python or R kernel', 'network-isolated session',
                 '/local/work/$USER/conda/envs', '/local/work/$USER/conda/pkgs',
                 'examples/interactive-workflows/', 'SSH tunnel', 'Stop the job when finished'):
   with self.subTest(phrase=phrase):
    self.assertIn(phrase,text)
  for obsolete in ('/local/conda/$USER', '/local/apptainercache/$USER', 'examples/user-workflows/'):
   self.assertNotIn(obsolete,text)
 def test_site_build_does_not_publish_download_tree(self):
  result=subprocess.run([sys.executable, str(ROOT/'tools/build_site.py'), '--output', str(ROOT/'site-test')], cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
  self.assertEqual(result.returncode,0,result.stdout+result.stderr)
  self.assertFalse((ROOT/'site-test/downloads').exists())
if __name__=='__main__': unittest.main()
