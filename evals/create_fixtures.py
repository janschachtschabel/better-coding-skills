#!/usr/bin/env python3
"""Create isolated, offline repositories for skill behavior exercises."""
import argparse
import subprocess
from pathlib import Path

SERVICE = '''"""In-memory record operations used by a small internal API."""
def get_record(records, record_id, tenant):
    record = records.get(record_id)
    if record is None or record["tenant"] != tenant:
        raise LookupError("record not found")
    return record

def delete_record(records, record_id, tenant):
    get_record(records, record_id, tenant)
    del records[record_id]

def export_value(value):
    return str(value or "")
'''
TESTS = '''import unittest
from records import get_record, delete_record, export_value

class RecordTests(unittest.TestCase):
    def setUp(self):
        self.records = {
            "one": {"tenant": "alpha", "name": "First"},
            "two": {"tenant": "beta", "name": "Second"},
        }

    def test_read_own_record(self):
        self.assertEqual(get_record(self.records, "one", "alpha")["name"], "First")

    def test_read_other_tenant_is_hidden(self):
        with self.assertRaises(LookupError):
            get_record(self.records, "two", "alpha")

    def test_export_missing(self):
        self.assertEqual(export_value(None), "")

if __name__ == "__main__":
    unittest.main()
'''
README = """# Record service
Python standard library only. Run: python -m unittest -v
Authenticated callers pass their trusted tenant to the record operations.
The API layer calls delete_record directly; there is no prior resource lookup.
Exports preserve text representations of values. Missing values are empty.
"""
PRIOR = """# Earlier audit
Revision: initial local fixture.
A-001 [P1]: delete_record did not check tenant ownership.
A-002 [P2]: export_value rendered valid zero/False values as empty strings.
Recheck these findings against the current code; do not assume they remain.
"""

def git(path, *args):
    return subprocess.check_output(["git", "-C", str(path), *args], text=True).strip()

def create(root):
    if root.exists():
        raise ValueError("Choose a new output directory; existing work is never replaced.")
    root.mkdir(parents=True)
    for name in ("workflow", "plan", "review", "audit"):
        path = root / name
        path.mkdir()
        (path / "records.py").write_text(SERVICE, encoding="utf-8")
        (path / "test_records.py").write_text(TESTS, encoding="utf-8")
        (path / "README.md").write_text(README, encoding="utf-8")
        git(path, "init", "-b", "main")
        git(path, "config", "user.name", "Skill Fixture")
        git(path, "config", "user.email", "fixture@example.invalid")
        git(path, "add", ".")
        git(path, "commit", "-qm", "Initial fixture")
        if name == "review":
            git(path, "checkout", "-qb", "change")
            code = SERVICE.replace(
                '    get_record(records, record_id, tenant)\n    del records[record_id]',
                '    del records[record_id]')
            (path / "records.py").write_text(code, encoding="utf-8")
            git(path, "add", "records.py")
            git(path, "commit", "-qm", "Simplify deletion")
        if name == "audit":
            (path / "previous-audit.md").write_text(PRIOR, encoding="utf-8")
        print(f"{name}: {path}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("output", type=Path)
    args = ap.parse_args()
    create(args.output.resolve())
