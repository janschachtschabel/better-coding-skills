# Anweisungsabgleich: v2 → v3.1

Die Aufgabe ist, die bestehenden Coding-Skills mit Community-Vorbildern abzugleichen,
besser zu formulieren und sinnvoll zu ergänzen. Die erste v3-Fassung hat stattdessen
zu viel fachliche Anleitung entfernt. v3.1 korrigiert das auf Basis der ursprünglichen
sechs fachlichen Skills; sie ist keine bloße Erweiterung der stark gekürzten Texte.

Vergleichsbasis ist [v2.12.0, Commit ec5fa46](https://github.com/janschachtschabel/better-coding-skills/tree/ec5fa46bd3632c8e040b8160b1059f7acf47be31/skills).
Der erste v3-Entwurf liegt historisch bei
[58162e5](https://github.com/janschachtschabel/better-coding-skills/tree/58162e5aa370607b4f1665430eddf54534b75be6/skills).
Dieser Abgleich dokumentiert fachliche Themen und bewusste Verhaltensänderungen;
er behauptet keine mechanisch gemessene hundertprozentige semantische Gleichheit.

**Erhalten/präzisiert** bedeutet: Die konkrete Anweisung ist weiterhin vorhanden,
mit korrigierter Bedingung oder klarerer Formulierung. **Zusammengeführt** bezeichnet
einen neuen, benannten Ort. **Ersetzt** benennt eine bewusst veränderte Regel.
Die Kernchecklisten stehen direkt in den SKILL.md-Dateien. Referenzen ergänzen
Beispiele und bedingte Verfahren; die Hauptdatei nennt ihren Einsatzzeitpunkt.

## Planung

Ziel: [better-coding-plan](../skills/better-coding-plan/SKILL.md).

| Anweisungen aus v2 | Behandlung in v3.1 |
| --- | --- |
| Spezifikation als Verbindung zwischen Absicht und Implementierung | Erhalten; Anforderungen, Entscheidungen und Änderungen bleiben nachvollziehbar. |
| Umfang bestimmen, vorhandenen Code und Projektregeln prüfen | Erhalten; konkrete Planungstiefe für trivial/klein/mittel/groß direkt im Skill. |
| Anforderungen, Nutzerziele, Randfälle und nichtfunktionale Ziele klären | Erhalten; relevante Unbekannte nach Repo-Prüfung klären, ohne Fragenquote. |
| Alternative Ansätze, Kosten, Risiken und Empfehlung | Erhalten; Vergleich bei echten Trade-offs statt erzwungener Alternativen für etablierte Muster. |
| Designdokument mit Kontext, Scope, Architektur, Dateien, Datenfluss, Schnittstellen und Datenmodell | Erhalten; vollständige Vorlage im Haupttext. |
| Modularität und Abhängigkeitsrichtung | Präzisiert: tatsächliche Projektarchitektur, klare Verantwortung und sinnvolle Schnittstellen; keine obligatorische Architektur-Migration. |
| UI-Zustände, i18n, Datenschutz, Fehler/Secrets, Performance und Observability | Erhalten; nach tatsächlicher Anforderung anwendbar, im Plan mit Entscheidung und Prüfung. |
| Aufgaben mit Dateien, Interfaces, Abhängigkeiten, Tests und Rücknahme | Erhalten; überprüfbare Teilergebnisse statt geschätzter Minuten pro Schritt. |
| Keine unbestimmten Aufgaben, konsistente Typen und Akzeptanzkriterien | Erhalten; konkrete Eingaben, Ergebnisse und Fehlerfälle. Echte Unbekannte werden Untersuchungsaufgaben. |
| Test-first, Regression, Self-Review und Planpflege | Erhalten; passende Nachweise je Aussage und explizite Aktualisierung bei neuen Erkenntnissen. |
| Vollständiger Produktionscode in jedem Plan | Ersetzt: konkrete Verträge, Testfälle und klärende Skizzen; vollständiger Code weiterhin möglich, wenn angefordert. |
| Freigabe und Skill-Neuladen pro Phase | Ersetzt: reine Planung endet beim Plan; bereits beauftragte Umsetzung läuft weiter. Kontext wird bei Bedarf aktualisiert. |

Neu: Prüfung, ob Schnittstellen sinnvolle Komplexität verbergen oder nur viele dünne
Wrapper erzeugen; neue Pfade werden als Vorschläge markiert. Das
[Planbeispiel](../skills/better-coding-plan/references/plan-example.md) ergänzt den
Haupttext, ersetzt ihn nicht.

## Coding-Workflow

Ziel: [better-coding-workflow](../skills/better-coding-workflow/SKILL.md).

| Anweisungen aus v2 | Behandlung in v3.1 |
| --- | --- |
| Verstehen, Planen, Implementieren, Prüfen, Diff lesen, Dokumentation aktualisieren | Sieben konkrete Ausführungsschritte führen die Coding-Arbeit; Fachregeln stehen im jeweils passenden Schritt. |
| Kleinste passende Änderung, YAGNI, bestehende Helfer und Bibliotheken wiederverwenden | Erhalten; Sicherheits- und Qualitätsanforderungen dürfen nicht wegrationalisiert werden. |
| Proaktive Modularisierung, zusammengehörige Funktionen, klare Verantwortlichkeiten | Erhalten; Zeilen-/Parameterzahlen sind Hinweise zur Untersuchung, keine automatischen Defekte. |
| Abhängigkeiten prüfen, keine erfundenen Pakete/APIs, Quellen und Versionen lesen | Erhalten; vorhandene Projektlösung vor zusätzlicher Abhängigkeit prüfen. |
| Fehler nicht verschlucken, Secrets schützen, Eingaben validieren, sichere Queries/Prozesse | Erhalten und um Ressourcenberechtigungen, Retry-/Cancellation-Verhalten und externe Teilerfolge ergänzt. |
| Red/Green/Refactor, Fehler reproduzieren, Verhalten vor Refactoring feststellen | Erhalten; bereits existierenden Code nicht löschen, um Test-first nachzustellen. |
| Unabhängige deterministische Tests, Mock-Grenzen, sinnvolle Assertions | Wieder vollständig im Haupttext; Test muss einen konkreten Produktionsfehler erkennen können. |
| Tests niemals zum Bestehen abschwächen | Direkt im Haupttext erhalten; falsche Tests müssen begründet korrigiert werden. |
| Verifikation mit tatsächlichen Ergebnissen, Grenzen offenlegen | Erhalten und um eine Tabelle pro Aussageart ergänzt: Bug, Feature, Build, Schnittstelle, CI, Deployment. |
| Kommentare, API-Dokumentation, Changelog/Migration, technische Entscheidungen | Erhalten; Sprach-/Dokumentationskonventionen des Projekts beachten. |
| Saubere Commits, Scope-Kontrolle, Review-Feedback erst prüfen | Erhalten; fremde Änderungen bleiben erhalten, externe Aktionen brauchen bestehende Autorisierung. |
| Kontextpflege und Fortsetzung langer Arbeiten | Erhalten in Haupttext und Handoff-Referenz; keine unbelegte universelle 50-Prozent-Grenze. |

Neu bzw. erweitert: [API-/MCP-/LLM-Verträge](../skills/better-coding-workflow/references/contracts.md),
[Projektorientierung und Artefaktabgleich](../skills/better-coding-workflow/references/project-context.md),
[Sitzungsübergabe](../skills/better-coding-workflow/references/handoff.md).

Die Workflow-Nachbesserung innerhalb v3.1 behebt eine zusätzliche Schwäche der
ersten Korrektur: Ein knapper Ablauf über einer langen Regelliste erklärte die
praktische Ausführung zu wenig. Die Rolle war in v2 und v3.1 weiterhin Umsetzung;
die Anleitung führt nun ausdrücklich durch diese Arbeit. Neu konkretisiert sind
das Übernehmen eines teilweise erledigten Plans, die Auswahl abhängiger Aufgaben,
das Schreiben und Anbinden des Codes, Fehlerbehebung und Fortsetzung bis zum
vollständigen Nutzerziel. Die früheren 13 Fachabschnitte sind den sieben Phasen
zugeordnet; ihre Substanz wurde dabei erhalten. Der unbedingte Commit im TDD-Ablauf
ist an vorhandene Autorisierung und einen sinnvollen Abschluss gebunden.

## Review

Ziel: [better-coding-review](../skills/better-coding-review/SKILL.md).

| Anweisungen aus v2 | Behandlung in v3.1 |
| --- | --- |
| Klarer Review-Gegenstand, Spezifikation und Read-only-Modus | Erhalten; Basis/Head, Merge-Base, gestagte/ungestagte und neue Dateien explizit berücksichtigen. |
| Spezifikation und Codequalität getrennt prüfen | Erhalten; ein Spec-Fehler verhindert nicht mehr die weitere Security-/Korrektheitsprüfung. |
| Struktur-, Detail- und Randfallpass | Erhalten als drei Prüfperspektiven; kein sinnloses mehrfaches Lesen identischer Dateien. |
| SQL/NoSQL/Command/Template-Injection, XSS, Deserialisierung, CSRF | Konkrete Prüfpunkte wieder im Haupttext; CSRF abhängig vom tatsächlichen Authentifizierungsmechanismus. |
| Authentifizierung, Autorisierung/IDOR, JWT/Sessions, Pfade, Uploads, SSRF, Secrets, Abuse-Limits, Header | Konkrete Prüfpunkte erhalten; wirksame Middleware/Deployment-Kontrollen und Gegenbeweise prüfen. |
| Null/Randwerte, Off-by-one, Nebenläufigkeit, Zeit, Unicode, Präzision, Fehler, Konsistenz und Ressourcen | Erhalten; Zeitpunkt, lokales Datum und Wiederholung werden unterschieden. |
| N+1, unbeschränkte Arbeit, Indizes, Blocking, Caching, Speicher, Frontend und Algorithmen | Erhalten; fehlendes Caching oder Memoization ist allein kein Defekt. |
| Wartbarkeit, Testqualität, Dokumentation und konfigurierte Tools | Erhalten; konkrete Wartungskosten und Prozesslücken von Produktionsfehlern trennen. |
| Jeden Befund im Quelltext bestätigen, Schweregrad und konkrete Abhilfe | Erhalten und um erreichbaren Auslöser, Gegenbeweise und Reproduktion erweitert. |
| Kategorieabdeckung, vorbestehende Probleme, Abschlussurteil | Erhalten; reviewed/sampled/not reviewed/not applicable statt irreführendem pauschalem PASS. |
| Lockfiles ausschließen, starre 400-Zeilen-Grenze, Style-Nits als Defekte | Ersetzt: relevante Auswirkungen prüfen, größere Reviews in Batches bearbeiten, Geschmack getrennt behandeln. |

Die [zusätzlichen Prüfperspektiven](../skills/better-coding-review/references/review-lenses.md)
helfen beim Widerlegen vermuteter Fehler. Sie ersetzen die ausführliche Kerncheckliste nicht.

## Audit

Ziel: [better-coding-audit](../skills/better-coding-audit/SKILL.md).

| Anweisungen aus v2 | Behandlung in v3.1 |
| --- | --- |
| Mehrere fachliche Perspektiven, Projektkartierung, breite und tiefe Prüfung | Erhalten; Perspektiven werden nicht als tatsächlich beteiligte Fachleute ausgegeben. |
| Quick / Standard / Deep | Erhalten; Standard/Deep prüfen alle anwendbaren Bereiche mit dokumentierter Abdeckung. |
| Architektur, Security, Logik, Datenbank, Performance, API | Alle sechs detaillierten Prüfkategorien wieder im Haupttext. |
| Frontend, Tests, Wartbarkeit, Dependencies/Supply Chain, Dokumentation, Operations | Alle sechs detaillierten Prüfkategorien wieder im Haupttext. |
| Scannerbefunde verifizieren, tatsächliche Fundstelle, Risiko und Fix | Erhalten; exakte Version, Konfiguration, Erreichbarkeit und primäre Advisory prüfen. |
| Technische Schulden in sechs Kategorien | Erhalten: Security, Architektur, Tests, Abhängigkeiten, Dokumentation, Infrastruktur. |
| Aufwand, Nichtbehebungsrisiko und sich verstärkende Folgewirkung | Wieder verpflichtender Bestandteil ausführlicher Audits; konkrete Evidenz statt erfundener Einträge. |
| Executive Summary, Top-Probleme, vollständige Befunde, Quick Wins, Refactoring-Roadmap | Erhalten; Roadmap mit Voraussetzungen, Reihenfolge, Aufwand und Verifikation. |
| Scorecard und gewichtete Gesamtnote | Als angeforderter Modus erhalten; Rubrik/Gewichte offenlegen. Standardurteil nennt Blocker und Evidenzgrenzen. |
| Bericht speichern und automatisch committen | Angeforderter/konventionsgemäßer Bericht bleibt möglich; Commit nur bei Autorisierung. |

Neu: stabile Befund-IDs, Wiederholungsprüfung mit vier Statuswerten, Trennung neuer
Fehler von behobenen/weiter bestehenden Problemen und funktionale Vorschläge mit
Nutzwert und kleinster sinnvoller Umsetzung. Die
[Berichtsreferenz](../skills/better-coding-audit/references/audit-guide.md) unterstützt
diese Tabellen; ein voller Audit wird nicht auf deren Kurzfassung reduziert.

## Debugging und Frontend

| Skill / frühere Anleitung | Behandlung in v3.1 |
| --- | --- |
| Debug: Reproduktion, Datenfluss rückwärts verfolgen, Mustervergleich, Bisect | Erhalten; Bisect in isolierter Arbeitskopie, Hypothesen vor Bestätigung unterscheiden. |
| Debug: eine Hypothese prüfen, Regression, Originalfehler und Nachbarpfade testen | Erhalten; keine übereinander gestapelten spekulativen Patches. |
| Debug: Tests, Builds, Performance, Produktion, Concurrency und Security getrennt untersuchen | Alle sechs konkreten Abschnitte erhalten. Flakiness kann aus Test, Produkt oder Umgebung stammen. |
| Debug: Null-Guard generell als Symptombehandlung verbieten | Korrigiert: gültiges null kann einen Guard erfordern; ungültiges null braucht Ursachenklärung. |
| Debug: Drei-Versuche-Abbruch und starre Root-Cause-Sperre | Ersetzt durch neue Evidenz/Hypothese nach Fehlschlägen; autorisierte Incident-Eindämmung kann zuerst erfolgen. |
| Debug: Prävention und Post-mortem | Erhalten, an Schwere und Wiederholung angepasst; ein Bericht beweist keine vollständige Beseitigung aller Varianten. |
| Frontend: Accessibility, UX/Formulare/Zustände, Design, Responsive, i18n, Privacy, Performance, Tests | Alle acht Bereiche mit konkreten Regeln im Haupttext erhalten. |
| Frontend: Keyboard, Fokus, Kontrast, Semantik, Zoom/Reflow, Zielgrößen | Erhalten; technische Kriterien und Ausnahmen präzisiert, pauschale Rechtsbehauptungen entfernt. |
| Frontend: verpflichtendes i18n für jede Änderung, jede Oberfläche neu gestalten | Präzisiert: vorhandene Anforderungen/Designsysteme beachten; kein ungefragtes Framework oder Redesign. |
| Frontend: Browser-/Screenreader-Nachweise | Erhalten und genauer getrennt: Screenshot, Interaktionsprüfung, automatischer Scan und echter Screenreader sind unterschiedliche Evidenz. |

Neu: konkrete Props-/Null-Verträge, Browserverfahren mit vorhandenen Werkzeugen,
CI-Run-/Commit-Abgleich, Performance-Prioritäten und Request-/Tenant-Grenzen bei SSR.

## Die vier zusammengeführten Prozess-Skills

| Früherer Skill | Fachlicher Inhalt und aktueller Ort | Bewusst ersetztes Verhalten |
| --- | --- | --- |
| orient | Aufgabenrouting in WORKFLOW/README; Codeerkundung, Projektregeln und Cross-Artifact-Analyse in workflow + project-context | Kein vorgeschalteter Pflichtaufruf für jede Aufgabe; keine zusätzliche Constitution-Datei ohne Bedarf. |
| start | Vorhandenes Setup erkennen, angeforderte dauerhafte Regeln ergänzen, minimale Projektanlage in project-context; Installation in INSTALL | Kein Boot, Reload-Marker oder wiederholtes Nachfragen nach bereits bekannten Präferenzen. |
| verify | Nachweise pro Aussageart, Regression, Abschlussbericht und autorisiertes Branch-Finishing im Workflow; Review/Audit/Debug/Frontend verifizieren selbst | Keine obligatorische Menüabfrage, wenn die gewünschte Aktion schon feststeht. |
| help | Skill-Auswahl, Beispiele, Installation/Update/Migration in README, WORKFLOW und INSTALL | Hilfedokumentation muss nicht als eigener Coding-Skill geladen werden. |

Es bleiben vier Kern-Skills und zwei optionale Spezialisten. Weniger Skill-Namen
bedeutet hier nicht, dass die fachlichen Aufgaben ihrer Prozessbegleiter entfallen.
Die Aktivierungsbanner, universellen Reload-Behauptungen und redundanten Freigaben
werden bewusst nicht wieder eingeführt.

## Bewertung der Korrektur

Der [Community-Abgleich](research/community-synthesis-v3.1.md) nennt konkrete Quellen
und Anpassungen. [Verhaltensprüfungen](evaluation-v3.1.md) prüfen ausgewählte Aufgaben.
Wortzahlen sind Größenangaben, kein Nachweis von Vollständigkeit, Tokenersparnis
oder besserer Fehlererkennung. Die künstliche 800-Wörter-Grenze wurde entfernt.
