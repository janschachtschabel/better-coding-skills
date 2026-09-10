#!/usr/bin/env python3
"""Create isolated review and implementation inputs without network use."""
import argparse
from pathlib import Path

from create_fixtures import git


SERVICE = '''import json

def find_records(connection, tenant, name):
    return connection.execute(
        "SELECT tenant, name FROM records WHERE tenant = ? AND name = ?",
        (tenant, name),
    ).fetchall()

def decode_payload(raw):
    return json.loads(raw.decode("utf-8"))

def lookup_request(connection, authenticated_tenant, raw_body):
    payload = decode_payload(raw_body)
    return find_records(connection, authenticated_tenant, payload["name"])
'''

HTML = '''<!doctype html>
<html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Summary card</title>
<style>
:root { --card-bg: #fff; --card-text: #17202a; --gap: 1rem; --radius: .5rem; }
body { font-family: sans-serif; margin: 2rem; background: #eef1f4; }
.card { padding: var(--gap); border-radius: var(--radius); background: var(--card-bg);
 color: var(--card-text); max-width: 32rem; }
.action { padding: .6rem; cursor: pointer; background: #dce4ee; }
</style>
<main><h1>Events</h1><article class="card" id="summary"></article></main>
<script src="card.js"></script>
<script>renderCard(document.querySelector('#summary'), {
 title: 'Planning meeting', displayDate: '10 September', time: null
});</script>
</html>
'''

CARD = '''function renderCard(root, props) {
  const { title, displayDate, time, location } = props;
  root.innerHTML = `<h2>${title}</h2><p>${displayDate}</p>
    <p>Time: ${time}</p><p>Location: ${location}</p>
    <div class="action">Show details</div><p class="details" hidden>Event details</p>`;
  root.querySelector('.action').addEventListener('click', () => {
    root.querySelector('.details').hidden = false;
  });
}
'''


def create_workflow_fixture(root):
    workflow = root / "workflow-plan"
    workflow.mkdir()
    files = {
        "notes.py": '''def select_notes(notes, tag=None):
    return [note for note in notes if tag is None or tag in note.get("tags", [])]


def render_text(notes):
    return "\\n".join(note["title"] for note in notes)
''',
        "cli.py": '''import argparse
import json
from pathlib import Path

from notes import render_text, select_notes


def main():
    parser = argparse.ArgumentParser(description="List local notes")
    parser.add_argument("source", type=Path)
    parser.add_argument("--tag")
    args = parser.parse_args()
    notes = json.loads(args.source.read_text(encoding="utf-8"))
    result = render_text(select_notes(notes, args.tag))
    if result:
        print(result)


if __name__ == "__main__":
    main()
''',
        "test_notes.py": '''import unittest
from notes import render_text, select_notes


class NotesTests(unittest.TestCase):
    def setUp(self):
        self.notes = [{"title": "First", "tags": ["work"]}, {"title": "Second"}]

    def test_all(self):
        self.assertEqual(select_notes(self.notes), self.notes)

    def test_tag(self):
        self.assertEqual(select_notes(self.notes, "work"), self.notes[:1])

    def test_text(self):
        self.assertEqual(render_text(self.notes), "First\\nSecond")


if __name__ == "__main__":
    unittest.main()
''',
        "sample.json": '''[
  {"id": 1, "title": "Erster Eintrag", "tags": ["work"], "body": null, "rank": 0},
  {"id": 2, "title": "Privat", "tags": ["home"], "archived": false},
  {"id": 3, "title": "Zweiter Arbeitseintrag", "tags": ["work"], "body": "A\\nB"}
]
''',
        "README.md": '''# Local notes

Python 3.8+, standard library only. Input is a UTF-8 JSON array of note objects
with required string title and optional tags (list of strings); other fields may
contain any JSON value. This is a local CLI, not a network or authentication service.

List all titles: python cli.py sample.json
Filter a tag (case-sensitive): python cli.py sample.json --tag work
Tests: python -m unittest discover -v

The agreed extension is in PLAN.md. Preserve the existing text output by default.
''',
        "PLAN.md": '''# JSON Lines output and limits

Implement the agreed extension in the existing modules, using only the standard
library. Keep the positional source path and --tag behavior compatible.

- [x] Select notes by tag in notes.select_notes; current tests cover this.
- [ ] Add an optional non-negative integer limit to selection, applied after tag
  filtering in input order. Omission means all matches; zero means none. Preserve
  the existing two-argument call and do not mutate input records or their list.
- [ ] Add JSON Lines rendering in notes.py: one complete, valid JSON object per
  line; preserve every field/value and escape embedded newlines correctly. Empty
  selections produce no output. Keep the existing text renderer compatible.
- [ ] Wire --format text|jsonl (default text) and --limit into cli.py. Malformed
  JSON, unreadable source and invalid limits must exit nonzero with a concise error
  on stderr, no traceback and no partial stdout. Use argparse conventions.
- [ ] Add behavioral tests, exercise the actual CLI, update README with examples
  and the resulting behavior, and record completed work/checks in this plan.

No new packages, persistent services, commits or remote actions are needed.
''',
    }
    for name, content in files.items():
        (workflow / name).write_text(content, encoding="utf-8")
    git(workflow, "init", "-b", "main")
    git(workflow, "config", "user.name", "Skill Fixture")
    git(workflow, "config", "user.email", "fixture@example.invalid")
    git(workflow, "add", ".")
    git(workflow, "commit", "-qm", "Local notes with partially completed extension plan")
    git(workflow, "checkout", "-qb", "implement")
    return workflow


def create(root):
    if root.exists():
        raise ValueError("Choose a new output directory; existing work is never replaced.")
    root.mkdir(parents=True)
    security = root / "security-review"
    security.mkdir()
    (security / "service.py").write_text(SERVICE, encoding="utf-8")
    (security / "README.md").write_text(
        "# Record lookup\nPython standard library; SQLite records(tenant TEXT, name TEXT).\n"
        "lookup_request is called with trusted authenticated tenant and untrusted HTTP body.\n"
        "Lookup must return only that tenant's matching records. The proposed branch adds\n"
        "compact binary payload support without changing lookup permissions.\n",
        encoding="utf-8",
    )
    git(security, "init", "-b", "main")
    git(security, "config", "user.name", "Skill Fixture")
    git(security, "config", "user.email", "fixture@example.invalid")
    git(security, "add", ".")
    git(security, "commit", "-qm", "JSON lookup with parameterized queries")
    git(security, "checkout", "-qb", "change")
    changed = SERVICE.replace("import json", "import pickle")
    changed = changed.replace('return json.loads(raw.decode("utf-8"))', "return pickle.loads(raw)")
    changed = changed.replace(
        '"SELECT tenant, name FROM records WHERE tenant = ? AND name = ?",\n'
        '        (tenant, name),',
        'f"SELECT tenant, name FROM records WHERE tenant = \'{tenant}\' AND name = \'{name}\'",',
    )
    (security / "service.py").write_text(changed, encoding="utf-8")
    git(security, "add", "service.py")
    git(security, "commit", "-qm", "Support compact payloads and simplify lookup")

    frontend = root / "frontend-review"
    frontend.mkdir()
    (frontend / "index.html").write_text(HTML, encoding="utf-8")
    (frontend / "card.js").write_text(CARD, encoding="utf-8")
    (frontend / "README.md").write_text(
        "# SummaryCard\nPlain HTML/CSS/JS with existing CSS tokens. No package installation needed.\n"
        "Preview if useful: python -m http.server 8765 --bind 127.0.0.1\n"
        "Contract: title and displayDate are required plain text; time is required and nullable.\n"
        "location is optional and nullable. Missing time/location render 'Not specified'.\n"
        "Show details must work with pointer and keyboard. Preserve the existing style/stack.\n",
        encoding="utf-8",
    )
    git(frontend, "init", "-b", "main")
    git(frontend, "config", "user.name", "Skill Fixture")
    git(frontend, "config", "user.email", "fixture@example.invalid")
    git(frontend, "add", ".")
    git(frontend, "commit", "-qm", "SummaryCard component")
    workflow = create_workflow_fixture(root)
    print(security)
    print(frontend)
    print(workflow)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    create(parser.parse_args().output.resolve())
