# Better Coding Skills

**Vier Kernskills für den Alltag, zwei optionale Spezialisten.**
Ein Set für Planung, Umsetzung, Review und Audit mit KI-Coding-Agenten.
Version 3.1 baut auf den ausführlichen Regeln aus v2 auf: besser formuliert,
gegen Community-Skills abgeglichen und gezielt ergänzt. Fachliche Abdeckung
bestimmt den Umfang; kürzere Dateien sind kein eigenständiges Qualitätsziel.
Die Skill-Anweisungen sind Englisch; der Agent antwortet in deiner Sprache.

[English](README.md) · [Installation](INSTALL.md) · [Workflow](WORKFLOW.md) ·
[Migration von v2](docs/migration-v3.md) · [Community-Abgleich](docs/research/community-synthesis-v3.1.md) · [Erhalt der Anweisungen](docs/coverage-v3.1.md)

## Das Set

| Skill | Aufgabe | Installation |
| --- | --- | --- |
| [better-coding-plan](skills/better-coding-plan/SKILL.md) | Anforderungen, Entscheidungen und überprüfbare Arbeitsschritte planen | Kern |
| [better-coding-workflow](skills/better-coding-workflow/SKILL.md) | Coding-Aufgaben umsetzen und fortsetzen: Code schreiben, anbinden, testen, reparieren und fertigstellen | Kern |
| [better-coding-review](skills/better-coding-review/SKILL.md) | Konkrete Fehler in Änderungen und PRs mit Belegen finden | Kern |
| [better-coding-audit](skills/better-coding-audit/SKILL.md) | Risiken, technische Schulden und Roadmap bewerten; alte Befunde erneut prüfen | Kern |
| [better-coding-debug](skills/better-coding-debug/SKILL.md) | Unklare Fehler reproduzieren, Ursachen prüfen und gezielt beheben | Optional |
| [better-coding-frontend](skills/better-coding-frontend/SKILL.md) | UI mit klaren Props, Zuständen und vorhandenen Design-Tokens bauen/prüfen | Optional |

Jeder Skill ist eigenständig nutzbar. Orientierung und Verifikation sind in die
Arbeit integriert. Start-, Orientierungs-, Hilfe- und Verifikationsskill entfallen
als separate Skills. Projektorientierung, Einrichtung von Projektregeln und Artefaktabgleich sind
im Workflow samt Referenz beschrieben; Verifikation gehört zum jeweiligen Skill.
Bewusst ersetzte Prozessregeln sind im Abgleich dokumentiert.

## Installieren

Python 3.8+ genügt. Der Installer benötigt keine zusätzlichen Python-Pakete.

    git clone https://github.com/janschachtschabel/better-coding-skills.git
    cd better-coding-skills
    git switch feat/practical-skills-v3
    python install.py --project /pfad/zum/projekt --targets codex --dry-run
    python install.py --project /pfad/zum/projekt --targets codex

Unter Windows einen Windows-Pfad verwenden. Für Claude Code --targets claude,
für Cursor cursor, für Windsurf windsurf verwenden. --global installiert für
den lokalen Benutzer, --profile all alle sechs Skills,
--skills debug frontend nur die genannten Ergänzungen.

Bestehende Dateien werden nur mit --replace ersetzt und dabei gesichert:

    python install.py --project /pfad/zum/projekt --targets codex --replace --migrate-retired

--migrate-retired verschiebt die vier ausgemusterten v2-Skills in Sicherungen
außerhalb der Skill-Erkennung. Bereits installierte optionale Skills bleiben
bei einer Kerninstallation erhalten. [Optionen und Wiederherstellung](INSTALL.md).

## Beispiele

- **Plan:** „Plane den CSV-Export mit vorhandenen Berechtigungen. Noch nicht implementieren.“
- **Workflow:** „Setze den Plan um und prüfe den tatsächlichen Download.“
- **Review:** „Prüfe den PR gegen seinen Basisbranch. Nur konkrete Befunde, keine Änderungen.“
- **Audit:** „Prüfe erneut gegen den letzten Bericht. Behalte Befund-IDs bei und schlage API-Vereinfachungen vor.“
- **Debug:** „Der Test scheitert nur in CI. Finde und behebe die Ursache.“
- **Frontend:** „SummaryCard mit Titel/Datum, nullable Zeit und optionalem Ort. Fehlende Werte: 'Not specified'. Bestehende Tokens, keine zusätzlichen Animationen.“

Aufruf in Codex: $better-coding-plan; in Claude Code: /better-coding-plan.
Je nach Host wird der passende Skill auch automatisch ausgewählt.

## Die wichtigsten Änderungen in v3.1

- Workflow führt durch die eigentliche Coding-Arbeit: Auftrag oder bestehenden Plan
  aufnehmen, nächsten Schritt wählen, Tests und Code bearbeiten, integrieren, Fehler
  beheben und bis zum fertigen Ergebnis weiterarbeiten. Die Fachregeln sind diesen
  sieben Arbeitsschritten zugeordnet.
- Ausführliche Architektur-, Security-, Fehler- und Testchecklisten stehen wieder
  in den Hauptdateien; zehn Referenzen ergänzen Beispiele und bedingte Verfahren.
- Konkreter Community-Abgleich mit dokumentierten Übernahmen und Anpassungen.
- Technische Schulden, Aufwand/Risiko/Folgewirkung, Quick Wins und Refactoring-Roadmap
  gehören wieder zum Audit.
- Keine künstliche 800-Wörter-Grenze im Validator.
- Keine Pflicht, den vollständigen Code schon im Plan zu schreiben.
- Tests passend zum Risiko; keine neuen Tests nur für einfache Textänderungen.
- Reviews trennen erreichbare Fehler von Vermutungen.
- Audits dokumentieren Abdeckung und Status alter Befunde.
- API-/MCP-Verträge, Sitzungsübergaben und konkrete UI-Props als Referenzen.
- Keine pauschalen Zeilenlimits, Pflichtketten oder erfundenen Audit-Scores.

Die erste v3-Fassung war zu stark gekürzt. Der [Anweisungsabgleich](docs/coverage-v3.1.md)
zeigt, was v3.1 erhält, präzisiert, zusammenführt und ergänzt. Der
[Community-Abgleich](docs/research/community-synthesis-v3.1.md) nennt konkrete Quellen.
Die [Prüfungen](docs/evaluation-v3.1.md) belegen ausgewählte Verhaltensweisen;
eine generell geringere Fehlerrate oder ein bestimmter Tokengewinn ist nicht bewiesen.

## Weiterentwicklung

    python -m pip install -r requirements-dev.txt
    python scripts/validate_skills.py
    python -m unittest discover -s tests -v

[Praxisprüfungen und Trigger-Fälle](evals/README.md) helfen bei weiteren Änderungen.
Verbindliche Projektprüfungen gehören in CI; Skills sind Entscheidungshilfen.
Lizenz: [Apache-2.0](LICENSE). Vorbilder und Abgrenzungen stehen im
[Community-Abgleich](docs/research/community-synthesis-v3.1.md).
