import tempfile
import unittest
from pathlib import Path

from scripts.validate_skills import read_skill, validate_skill


class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "example"
        self.path.mkdir()
        self.front = ('---\nname: example\ndescription: "Handle example tasks."\n'
                      'metadata:\n  version: "3.0.0"\n  license: Apache-2.0\n---\n\n')

    def write(self, body):
        (self.path / "SKILL.md").write_text(self.front + body, encoding="utf-8")

    def test_complete_self_contained_skill(self):
        (self.path / "references").mkdir()
        (self.path / "references" / "guide.md").write_text("Useful details")
        self.write("Use [guide](references/guide.md) for the special case.")
        self.assertEqual(validate_skill(self.path)[0], [])

    def test_missing_or_escaping_reference_fails(self):
        self.write("Read [missing](references/no.md) and [outside](../other.md).")
        errors, _ = validate_skill(self.path)
        self.assertTrue(any("missing link" in e for e in errors))
        self.assertTrue(any("escapes" in e for e in errors))

    def test_duplicate_metadata_does_not_silently_override(self):
        self.front = self.front.replace("name: example", "name: wrong\nname: example")
        self.write("Body")
        with self.assertRaises(ValueError):
            read_skill(self.path / "SKILL.md")

    def test_yaml_array_is_not_skill_metadata(self):
        (self.path / "SKILL.md").write_text("---\n- example\n---\nBody")
        self.assertTrue(validate_skill(self.path)[0])

    def test_unlinked_reference_is_reported(self):
        (self.path / "references").mkdir()
        (self.path / "references" / "orphan.md").write_text("Unreachable guidance")
        self.write("Body")
        errors, _ = validate_skill(self.path)
        self.assertTrue(any("unlinked" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
