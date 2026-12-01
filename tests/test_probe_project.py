import json
import runpy
import subprocess
import tempfile
import unittest
from pathlib import Path


SCRIPT = "scripts/probe_project.py"


class ProbeProjectTests(unittest.TestCase):
    def run_probe(self, root):
        inspect_project = runpy.run_path(SCRIPT, run_name="probe_test")["inspect_project"]
        return inspect_project(Path(root))

    def test_detects_existing_project_conventions_without_writing(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            (root / "AGENTS.md").write_text("project rules", encoding="utf-8")
            (root / "openspec" / "changes").mkdir(parents=True)
            (root / "docs" / "requirements").mkdir(parents=True)
            before = sorted(str(path.relative_to(root)) for path in root.rglob("*") if path.is_file())

            report = self.run_probe(root)

            after = sorted(str(path.relative_to(root)) for path in root.rglob("*") if path.is_file())
            self.assertTrue(report["gitRepository"])
            self.assertEqual(report["projectInstructions"], ["AGENTS.md"])
            self.assertEqual(report["suggestions"]["openspecChangesDir"], "openspec/changes")
            self.assertEqual(report["suggestions"]["requirementsDir"], "docs/requirements")
            self.assertEqual(before, after)

    def test_reports_missing_conventions_as_suggestions(self):
        with tempfile.TemporaryDirectory() as directory:
            report = self.run_probe(directory)

            self.assertFalse(report["gitRepository"])
            self.assertEqual(report["projectInstructions"], [])
            self.assertIn("openspec/changes", report["missing"])
            self.assertIn("docs/requirements", report["missing"])

    def test_reads_valid_config_and_reports_invalid_paths(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / ".codex").mkdir()
            (root / ".codex" / "ai-rd-workflow.json").write_text(
                json.dumps({"openspecChangesDir": "spec/changes", "baseBranch": "main"}),
                encoding="utf-8",
            )
            report = self.run_probe(root)
            self.assertEqual(report["config"]["openspecChangesDir"], "spec/changes")
            self.assertEqual(report["config"]["baseBranch"], "main")
            self.assertIn("spec/changes", report["missing"])

    def test_reports_ambiguous_existing_openspec_directories(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "openspec" / "changes").mkdir(parents=True)
            (root / "openspec" / "steps").mkdir(parents=True)

            report = self.run_probe(root)

            self.assertEqual(
                report["ambiguities"]["openspecChangesDir"],
                ["openspec/changes", "openspec/steps"],
            )

    def test_rejects_architecture_path_outside_project(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / ".codex").mkdir()
            (root / ".codex" / "ai-rd-workflow.json").write_text(
                json.dumps({"architectureFiles": ["../other-project/architecture.json"]}),
                encoding="utf-8",
            )

            report = self.run_probe(root)

            self.assertTrue(any("architectureFiles" in error for error in report["errors"]))

    def test_rejects_symlinked_directory_outside_project(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "project"
            root.mkdir()
            outside = Path(directory) / "outside"
            outside.mkdir()
            (root / "docs").symlink_to(outside, target_is_directory=True)
            (root / ".codex").mkdir()
            (root / ".codex" / "ai-rd-workflow.json").write_text(
                json.dumps({"technicalDocsDir": "docs"}),
                encoding="utf-8",
            )

            report = self.run_probe(root)

            self.assertTrue(any("technicalDocsDir" in error for error in report["errors"]))

    def test_reports_bootstrap_when_no_test_harness_exists(self):
        with tempfile.TemporaryDirectory() as directory:
            report = self.run_probe(directory)

            self.assertEqual(report["testing"]["status"], "bootstrap")
            self.assertEqual(report["testing"]["testDirs"], [])
            self.assertEqual(report["testing"]["testCommands"], [])
            self.assertTrue(report["testing"]["baselineRequired"])

    def test_reports_legacy_when_tests_exist_without_a_stable_command(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "tests").mkdir()
            (root / "tests" / "test_example.py").write_text("def test_example(): pass\n", encoding="utf-8")

            report = self.run_probe(root)

            self.assertEqual(report["testing"]["status"], "legacy")
            self.assertEqual(report["testing"]["testDirs"], ["tests"])
            self.assertEqual(report["testing"]["testCommands"], [])
            self.assertEqual(report["testing"]["testFiles"], 1)
            self.assertTrue(report["testing"]["baselineRequired"])

    def test_reports_ready_with_configured_test_directory_and_command(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "spec").mkdir()
            (root / "spec" / "example_test.py").write_text("def test_example(): pass\n", encoding="utf-8")
            (root / ".codex").mkdir()
            (root / ".codex" / "ai-rd-workflow.json").write_text(
                json.dumps({
                    "testDirs": ["spec"],
                    "testCommands": ["python -m unittest discover -s spec"],
                }),
                encoding="utf-8",
            )

            report = self.run_probe(root)

            self.assertEqual(report["testing"]["status"], "ready")
            self.assertEqual(report["testing"]["testDirs"], ["spec"])
            self.assertEqual(report["testing"]["testCommands"], ["python -m unittest discover -s spec"])
            self.assertFalse(report["testing"]["baselineRequired"])

    def test_rejects_test_directory_outside_project(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / ".codex").mkdir()
            (root / ".codex" / "ai-rd-workflow.json").write_text(
                json.dumps({"testDirs": ["../shared-tests"]}),
                encoding="utf-8",
            )

            report = self.run_probe(root)

            self.assertTrue(any("testDirs" in error for error in report["errors"]))


if __name__ == "__main__":
    unittest.main()
