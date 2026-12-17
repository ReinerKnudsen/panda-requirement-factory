# Analystenstart über RE-Eingang

Bestätigtes Ziel vom 15. Dezember 2026: Ein menschlich gesetztes `RE-Eingang` startet die initiale Analystenarbeit automatisch. Weitere Phasenlabels pflegt der Analyst. Antworten auf Fragerunden bleiben gesammelt, bis der RE ausdrücklich die Fortsetzung beauftragt. Eine Umfangsbestätigung startet weiterhin keinen Requirements Designer.

Für Fachprojekte mit Linear statt GitLab gilt derselbe Ablauf; Abweichungen in Zugang, Ereignisquelle und Aufruf stehen in [linear-anbindung.md](linear-anbindung.md).

## Erste lokale Umsetzung

[factory_dispatch.py](scripts/factory_dispatch.py) fragt GitLab standardmäßig alle 30 Sekunden über ausgehendes HTTPS ab. Ein öffentlich erreichbarer Webhook ist nicht erforderlich. Der Dienst läuft nur bei geöffnetem Prozess auf einem verfügbaren Arbeitsplatz. Eine Systeminstallation mit automatischem Rechnerstart ist nicht enthalten.

Der Projektbot wird mit dem vorhandenen [Analystenhelfer](.agents/skills/use-analyst/scripts/analyst_gitlab.py) geprüft. Tokenwerte bleiben in der ignorierten lokalen `.env.analyst`; keine persönliche GitLab-Anmeldung als Ersatz. Die Git-Remote-Zuordnung muss zum freigegebenen HTTPS-Projekt passen. Git selbst nutzt den bereits zulässigen Repository-Zugang.

Liegt der bereits eingerichtete Botzugang in einem getrennten Checkout desselben Projekts, wird dieser über `--credential-root` angegeben. Beide Remote-Zuordnungen werden geprüft. Die Geheimnisdatei wird nicht in neue Worktrees kopiert. Journal und Schreibarbeit bleiben beim eigentlichen Fachprojekt; der Zugangscheckout wird nur für die bestehende Botanmeldung genutzt.

| Ereignis | Verhalten |
| --- | --- |
| Nach Aktivierung neu gesetztes `RE-Eingang`, nur diese RE-Phase | Einmaliger initialer Analystenstart für dieses Issue. |
| Bereits vor Aktivierung gesetztes Label | Kein nachträglicher Start. Für einen bisher unbearbeiteten Auftrag bewusst entfernen und neu setzen. |
| Bekannter offener Lauf desselben Issues | Kein zusätzlicher Start; die bestehende Session hat Vorrang. |
| Zwei RE-Phasenlabels zugleich | Kein geratener Übergang; Phasenlage in der zuständigen Session klären. |
| Antwort oder beliebiger Kommentar | Keine automatische Fortsetzung. |
| Vom Bot selbst gesetztes Eingangslabel | Kein Rückkopplungsstart. |
| Wiederholte Abfrage, Prozessneustart oder erneutes Label am schon gestarteten Issue | Kein zweiter automatischer Erstlauf. Weitere Arbeit ausdrücklich in der Projekt-Session beauftragen. |
| Startfehler oder ungeklärter Prozessabbruch | Im Laufjournal sichtbar; keine automatische Wiederholung. Vorbereitete Arbeit erhalten und in der Projekt-Session klären. |

Die Triggerprüfung nutzt die von GitLab gelieferten [Labelereignisse](https://docs.gitlab.com/api/resource_label_events/) mit Aktion, Verfasser und Zeitpunkt; ein `updated_at` allein ist kein neuer Auftrag. Die [Issues API](https://docs.gitlab.com/api/issues/) begrenzt die Auswahl auf offene Eingangs-Issues. Eine erneute Zustandsprüfung vor dem Prozessstart verringert Änderungen zwischen Erkennung und Ausführung; dies ist keine atomare GitLab-Sperre.

Bei der Prüfung vorhandener Aufträge werden die GitLab-Routen `/-/issues/<iid>` und `/-/work_items/<iid>` innerhalb desselben Projekts als dieselbe Issueidentität behandelt. Ein Wechsel der URL-Darstellung darf keinen zusätzlichen Analystenstart ermöglichen.

## Ausführung und Grenzen

Der Starter reserviert den Auftrag dauerhaft im gemeinsamen lokalen Git-Journal und erstellt einen eigenen `codex/re-feature-…`-Branch und Worktree vom frisch abgerufenen Main. Er startet einen neuen `codex exec --approve-for-me`-Prozess mit begrenztem Analystenauftrag und ohne Umgehung von Berechtigungsprüfungen. Die lokale Codex-Anmeldung und die erforderlichen Projektzugriffe müssen vorhanden sein. Er startet weder Junior noch Requirements Designer.

Der Analyst liest Issue und Projektgrundlagen selbst über den erlaubten Botzugang, setzt bei Beginn `RE-Analyse` und pflegt andere Labels nur entsprechend den bestehenden Regeln. Ein Label zur Umfangsbestätigung erfordert den belegten menschlichen Bestätigungsstand. Kein Elternprozess leitet diese fachlichen Übergänge allein aus einem Exitcode ab. Ein Modellaufruf verursacht die reguläre Nutzung des vorhandenen Codex-Zugangs.

Beim automatischen Start setzt der Starter RE-Analyse über den aktuellen Bothelfer bereits nach erfolgreicher Prozesserzeugung und vor Übergabe des Analyseprompts. Scheitert der versionsgeprüfte Labelwechsel, wird der noch nicht beauftragte Prozess beendet und der Startfehler sichtbar gehalten. Der Analyst erhält dieselbe Pflegevorgabe für manuelle Starts. Der Phasenkatalog umfasst zusätzlich RE-Design nach ausdrücklicher Requirements-Design-Übergabe und RE-QS beim Beginn der Integratorprüfung; diese Labels starten keine zusätzlichen Rollen automatisch. Ein Eingangslabel neben einer dieser Phasen ist kein gültiger neuer Analystenauftrag.

Ausführung und Rückfragen erscheinen in der bestehenden Übersicht. Bei einer ordnungsgemäß gemeldeten Rückfrage bleibt der Lauf auch nach Ende des CLI-Prozesses als wartend erhalten. Der Starter schreibt weder Main noch bestehende Issue-Beschreibungen selbst um. Erhaltene Arbeit, Prozessprotokolle und Reservierungen bleiben im Fachprojekt. Die Übersicht zeigt zusätzlich Aktivität oder veraltete Aktivmeldung des Dispatchers, sobald dessen Laufzeit ebenfalls aktualisiert ist.

**Je Projekt wird genau ein ausführender Arbeitsplatz vereinbart.** Eine lokale Prozesssperre schützt Worktrees derselben Git-Instanz; sie ist keine verteilte Sperre für verschiedene Rechner oder Klone. Bei der späteren Einrichtung weiterer RE-Arbeitsplätze den Dispatcher daher nicht überall automatisch starten. Es gibt vorerst einen seriell arbeitenden automatischen Analysten; parallele bereits beauftragte menschliche Sessions und Requirements Designer können unabhängig weiterarbeiten.

Die automatischen Starts sind eine zusätzliche Laufumgebung. Die kalte Junior-Prüfung bleibt davon vollständig getrennt. Bestehende Projektregeln, CI, Reviews und Git-Zuständigkeiten gelten auch für automatisch gestartete Analysten. Ein tatsächlicher Live-Durchlauf muss zusätzlich zu lokalen Tests geprüft werden; Mock-Prozesse belegen keine erfolgreiche Modellverarbeitung oder GitLab-Rückschreibung.

## Einrichtung durch die Projekt-Session

Die Session prüft Zugang, Projektzuordnung, gemeinsame Journalablage und lokale CLI. Sie stellt die geprüften Laufzeitdateien `factory_dispatch.py` und `factory_activity.py` sowie den benannten Bothelfer aus einem nachvollziehbaren Stand bereit. Produktwerte und Tokens gehören nicht in die Factory. Vor Aktivierung alte Eingangs-Issues sichtbar prüfen und nicht ungefragt starten.

Beispiel aus dem Methodencheckout, durch die Session mit den tatsächlichen Pfaden auszuführen:

```sh
python3 scripts/factory_dispatch.py --project-root /pfad/zum/fachprojekt --project-url https://gitlab.example.test/gruppe/projekt --analyst-helper /pfad/zum/analyst_gitlab.py init
python3 scripts/factory_dispatch.py --project-root /pfad/zum/fachprojekt --project-url https://gitlab.example.test/gruppe/projekt --analyst-helper /pfad/zum/analyst_gitlab.py scan
python3 scripts/factory_dispatch.py --project-root /pfad/zum/fachprojekt --project-url https://gitlab.example.test/gruppe/projekt --analyst-helper /pfad/zum/analyst_gitlab.py watch
```

`init` setzt den Anfangszeitpunkt einmalig und erhält ihn bei Wiederholung. `scan` zeigt Kandidaten, startet aber keinen Worker. `watch` ist der ausdrücklich aktivierte ausführende Dienst. Beenden mit Strg+C. Bei abgebrochenem Dienst bleiben Reservierungen bestehen, damit ein Neustart keinen möglicherweise schon begonnenen Auftrag erneut ausführt. Fehlgeschlagene oder unterbrochene Aufträge werden ausdrücklich gesichtet; keine Journaldatei zur schnellen Wiederholung löschen.

```mermaid
flowchart LR
  H["RE setzt neues RE-Eingang"] --> S["Lokaler Dienst: Ereignis, Zustand und Reservierung prüfen"]
  S --> W["Eigener Branch und Worktree; Analyst startet"]
  W --> Q["Fragen und Entwurf im Feature-Issue"]
  Q --> P["Wartet auf ausdrückliche Fortsetzung"]
  P --> R["RE beauftragt Projekt-Session"]
```

Visualisierungsprüfung: Der Ablauf trennt automatischen Erststart und menschlich kontrollierte weitere Fragerunden. Die Worker-Timeline zeigt die tatsächliche Ausführung zusätzlich.
