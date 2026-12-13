#!/usr/bin/env python3
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs/reference/how-shared-compute-works.md"


class SlurmResourcePolicyTests(unittest.TestCase):
    def setUp(self):
        self.text = DOC.read_text(encoding="utf-8")

    def test_policy_explains_owner_borrow_shared_and_interactive_paths(self):
        for phrase in (
            "reclaimable compute entitlement",
            "Shared capacity",
            "Owner capacity",
            "Borrowed capacity",
            "Interactive use",
            "interactive_backfill",
            "requeued",
            "fair-share",
        ):
            self.assertIn(phrase, self.text)

    def test_contributed_pools_are_distinct_from_group_borrow(self):
        text = " ".join(self.text.split())
        self.assertIn("### Contributed pools", self.text)
        self.assertIn("explicit time limit of at most two hours", text)
        self.assertIn("**not preempted**", text)
        self.assertIn("allows up to four hours, and can be requeued", text)
        self.assertLess(
            self.text.index("### Borrowed capacity"),
            self.text.index("### Contributed pools"),
        )

    def test_plain_language_summary_precedes_technical_details(self):
        text = " ".join(self.text.split())
        self.assertIn("RCC Analysis", text)
        self.assertIn("RCC selects the reviewed resource plan", text)
        self.assertIn("Ordinary jobs do not need a special sharing option", text)
        self.assertIn("If you are unsure, use the normal shared partition", self.text)
        self.assertLess(
            self.text.index("## What this means for you"),
            self.text.index("## Technical policy details"),
        )

    def test_examples_are_explicitly_fictional(self):
        self.assertIn("fictional examples", self.text)
        self.assertIn("group-alpha", self.text)
        self.assertIn("compute-alpha-01", self.text)

    def test_examples_do_not_claim_to_be_the_live_mapping(self):
        self.assertIn("do not identify real RCC groups", self.text)
        self.assertIn(
            "public site does not publish the private node-to-group mapping",
            " ".join(self.text.split()),
        )

    def test_navigation_exposes_the_policy(self):
        nav = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
        custom_nav = (ROOT / "tools/build_site.py").read_text(encoding="utf-8")
        self.assertIn("reference/how-shared-compute-works.md", nav)
        self.assertIn("reference/how-shared-compute-works.md", custom_nav)
        self.assertIn("reference/opportunistic-capacity.md", nav)
        self.assertIn("reference/opportunistic-capacity.md", custom_nav)

    def test_opportunistic_policy_is_automatic_bounded_and_restartable(self):
        text = (ROOT / "docs/reference/opportunistic-capacity.md").read_text(encoding="utf-8")
        for phrase in (
            "requests no GPU",
            "Users do not select hidden partitions",
            "Requeueing starts the batch job again",
            "at most two hours",
            "No special RCC partition",
            "`--no-requeue`",
            "atomically move",
        ):
            self.assertIn(phrase, text)
        self.assertNotIn("not yet active", text)
        self.assertNotIn("activation pending", text)


if __name__ == "__main__":
    unittest.main()
