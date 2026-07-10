# Better Coding Skills — ein generisches Skill-Set für KI-Coding-Agenten

> 🇬🇧 **Englisch ist die primäre Doku-Sprache** — diese deutsche README ist
> eine Ergänzung: [README.md](README.md) · Vollständige Referenz:
> [WORKFLOW.md](WORKFLOW.md) · Versionshistorie: [CHANGELOG.md](CHANGELOG.md)
> · Schritt-für-Schritt-Installation je Tool (englisch):
> [Claude Code](docs/install/claude-code.md) ·
> [Codex](docs/install/openai-codex.md) ·
> [Windsurf](docs/install/windsurf.md) · [Cursor](docs/install/cursor.md)

Ein Set aus 10 komponierbaren `SKILL.md`-Dateien, die einem Coding-Agenten
(Claude Code, OpenAI Codex, Cursor, Windsurf und jedem Agenten, der das offene
[Agent-Skills-Format](https://agentskills.io) liest) einen disziplinierten,
wiederholbaren Prozess für die tägliche Softwareentwicklung geben.

Das Ziel: **bessere Ergebnisse bei weniger Token-Verbrauch.** Jeder Skill lädt
nur, wenn seine Aufgabe ansteht (Progressive Disclosure), und jeder kodiert
einen *präskriptiven* Prozess — Iron Laws, harte Gates und explizite
Anti-Pattern-Tabellen statt lockerer Ratschläge, an denen sich der Agent
vorbeimogeln kann.

---

## Der Workflow

```
Session-Start → /better-coding-start  (Boot: Workflow laden + in Constitution verankern)
jede Aufgabe → /better-coding-orient  (Routing + Steering)
                    │
     ┌──────────────┼────────────────┐
  trivial        klein          mittel/groß
     │              │                │
     │        Kurz-Spec      /better-coding-plan
     │              │                │
     └──────┬───────┴────────────────┘
            ▼
 /better-coding-workflow   ←  + /better-coding-frontend (bei UI)
            ▼
 /better-coding-review     ←  + /better-coding-audit (bei Security-Relevanz)
            ▼
 /better-coding-verify  →  Merge / PR / behalten / verwerfen

 wenn etwas kaputt geht: /better-coding-debug
```

## Die 10 Skills

| Skill | Wann | Ändert Code? |
|-------|------|--------------|
| `/better-coding-start` | Einmal pro Session — bootet den Workflow, etabliert die Re-Invoke-Disziplin, verankert einen dauerhaften Workflow-Block in `CLAUDE.md`/`AGENTS.md` | Nein (Constitution nach Rückfrage) |
| `/better-coding-orient` | Jede neue, noch nicht dimensionierte Aufgabe — routet zum richtigen Prozesslevel, erkundet fremde Codebases, bootstrappt Projektregeln | Nein |
| `/better-coding-plan` | Nicht-triviale Features/Refactorings — Spec, Design, Task-Zerlegung | Nein (nur Doku) |
| `/better-coding-workflow` | Jede Implementierung — die Engineering-Disziplin beim Schreiben von Code | Ja |
| `/better-coding-frontend` | Jede UI-Arbeit — Accessibility, UX-States, i18n, Datenschutz | Nur im Build-Modus |
| `/better-coding-review` | Vor dem Merge — read-only Zwei-Stufen-Review eines Diffs/PRs | Nein |
| `/better-coding-audit` | Periodisch/vor Release — Gesamt-Health-Check über 12 Dimensionen | Nein |
| `/better-coding-debug` | Wenn etwas kaputt ist — Root-Cause-first, kein Rumprobieren | Ja (der Fix) |
| `/better-coding-verify` | Vor jeder „fertig"-Aussage — Evidenz-Gate + Branch-Abschluss | Nein |
| `/better-coding-help` | Fragen zum Skill-Set selbst | Nein |

---

## Installation

Jeder Skill ist ein Ordner mit einer `SKILL.md`. Installation = Ordner in das
Verzeichnis kopieren, das dein Tool scannt. **Global** heißt: verfügbar in
allen Coding-Sessions auf dem Rechner. **Projekt** heißt: nur in diesem Repo
(und via Git mit dem Team teilbar).

### Schnellstart (automatisiert, alle vier Tools)

Ein plattformübergreifender Installer (Linux/macOS/Windows, Python 3.8+):

```bash
python install.py               # interaktiv: Scope + Ziel-Tools wählen
python install.py --yes         # global (alle Sessions), Standard-Ziele
python install.py --project --yes         # nur aktuelles Projekt
python install.py --targets all --yes     # zusätzlich Windsurf-/Cursor-native Ordner
```

Ohne Python: die Shell-Skripte tun dasselbe:

```bash
./install.sh                    # macOS / Linux / Git Bash (--project für Projekt)
```

```powershell
.\install.ps1                   # Windows PowerShell (-Project für Projekt)
```

Alle Installer befüllen `.claude/skills` **und** `.agents/skills` — zusammen
decken diese beiden Orte alle vier Tools ab. Danach das Tool neu starten bzw.
eine neue Session beginnen.

### Verzeichnis-Matrix (manuelle Installation)

| Tool | Projekt (dieses Repo) | Global (alle Sessions) |
|------|------------------------|------------------------|
| **Claude Code** | `.claude/skills/` | `~/.claude/skills/` |
| **OpenAI Codex** | `.agents/skills/` | `~/.agents/skills/` |
| **Cursor** | `.cursor/skills/` oder `.agents/skills/` | `~/.cursor/skills/` oder `~/.agents/skills/` |
| **Windsurf (Cascade)** | `.windsurf/skills/` oder `.agents/skills/` | `~/.codeium/windsurf/skills/` oder `~/.agents/skills/` |

Unter Windows ist `~` = `C:\Users\<name>`.

**Der Zwei-Ordner-Trick:** `.claude/skills/` + `.agents/skills/` genügen für
alle vier Tools — Claude Code liest ersteres; Codex, Cursor und Windsurf lesen
letzteres nativ. Cursor und Windsurf lesen zusätzlich auch `.claude/skills/`
(Windsurf: nur wenn „Claude-Config lesen" aktiviert ist). Falls ein Tool
dadurch Skills **doppelt** anzeigt, die Kopie in einem der beiden Ordner
löschen.

### Je Tool im Detail

**Claude Code** (CLI, Desktop-App, IDE-Extensions)

```bash
mkdir -p ~/.claude/skills && cp -r skills/* ~/.claude/skills/     # global
mkdir -p .claude/skills   && cp -r skills/* .claude/skills/       # Projekt
```

Aufruf: automatisch bei passender Aufgabe oder explizit per Slash-Command,
z. B. `/better-coding-plan`. Bei erstmaliger Anlage des Skills-Ordners Claude
Code neu starten.

**OpenAI Codex** (CLI ab v0.76, IDE-Extension, Codex-App)

```bash
mkdir -p ~/.agents/skills && cp -r skills/* ~/.agents/skills/     # global
mkdir -p .agents/skills   && cp -r skills/* .agents/skills/       # Projekt
```

Aufruf: automatisch bei passender Beschreibung, per `$better-coding-plan`
($-Mention) oder `/skills` zum Auflisten. Codex scannt `.agents/skills` in
jedem Verzeichnis vom Arbeitsverzeichnis bis zur Repo-Wurzel.

**Cursor**

```bash
mkdir -p ~/.cursor/skills && cp -r skills/* ~/.cursor/skills/     # global
mkdir -p .cursor/skills   && cp -r skills/* .cursor/skills/       # Projekt
```

Alternativ genügt `.agents/skills/` bzw. `~/.agents/skills/` — Cursor liest
beide Orte automatisch. Aufruf: automatisch, oder `/` im Agent-Chat tippen und
den Skill-Namen suchen.

**Windsurf (Cascade)**

```bash
mkdir -p ~/.codeium/windsurf/skills && cp -r skills/* ~/.codeium/windsurf/skills/  # global
mkdir -p .windsurf/skills           && cp -r skills/* .windsurf/skills/            # Projekt
```

Alternativ genügt `.agents/skills/` bzw. `~/.agents/skills/` — Windsurf liest
beide Orte automatisch. Aufruf: automatisch, oder explizit per
`@better-coding-plan` (@-Mention). Skills nutzen keine Slash-Commands (die
sind in Windsurf für Workflows reserviert).

### Installation prüfen

- **Claude Code:** `/help` ausführen — die `better-coding-*`-Commands müssen
  erscheinen.
- **Codex:** `/skills` ausführen oder `$` tippen — die Skills müssen in der
  Liste stehen.
- **Cursor:** `/` im Agent-Chat tippen und nach `better-coding` suchen.
- **Windsurf:** `@better-coding` tippen — die Skills müssen als Mention
  angeboten werden.
- **Alle Tools:** Eine passende Aufgabe stellen („plane ein neues Feature")
  und auf die Aktivierungszeile achten (`▸ better-coding-plan active — …`).

### Update & Deinstallation

Update: Skill-Ordner ersetzen (oder Install-Skript erneut ausführen).
Deinstallation: die `better-coding-*`-Ordner aus den Skills-Verzeichnissen
löschen, z. B.:

```bash
rm -rf ~/.claude/skills/better-coding-* ~/.agents/skills/better-coding-*
```

### Priorität

Deine `CLAUDE.md`/`AGENTS.md`-Anweisungen **überschreiben Skills**.
Projekt-Skills überschreiben globale Skills gleichen Namens. Skills
überschreiben das Default-Verhalten des Modells, nie deine explizite
Konfiguration.

---

## Nutzung

**Automatisch:** Die Descriptions sind so geschrieben, dass der Agent bei
„bau X", „review das", „auditiere das Repo", „es ist kaputt", „ist das
fertig?" selbst zum richtigen Skill greift — ohne explizite Commands.

**Bewusst verkettet** für größere Arbeit:

```
Session-Boot: start (einmal) → orient → …
Feature:      orient → plan → (Freigabe) → workflow [+frontend] → review → verify
Bug:          debug → workflow (Fix) → review → verify
Health-Check: audit → plan (Roadmap-Punkte) → workflow → review → verify
Trivial-Fix:  orient („skipping planning — trivial change") → workflow
```

**Workflow booten:** `/better-coding-start` einmal pro Session aufrufen — lädt
den ganzen Prozess ins Arbeitsgedächtnis und verankert ihn dauerhaft in der
Constitution (gegen das Entladen in langen Sessions). Danach übernimmt orient.

**Übersicht im Tool:** `/better-coding-help` (bzw. `$`/`@`-Mention) erklärt
das Set, die Ketten und die Bedienung direkt in der Session.

**Zwei Tipps:** Kontext bei ~50 % kompaktieren oder neu starten (lange
Sessions degradieren messbar); harte Gates (Lint, Tests, Security-Scan)
gehören in die CI — Skills machen Checks konsistent, nicht unumgehbar.

---

## Vertiefung

Design-Prinzipien, Community-Vergleich (superpowers, SpecKit, BMAD, GSD) und
die vollständige Workflow-Referenz stehen in der englischen Dokumentation:
[README.md](README.md) und [WORKFLOW.md](WORKFLOW.md). Lizenz: Apache-2.0.
