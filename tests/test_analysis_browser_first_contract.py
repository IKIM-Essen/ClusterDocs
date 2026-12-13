import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


def normalized(relative: str) -> tuple[str, str]:
    page = (DOCS / relative).read_text(encoding="utf-8")
    return page, " ".join(page.replace("**", "").split())


class AnalysisBrowserFirstContractTests(unittest.TestCase):
    def test_analysis_starts_with_the_completed_browser_journey(self):
        page, flat = normalized("analysis/rcc-analysis.md")
        self.assertIn("https://rcc.ikim.uk-essen.de/analysis/", page)
        self.assertNotIn("analysis.ikim.uk-essen.de", page)
        for action in ("Open notebook", "Open JupyterLab", "Stop notebook",
                       "Run analysis", "Your analyses", "Use these settings"):
            with self.subTest(action=action):
                self.assertIn(action, flat)
        self.assertIn("return to Files for the saved results", flat)
        self.assertIn("SSH is optional", flat)
        for obsolete in ("not yet released", "staged source configuration",
                         "before broad production", "zero-SSH browser acceptance"):
            self.assertNotIn(obsolete.lower(), flat.lower())

    def test_notebook_terminal_retains_the_same_execution_boundary(self):
        _, flat = normalized("concepts/workbench-interfaces.md")
        self.assertIn("kernels, subprocesses and terminal run inside the same allocation", flat)
        self.assertIn("same identity, project permissions, resources and network boundary", flat)
        self.assertIn("Notebook code executes with your authority", flat)
        self.assertIn("does not expose a public worker port", flat)
        self.assertIn("VS Code over SSH", flat)
        self.assertIn("project access, resource and result storage responsibilities", flat)

    def test_files_visibility_and_transfer_checks_preserve_project_authority(self):
        page, flat = normalized("concepts/rcc-files.md")
        self.assertIn("Files-enabled Regular projects in which your RCC account is currently a member", flat)
        self.assertIn("primary group does not limit you to one project", flat)
        self.assertIn("Controlled Data", page)
        self.assertIn("checksums", flat)
        self.assertIn("partial files before retrying", flat)
        self.assertIn("Do not delete the source until the destination has been verified", flat)
        self.assertIn("does not grant permission to every restricted folder", flat)

    def test_browser_users_choose_science_and_rcc_handles_resources(self):
        _, flat = normalized("analysis/rcc-analysis.md")
        self.assertIn("RCC uses your eligible project automatically when there is only one", flat)
        self.assertIn("do not need to choose a worker", flat)
        self.assertIn("enter scheduler settings", flat)
        self.assertIn("RCC selects the reviewed execution plan", flat)
        self.assertIn("bounded resources and a time limit", flat)
        self.assertIn("saved project files remain", flat)

    def test_external_source_copy_preparation_and_execution_remain_distinct(self):
        _, flat = normalized("analysis/external-notebooks.md")
        for phrase in ("Copy and open notebook", "Explore a notebook", "Prepare environment",
                       "128 KiB and 128 UTF-8 files", "registered kernel",
                       "not an installed kernel or a completed analysis",
                       "notebook has no internet access", "local Python module",
                       "browser assets", "Prepare an Analysis workflow",
                       "does not infer a scientific interface"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, flat)
        self.assertIn("refuses to replace an existing destination", flat)
        self.assertIn("not proof that all cells ran in that environment", flat)

    def test_repeat_and_snapshot_records_do_not_claim_reproduction(self):
        _, flat = normalized("analysis/rcc-analysis.md")
        for phrase in ("does not establish which environment ran earlier cells",
                       "Matching settings alone do not prove matching input bytes",
                       "Resuming an interrupted workflow is different",
                       "does not overwrite the previous run",
                       "reopen Your analyses and check the original run",
                       "reference is separate from the data, software, Methods"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, flat)

    def test_seqdata_retains_scientific_evidence_and_missingness_limits(self):
        _, flat = normalized("analysis/seqdata.md")
        for phrase in ("no patient data, private sample identifiers or study findings",
                       "Taxon", "Gene", "MAG", "Lineage or genomic context", "Phenotype", "Episode",
                       "`pass`, `fail` and `no_data`", "`not_testable`",
                       "missing table or unqueried species is not a negative observation",
                       "not a confidence interval", "not susceptible",
                       "retrospective investigation", "available then",
                       "--data-mode observational", "--data-mode synthetic_test"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, flat)
        self.assertIn("uses a new result directory for each release", flat)


if __name__ == "__main__":
    unittest.main()
