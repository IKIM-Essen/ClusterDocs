import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class AISafeSampleCourseTests(unittest.TestCase):
    def test_course_is_in_both_navigation_sources(self):
        path = "course/class-18-coding-agents.md"
        self.assertIn(path, (ROOT / "mkdocs.yml").read_text())
        self.assertIn(path, (ROOT / "tools/build_site.py").read_text())

    def test_course_keeps_real_data_inside_rcc(self):
        text = (ROOT / "docs/course/class-18-coding-agents.md").read_text().lower()
        for phrase in (
            "invent every value from scratch",
            "do not “scramble” real rows",
            "real data and real analysis outputs stayed inside",
            "--input and --output",
            "three-point completion check",
            "keep the real data in rcc throughout this exercise",
            "fully invented example files",
            "coding agent",
        ):
            self.assertIn(phrase, text)
        self.assertIn("../classes/examples/coding-agent-sample/readme.md", text)
        self.assertNotIn("click **make coding example**", text)
        self.assertNotIn("rcc performs the detailed fixture checks automatically", text)

    def test_course_has_a_high_resolution_explanatory_figure(self):
        page = (ROOT / "docs/course/class-18-coding-agents.md").read_text()
        asset = ROOT / "docs/assets/course/class18-coding-agent-flow.png"
        self.assertIn("class18-coding-agent-flow.png", page)
        self.assertTrue(asset.is_file())
        self.assertGreater(asset.stat().st_size, 100_000)

    def test_overview_explains_the_data_and_execution_routes(self):
        text = (ROOT / "docs/concepts/how-rcc-works.md").read_text().lower()
        text = text.replace("**", "")
        text = " ".join(text.split())
        for phrase in (
            "where inference runs",
            "where code and tools execute",
            "which data the session may read",
            "off-site coding agents must not receive real or pseudonymised rcc research data",
            "work with real data inside rcc",
            "use synthetic data with an off-site coding agent",
            "keep real outputs, revealing errors and screenshots inside the project",
        ):
            self.assertIn(phrase, text)

    def test_model_access_does_not_authorize_data_disclosure(self):
        text = (ROOT / "docs/data/privacy-and-agents.md").read_text().lower()
        text = " ".join(text.replace("**", "").split())
        for phrase in (
            "off-site coding agents must not receive real or pseudonymised rcc research data",
            "do not send identifiable patient data to a shared rcc model unless the project is specifically cleared",
            "authorization for the device, storage, model and purpose",
            "their returned data can become context for that model",
            "explicitly authorized by the responsible institution for the exact service and purpose",
        ):
            self.assertIn(phrase, text)

    def test_client_guide_keeps_local_tools_and_expert_permissions_distinct(self):
        text = (ROOT / "docs/analysis/local-and-rcc-ai.md").read_text().lower()
        text = " ".join(text.replace("**", "").split())
        for phrase in (
            "doctor --check-glm",
            "--local-model",
            "--glm-model",
            "--copy-password",
            "text generation model",
            "ordinary project tools still run on the mac",
            "expert returns advice with its tools disabled",
            "use the native opencode console for `/rcc-expert`",
            "does not expose mcp, plugins, web search or web fetch",
        ):
            self.assertIn(phrase, text)

    def test_example_bundle_is_explicitly_synthetic(self):
        bundle = ROOT / "docs/classes/examples/coding-agent-sample"
        for name in ("README.md", "QUESTION.md", "example.csv", "EXPECTED_OUTPUT.md", "PROMPT.txt"):
            self.assertTrue((bundle / name).is_file(), name)
        sample = (bundle / "example.csv").read_text()
        self.assertIn("SYN-001", sample)
        self.assertNotIn("patient", sample.lower())

    def test_video_narration_covers_the_six_step_story(self):
        narration = (ROOT / "narration/RCC_AI_Synthetic_Example_Video_Narration.md").read_text()
        for scene in range(1, 7):
            self.assertIn(f"## Scene {scene}:", narration)

    def test_review_transcripts_preserve_narration_and_the_learner_catalogue(self):
        path = ROOT / "build/build_workspace_media.py"
        spec = importlib.util.spec_from_file_location("workspace_media_for_test", path)
        builder = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(builder)
        manifest = json.loads((ROOT / "media/current-workspace/scenes.json").read_text())
        builder.validate_scripts(manifest)
        catalogue = ROOT / "docs/learning/videos.md"
        original_catalogue = catalogue.read_bytes()
        originals = {
            lesson["script"]: (ROOT / lesson["script"]).read_bytes()
            for lesson in manifest["lessons"]
        }
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "review"
            destination = builder.write_transcripts(manifest, output)
            self.assertEqual(output / "transcripts.md", destination)
            transcript = destination.read_text()
            for lesson in manifest["lessons"]:
                for scene in lesson["scenes"]:
                    self.assertIn(scene["narration"], transcript)
            with self.assertRaisesRegex(SystemExit, "outside the published docs tree"):
                builder.write_transcripts(manifest, ROOT / "docs/learning")
            destination.unlink()
            destination.symlink_to(catalogue)
            with self.assertRaisesRegex(SystemExit, "must not point into"):
                builder.write_transcripts(manifest, output)
        self.assertEqual(original_catalogue, catalogue.read_bytes())
        for script, content in originals.items():
            self.assertEqual(content, (ROOT / script).read_bytes())


if __name__ == "__main__":
    unittest.main()
