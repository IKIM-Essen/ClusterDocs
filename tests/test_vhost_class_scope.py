import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class VhostClassScopeTests(unittest.TestCase):
    def test_class_explains_supported_patterns_and_boundaries(self):
        text = " ".join((ROOT / "docs/course/class-08-vhosts.md").read_text().lower().split())
        for required in [
            "static information sites and reports",
            "active read-only application",
            "active application with controlled writes",
            "controlled upload application",
            "what is not in scope",
            "division of responsibility",
            "common mistakes to avoid",
            "request application",
            "recorded **project lead**",
            "different authorized rcc administrator",
            "approval alone does not make the url live",
        ]:
            self.assertIn(required, text)

    def test_class_separates_web_interaction_from_cluster_compute(self):
        text = " ".join((ROOT / "docs/course/class-08-vhosts.md").read_text().lower().split())
        self.assertIn("computation belongs in slurm", text)
        self.assertNotRegex(text, r"while\s+true|--array")

    def test_registered_apps_preserve_origin_data_and_deployment_boundaries(self):
        text = " ".join((ROOT / "docs/course/class-08-vhosts.md").read_text().lower().split())
        for required in (
            "/apps/<name>/", "does not offer static directory publication", "sandboxed",
            "separately reviewed browser origin", "no prohibited data",
            "opaque file identifiers", "request approval from deployment",
        ):
            with self.subTest(required=required):
                self.assertIn(required, text)
        self.assertNotIn("not yet released", text)
        self.assertNotIn("hospital users may read approved non-sensitive information without signing in", text)

    def test_narration_is_recording_length_and_has_chapters(self):
        text = (ROOT / "narration/RCC_Onboarding_Class_8_Narration.md").read_text()
        spoken = re.sub(r"```.*?```", "", text, flags=re.S)
        word_count = len(re.findall(r"\b[\w’'-]+\b", spoken))
        self.assertGreaterEqual(word_count, 1050)
        self.assertLessEqual(word_count, 1700)
        for chapter in ["00:00", "03:03", "06:15", "08:38"]:
            self.assertIn(chapter, text)

    def test_recording_material_keeps_rollout_values_replaceable(self):
        text = (ROOT / "narration/RCC_Onboarding_Class_8_Recording_Brief.md").read_text().lower()
        self.assertIn("leave production urls out", text)
        self.assertIn("replaceable segment", text)


if __name__ == "__main__":
    unittest.main()
