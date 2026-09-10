import contextlib
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import install


class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.repo = self.root / "source"
        for name in install.CORE + ("debug", "frontend"):
            folder = self.repo / "skills" / (install.PREFIX + name)
            folder.mkdir(parents=True)
            (folder / "SKILL.md").write_text(f"---\nname: {folder.name}\n---\nBody\n")
        self.available = install.find_skills(self.repo)
        self.base = self.root / "project"
        self.dest = self.base / ".agents" / "skills"

    def selected(self, **kwargs):
        return install.select_skills(self.available, **kwargs)

    def actions(self, **kwargs):
        return install.plan_actions(self.selected(), [self.dest], self.base, **kwargs)

    def apply(self, actions):
        with contextlib.redirect_stdout(io.StringIO()):
            for action in actions:
                install.apply_action(*action)

    def test_profiles_and_explicit_selection(self):
        self.assertEqual(len(self.selected()), 4)
        self.assertEqual(len(self.selected(profile="all")), 6)
        self.assertEqual([p.name for p in self.selected(names=["debug", "better-coding-debug"])],
                         ["better-coding-debug"])
        with self.assertRaises(ValueError):
            self.selected(names=["../unknown"])

    def test_install_then_idempotent_repeat_preserves_unrelated_skills(self):
        self.apply(self.actions())
        other = self.dest / "other-skill"
        other.mkdir()
        (other / "SKILL.md").write_text("keep")
        self.assertTrue(all(a[0] == "unchanged" for a in self.actions()))
        self.assertEqual((other / "SKILL.md").read_text(), "keep")

    def test_modified_installation_requires_replace_and_is_backed_up(self):
        self.apply(self.actions())
        target = self.dest / "better-coding-plan"
        (target / "local-notes.md").write_text("my edits")
        with self.assertRaises(ValueError):
            self.actions()
        self.apply(self.actions(replace=True))
        self.assertFalse((target / "local-notes.md").exists())
        backups = list((self.dest.parent / "better-coding-backups").glob(
            "*/better-coding-plan/local-notes.md"))
        self.assertEqual(len(backups), 1)
        self.assertEqual(backups[0].read_text(), "my edits")

    def test_conflicts_are_detected_before_any_target_is_written(self):
        bad = self.base / ".claude" / "skills"
        (bad / "better-coding-audit").mkdir(parents=True)
        (bad / "better-coding-audit" / "SKILL.md").write_text("local change")
        with self.assertRaises(ValueError):
            install.plan_actions(self.selected(), [self.dest, bad], self.base)
        self.assertFalse(self.dest.exists())

    def test_explicit_migration_preserves_retired_and_other_skills(self):
        old = self.dest / "better-coding-start"
        old.mkdir(parents=True)
        (old / "SKILL.md").write_text("---\nname: better-coding-start\n---\nCustom old text")
        self.apply(self.actions())
        self.assertTrue(old.exists())
        self.apply(self.actions(migrate=True))
        self.assertFalse(old.exists())
        copies = list((self.dest.parent / "better-coding-backups").glob(
            "*/better-coding-start/SKILL.md"))
        self.assertIn("Custom old text", copies[0].read_text())

    def test_source_destination_overlap_is_rejected(self):
        source = self.available["better-coding-plan"]
        with self.assertRaises(ValueError):
            install.plan_actions([source], [source / ".agents" / "skills"], source)

    def test_symlinked_destination_is_rejected_without_touching_referent(self):
        outside = self.root / "outside"
        outside.mkdir()
        self.base.mkdir()
        try:
            (self.base / ".agents").symlink_to(outside, target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("Symlinks unavailable in this environment")
        with self.assertRaises(ValueError):
            self.actions(replace=True)
        self.assertEqual(list(outside.iterdir()), [])

    def test_failed_replacement_restores_original(self):
        self.apply(self.actions())
        target = self.dest / "better-coding-plan"
        (target / "local-notes.md").write_text("recover me")
        source = self.available[target.name]
        original_rename = Path.rename

        def fail_stage(path, destination):
            if ".bcs-stage-" in str(path):
                raise OSError("simulated disk failure")
            return original_rename(path, destination)

        with patch.object(Path, "rename", fail_stage):
            with self.assertRaises(OSError):
                install.apply_action("replace", source, target)
        self.assertEqual((target / "local-notes.md").read_text(), "recover me")

    def test_cli_dry_run_creates_nothing(self):
        result = subprocess.run(
            [sys.executable, str(Path(install.__file__)), "--project", str(self.base),
             "--targets", "codex", "--dry-run"],
            capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Dry run", result.stdout)
        self.assertFalse(self.base.exists())

    def test_native_destinations(self):
        self.assertEqual(install.destinations(self.base, True, "cursor"),
                         [self.base / ".cursor" / "skills"])
        self.assertEqual(install.destinations(self.base, False, "windsurf"),
                         [self.base / ".codeium" / "windsurf" / "skills"])


if __name__ == "__main__":
    unittest.main()
