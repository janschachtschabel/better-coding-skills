# Community-Abgleich und Korrektur v3.1

Stand: 10. September 2026. Ausgangspunkt sind die bestehenden Anweisungen aus v2.12.0.
Die fachliche Anleitung wird erhalten, sprachlich präzisiert und durch passende
Community-Muster ergänzt. Die stark gekürzte erste v3-Fassung wird damit ersetzt.
Ein bestimmter Kürzungsprozentsatz ist kein Ziel und kein Qualitätsnachweis.

Die folgenden Primärdateien wurden inhaltlich gelesen. Die tatsächlich abgerufenen
Blob-SHAs stehen im [Quellensnapshot](source-snapshot-v3.1.json). Viele Muster waren
bereits in v2 vorhanden: Sie werden hier als bestätigt oder präzisiert bezeichnet,
nicht fälschlich als neue Erfindungen. Es werden keine fremden Skill-Dateien oder
Skripte unverändert mitgeliefert; neue Formulierungen passen die Ideen an dieses Set an.

## Konkrete Übernahmen und Anpassungen

| Primärquelle | Nützliches Muster | Umsetzung in Better Coding Skills | Bewusste Anpassung |
| --- | --- | --- | --- |
| [Superpowers: writing-plans](https://github.com/obra/superpowers/blob/main/skills/writing-plans/SKILL.md) | Plan für einen Implementierer ohne bisherigen Kontext; Dateien, Verantwortung, konsumierte/produzierte Interfaces, prüfbare Aufgaben | plan: Architektur-/Dateizuordnung, Task-Vertrag, Abhängigkeitsfolge, Typ-/Anforderungsabgleich | Umfangreiche Planung bleibt erhalten. Vollständiger Produktionscode und eine feste Minutenquote sind keine Pflicht für jede Aufgabe. |
| [Superpowers: executing-plans](https://github.com/obra/superpowers/blob/main/skills/executing-plans/SKILL.md) | Plan kritisch übernehmen, Aufgabenstatus führen, jede Aufgabe ausführen und verifizieren, alle Aufgaben fertigstellen | workflow: sieben konkrete Coding-Schritte; tatsächlichen Fortschritt prüfen, vorhandenen Plan fortsetzen, Code und Aufrufer verbinden, Fehler reparieren und weiterarbeiten | Kein obligatorischer Subagentenwechsel, Worktree oder Abschluss-Skill. Routineprobleme selbst lösen, relevante Planabweichungen nachführen, nur echte Nutzerentscheidungen erfragen. |
| [Superpowers: test-driven-development](https://github.com/obra/superpowers/blob/main/skills/test-driven-development/SKILL.md) | Eine beobachtete rote Prüfung zeigt, ob der Test den relevanten Fehler erkennen kann | workflow/debug: Regression vor/nach Änderung, unabhängige Erwartung, echte Produktionslogik, aussagekräftige Assertions | Testqualität wird wieder ausdrücklich angeleitet. Bereits vorhandener oder fremder Code wird nicht gelöscht, um Test-first nachzustellen. |
| [Superpowers: receiving-code-review](https://github.com/obra/superpowers/blob/main/skills/receiving-code-review/SKILL.md) | Befunde technisch nachvollziehen, erst danach beheben; fehlerhaftes Feedback begründet zurückweisen | workflow: Review-Feedback gegen aktuellen Code und Anforderungen prüfen, Änderungen einzeln verifizieren | Unklare Punkte blockieren abhängige Arbeit; unabhängige autorisierte Schritte dürfen weitergehen. Keine starre sprachliche Persona. |
| [Matt Pocock: improve-codebase-architecture](https://github.com/mattpocock/skills/blob/main/skills/engineering/improve-codebase-architecture/SKILL.md) | Wartungsreibung, dünne Wrapper, Testgrenzen, Änderungsschwerpunkte und vorhandene ADRs untersuchen | plan/audit: sinnvolle öffentliche Verträge, tatsächlich verteilte Komplexität und wiederkehrende Änderungskosten prüfen | Keine Pflicht zu neuer Domain-Datei, HTML/CDN-Bericht, festem Fachvokabular oder Subagenten. |
| [Ponytail](https://github.com/DietrichGebert/ponytail/blob/main/skills/ponytail/SKILL.md) | Vor neuen Helfern nach vorhandenen Lösungen suchen; stdlib/Plattform nutzen; erst Datenfluss verstehen | workflow: Wiederverwendung, angemessene Abhängigkeiten, Scope-Kontrolle und verständliche Änderungen | Kürze darf keine angeforderte Funktion, Berechtigungsprüfung oder Testqualität entfernen. Keine dauerhafte globale Persona oder extremen Intensitätsmodi. |
| [Ponytail Review](https://github.com/DietrichGebert/ponytail/blob/main/skills/ponytail-review/SKILL.md) | Konkrete unnötige Komplexität mit Ersatz benennen | review/workflow: tatsächliche Duplikation, ungenutzte Flexibilität und unnötige Abhängigkeiten prüfen | Die Gesamtprüfung enthält weiterhin Security und Korrektheit. Negative Zeilenbilanz ist kein Erfolgsmaß; eine einzelne Implementierung macht eine Abstraktion nicht automatisch falsch. |
| [Anthropic: frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) | Design aus Thema, Zielgruppe und Brief ableiten; bewusste Hierarchie, Sprache und Screenshot-Selbstkritik | frontend: offene Gestaltung begründen, reale Inhalte verwenden, Ergebnis gegen den Brief prüfen | Bestehende Tokens, Screenshots und verlangte Zurückhaltung haben Vorrang. Keine ungefragten Schatten, Animationen oder neue Farbwelt. |
| [Vercel: React Best Practices](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/SKILL.md) | Waterfalls und Bundle-Kosten vor Mikrooptimierung; Server-/Client-Grenzen und Request-Zustand beachten | frontend/review: unabhängige Reads, kritische Assets, Serialisierung, SSR-Isolation, Effekte und messbare Renderkosten | Gilt passend zum tatsächlichen Stack und installierten Framework/Compiler. Keine automatische React-Migration, Memoization oder zusätzliche Cache-Bibliothek. |
| [Vercel: Web Design Guidelines](https://github.com/vercel-labs/agent-skills/blob/main/skills/web-design-guidelines/SKILL.md), [Regeltext](https://github.com/vercel-labs/web-interface-guidelines/blob/main/command.md) | Konkrete Semantik-, Fokus-, Formular-, Inhalts- und Layoutprüfungen mit Fundstelle | frontend: ausführliche Accessibility-/UX-Checklisten und nachvollziehbare Review-Befunde | Produktkonventionen und native Semantik zählen. Keine zusätzlichen Keyboard-Handler auf nativen Buttons allein wegen einer generischen Regel; keine feste Listenlänge als Virtualisierungspflicht. |
| [Anthropic: mcp-builder](https://github.com/anthropics/skills/blob/main/skills/mcp-builder/SKILL.md) | Gute Discovery, Schemas, begrenzte Ergebnisse, hilfreiche Fehler und realistische Tool-Evaluierung | workflow/contracts: IDs/Provenienz erhalten, Pagination, Fehlerszenarien, Tool- und Workflow-Verträge | Vorhandenen SDK/Stack prüfen. Tool-Abdeckung nach Nutzerflows und Anforderungen; keine pauschale Sprach-/Transportwahl oder künstliche Tool-Anzahl. |
| [OpenAI: gh-fix-ci](https://github.com/openai/skills/blob/main/skills/.curated/gh-fix-ci/SKILL.md) | Fehlgeschlagene Checks und Logs auflösen, Ursache eingrenzen, Umgebung vergleichen | debug/ci: Repository, Branch, Commit und Run eindeutig bestimmen; Ersatzlauf verifizieren | Vorhandene GitHub-Verbindung oder CLI nutzen. Bereits erteilte Fix-Autorisierung gilt weiter; externe CI nur über tatsächlich verfügbaren Zugriff. |
| [Playwright Skill](https://github.com/lackeyjb/playwright-skill/blob/main/skills/playwright-skill/SKILL.md) | Reale Browserausführung, richtige Serveradresse, vorhandene Werkzeuge und temporäre Automatisierung | frontend/browser-check: condition-based waits, robuste Locators, Screenshots plus Interaktionsprüfung | Kein zweiter Harness oder dauerhafter Server ohne Bedarf; kein Screenshot als Beweis für eine erfolgreiche Mutation. |

Die Anhänge gehören zur jeweiligen Skill-Installation. Kritische Kernregeln stehen
direkt im Body; Links mit klaren Einsatzbedingungen ergänzen sie. Der
[Anweisungsabgleich](../coverage-v3.1.md) zeigt detailliert, was aus v2 erhalten,
zusammengeführt oder begründet ersetzt wurde.

## Fachliche Korrekturen statt pauschaler Regeln

Einige frühere Regeln waren zu allgemein. Ihre Absicht bleibt erhalten, ihre
Anwendbarkeit wird präzisiert:

- CSRF anhand browserseitig angehängter Authentifizierung und wirksamer
  Framework-/Origin-Abwehr prüfen; nicht für jede POST-API blind einen Token fordern.
  [OWASP CSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html).
- SSRF bis zur tatsächlichen Zieladresse verfolgen, einschließlich DNS/Redirects;
  JWT-Prüfung umfasst erwartete Algorithmen, Signatur und relevante Claims.
  [OWASP SSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html),
  [OWASP JWT](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_for_Java_Cheat_Sheet.html).
- Ein gültiger Nullwert kann einen Guard erfordern. Eine zufällig bestandene
  Wiederholung beweist keinen behobenen Flake. Ein datenbankinterner Commit und
  eine externe Mutation benötigen unterschiedliche Recovery-Überlegungen.
- Accessibility-Kriterien und Ausnahmen müssen zur tatsächlichen Interaktion
  passen. Automatischer Scan, Screenshot, Keyboard- und Screenreader-Prüfung werden
  getrennt dokumentiert. [WCAG 2.2](https://www.w3.org/TR/WCAG22/),
  [WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/).
- Die frühere selbst gesetzte 800-Wörter-Grenze entfällt. Der Validator prüft
  Format und Verweise; für descriptions gilt die Formatgrenze von 1.024 Zeichen.
  [Agent Skills Specification](https://agentskills.io/specification).

## Umfang, Quellen und Grenzen

Die aktuellen [Größenangaben](instruction-size-v3.1.json) sind reproduzierbare
Wort-/Byte-/Zeilenzahlen, keine Modell-Tokenmessung und keine Qualitätsnote.
Der [Evaluierungsbericht](../evaluation-v3.1.md) unterscheidet Strukturprüfungen,
beobachtetes Verhalten und noch nicht untersuchte Einsatzfälle.

Der [frühere Recherchebericht](community-skills-2026-09-10.md) enthält den damaligen
Community-/Popularitätssnapshot und die Messung des ersten, zu stark gekürzten
Entwurfs. Seine Kürzungswerte beschreiben nicht v3.1. Beliebtheit war ein Hinweis
für die Quellenauswahl, kein Ersatz für die Prüfung einzelner Anweisungen.

Die Sammlung behält ihre bereits erklärte Apache-2.0-Lizenz. Der ursprüngliche
Repo-Text wird weiterentwickelt; externe Projekte behalten ihre jeweiligen Lizenzen.
Dieser Abgleich behauptet weder die pauschale Überlegenheit eines Frameworks noch
eine gemessene Verbesserung von Fehlerrate, Gesamttokens oder Laufzeit.
