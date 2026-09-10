#!/usr/bin/env python3
"""Create isolated security-review and frontend-review inputs without network use."""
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
    print(security)
    print(frontend)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    create(parser.parse_args().output.resolve())
