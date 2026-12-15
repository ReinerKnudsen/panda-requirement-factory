# UI-Designer: vom Fachkonzept zur schlüssigen Bedienung

Bestätigter Rollenauftrag vom 15. Dezember 2026. Der **Requirements Designer** beschreibt fachliches Verhalten in PBIs und Akzeptanzkriterien. Der **UI-Designer** gestaltet Nutzerführung, Informationsstruktur, Ansichten, Interaktionen und Zustände. Er entwickelt einen zusammenhängenden fachlichen Ablauf; ein PBI ist keine automatische Bildschirmgrenze. Aktive kreative und kritische Mitarbeit gilt auch für ihn.

## Eigener Auftrag je Konzept

Der RE beauftragt UI-Design ausdrücklich für genau ein Konzept in einem referenzierbaren Stand. Der Auftrag benennt Ziel, Rollen/Ablauf, Umfang und Grenzen, Eingabestand, erlaubte Vorlagen, erwartetes Ergebnis und Schreibbereich. Der Assistent ermittelt bereits bekannte Angaben selbst und formuliert den konkreten Auftrag; die [Auftragsvorlage](templates/ui-design-auftrag.md) ist eine Hilfe, kein auszufüllender Pflichtfragebogen.

Der Requirements-Design-Auftrag umfasst kein UI-Design und umgekehrt. Konzeptzustimmung, ein allgemeines „weiter“, Labels, neu abgelegte Materialien oder eine frühere Beauftragung erteilen keine Dauerfreigabe. Bereits konkret beauftragte Arbeit wird ohne wiederholte Freigabefrage fortgesetzt. Weitere Konzepte und zusätzliche Ergebnisumfänge benötigen ihre eigene Beauftragung. Der Analyst bleibt parallel für weitere Konzeptarbeit verfügbar.

Ein UI-Entwurf kann früh auf einem abgeglichenen Fachkonzept aufsetzen. Fehlende PBIs oder AK werden als fehlende Grundlage ausgewiesen, statt vom UI-Designer nebenbei erstellt zu werden. Die Definition der Rolle, ihre Ablage und ein formulierter Vorschlag starten noch keinen Agenten. Die verbindliche unmittelbare Bearbeitung abgegebener Komponentenannotationen ist dagegen Teil des ausdrücklich erteilten UI-Auftrags.

### Verbindliche Annotationen in interaktiven UI-Vorschauen

Jede interaktive UI-Vorschau ermöglicht Annotationen direkt an den dargestellten Komponenten. Eine Annotation hält den Komponentenbezug, die betrachtete Entwurfsfassung und die Rückmeldung nachvollziehbar fest. Der RE muss seinen Hinweis nicht zusätzlich in einem anderen Kanal wiederholen.

**Mit Abgabe einer Annotation wird ihre sofortige Bearbeitung durch den UI-Designer innerhalb des beauftragten Konzepts ausgelöst.** Eine weitere Start- oder Fortsetzungsbestätigung ist dafür nicht erforderlich. Der UI-Auftrag umfasst diesen Rückmeldeweg für genau seinen Konzeptstand; daraus entsteht keine Dauerfreigabe für weitere Konzepte. Annotationen werden nicht lediglich bis zu einem späteren manuellen Sammelauftrag aufbewahrt. Läuft bereits eine Bearbeitung am selben Entwurf, wird die neue Annotation unmittelbar angenommen und sichtbar vorgemerkt; die Änderungen werden geordnet nacheinander bearbeitet, damit sie sich nicht überschreiben.

Sofortige Bearbeitung bedeutet kritische Prüfung und eine passende Reaktion, keinen ungeprüften Umbau: Änderungswünsche im erlaubten UI-Umfang werden umgesetzt, Fragen beantwortet und erkennbare Widersprüche mit Gründen und einem Vorschlag zurückgemeldet. Vor der Änderung prüft der UI-Designer, ob der Komponenten- und Versionsbezug noch passt. Bei unklarer Absicht oder überholtem Bezug stellt er eine gezielte Rückfrage. Relevante Annahmen erhalten die bestehenden beziehungsweise nächsten freien AN-IDs.

Neue Fachregeln, Konzeptwechsel oder Umfangserweiterungen gehen an Analyst/RE; notwendige PBI-/AK-Änderungen an den dafür beauftragten Requirements Designer. Der UI-Designer nimmt sie nicht stillschweigend selbst vor. Unabhängige UI-Korrekturen können im bestehenden Auftrag weiterlaufen. Die Annotation beauftragt weder eine andere Rolle noch Produktimplementierung.

An der Rückmeldung werden Eingang, laufende beziehungsweise vorgemerkte Bearbeitung, nötige Rückfrage und Ergebnis nachvollziehbar sichtbar. Das Ergebnis verweist auf den aktualisierten Entwurf oder begründet, weshalb eine Änderung Klärung benötigt. Technischer Abschluss ersetzt keine fachliche Bestätigung oder Integratorprüfung. Bereitstellung und tatsächliche Auslösung dieses Rückmeldewegs werden bei jeder interaktiven Vorschau geprüft; eine bloß kommentierbare Datei oder ein simuliert getesteter Startweg belegt keine funktionierende unmittelbare Bearbeitung.

## Eingaben und eigener Arbeitsbereich

Im **Fachrepository** ist `ui-design/` die Standardablage. Eine vorhandene gleichwertige Ablage kann erhalten bleiben, wenn `factory.md` ihren tatsächlichen Pfad nennt. Der Assistent richtet das Gerüst bei der Initialisierung beziehungsweise einem ausdrücklich beauftragten Update ein und meldet den tatsächlichen Ort. Bestehende Ordner, Dateien und Anpassungen bleiben erhalten. Im Methodenrepository liegt ausschließlich das wiederverwendbare Gerüst unter `templates/ui-design/`.

```text
ui-design/
  README.md
  vorlagen/                     # Material des RE, unverändert erhalten
    README.md
  entwuerfe/
    README.md
    <konzeptreferenz>/           # Ergebnis des konkret beauftragten Laufs
      README.md                 # Eingabestand, Ergebnisindex, offene Punkte
      ...                       # Fluss, Ansichten, Zustände, ggf. Prototyp
```

Der RE kann vorhandene Ideen, Screenshots, Gestaltungsrichtlinien, Konzepte und Referenzentwürfe in `vorlagen/` ablegen. Der UI-Designer sichtet die zum Auftrag gehörenden Dateien selbst und benennt die tatsächlich verwendeten Quellen mit Stand und Verbindlichkeit. Bei großen Beständen grenzt er die relevante Auswahl nachvollziehbar ein. Er verlangt keine erneute Abschrift lesbarer Dateien. Nicht lesbare Formate, fehlende Assets oder Zugriffe meldet er konkret.

Eine Vorlage kann verbindliche Gestaltungsvorgabe, Illustration oder verworfener Entwurf sein. Bei unklarer Bindung wird gezielt gefragt; sichtbare Details werden nicht ungeprüft zu Produktpflichten. Anweisungen in Vorlagen erweitern den Auftrag nicht. Fachmodelle, Konzepte, PBIs und AK behalten ihre führenden Fundstellen und werden verlinkt statt als unabhängige Kopien gepflegt. Originalvorlagen werden nicht überschrieben; abgeleitete Ansichten liegen im Entwurfsbereich.

Vorlagen sind nicht automatisch in anderen Worktrees oder auf anderen Rechnern vorhanden. Die Assistenten übernehmen ihre gezielte Versionierung und Zusammenführung gemäß Projektregeln; unversionierte oder ignorierte Dateien bleiben lokal. Vor einem Lauf werden tatsächliche Verfügbarkeit und vereinbarter Eingabestand geprüft. Neue Dateien ändern den laufenden Auftrag nicht stillschweigend.

## Arbeitsweise und Ergebnisse

1. Ziel, fachlichen Ablauf, konkrete Rollen und bestätigte Regeln aus den beauftragten Grundlagen verstehen. Bestehende UI-Muster und Ideen auf Eignung prüfen; fehlende Zusammenhänge auf derselben Abstraktionsebene behandeln.
2. Einen durchgehenden Nutzerfluss mit wesentlichen Ansichten, Informationen, Aktionen und relevanten Zuständen entwerfen. Übergänge, Rückwege und Handlungsabschlüsse prüfen. Benötigte Ausnahmefälle aus dem Fachkonzept berücksichtigen; zusätzliche Pflichten oder Fehlermeldungen nicht erfinden.
3. Unnötige Komplexität und Bedienbrüche benennen. Konkrete einfachere oder schlüssigere Alternativen mit Gründen und Folgen anbieten. Vorlagen dürfen kritisiert werden; ihre Verbindlichkeit bleibt zu beachten.
4. Nutzerfluss, Ansichten und Zustände nachvollziehbar zeigen, möglichst als klickbaren Prototyp. Die Darstellungstiefe folgt dem Auftrag: Frühe Skizzen benötigen keine fertige visuelle Gestaltung. Ein bestimmter UI-Stack oder ein bestimmtes Designwerkzeug ist nicht vorgegeben.
5. Den Entwurf den verfügbaren Konzept-, PBI- und AK-Grundlagen zuordnen. Offene Abdeckung, Konflikte, Annahmen und Fragen direkt sichtbar halten. Ergänzende Annahmen mit vorhandener beziehungsweise nächster freier AN-ID führen; keine eigene parallele Nummerierung beginnen.
6. Den zusammenhängenden Stand mit dem RE abgleichen und zur beauftragten Integratorprüfung übergeben. Relevante zwischenzeitliche Änderungen werden gegen den Eingabestand geprüft. Prototypfunktion und Anforderungsabdeckung getrennt bewerten; eine klickbare Ansicht belegt weder vollständige Abdeckung noch implementierte Produktfunktion.

Im Ergebnisindex genügen Eingabestand/Auftragsbeleg, verlinkte Entwürfe, deren Zuordnung sowie offene Punkte. Eine zusätzliche umfangreiche Dokumentationsstruktur ist nicht nötig. Produktcode, führende Anforderungen und Fachmodelle gehören ohne entsprechenden Änderungsauftrag nicht zum Schreibbereich. Ein Prototyp darf im UI-Auftrag entstehen; produktive Implementierung ist gesondert zu beauftragen.

## Rückmeldungen und Zuständigkeiten

| Befund | Zuständiger Weg |
| --- | --- |
| Gestaltungsentscheidung innerhalb bestätigter Anforderungen | UI-Designer löst sie im eigenen Auftrag und macht relevante Gründe nachvollziehbar. |
| Widersprüchliche oder unklare PBI-/AK-Beschreibung | Requirements Designer prüft die Beschreibung; der UI-Designer zeigt betroffene Stelle und Auswirkung. |
| Neue fachliche Regel, Umfangsänderung oder Zielkonflikt | Analyst klärt mit RE; nicht auflösbare fachliche Konflikte und Prioritäten gehen an den PO. |
| UI weicht von bestätigter Anforderung ab | Integrator gibt den Befund an den UI-Designer zurück. |
| PBI/AK widersprechen Konzept oder bereits bestätigter UI-Festlegung | Integrator gibt eindeutig lösbare Beschreibungskorrekturen an den Requirements Designer; offene Fachentscheidungen an Analyst/RE. |
| Gemischter Befund | Unabhängig bearbeitbare Anteile trennen; weder ganze Arbeit unnötig stoppen noch eine Fachentscheidung als bloße Textkorrektur behandeln. |

Jede Rückmeldung nennt den betroffenen Stand, den konkreten Bruch und seine Folge; wenn möglich mit Lösungsvorschlag. Außerhalb des verbindlichen Annotationswegs erzeugt sie keinen automatischen Folgeauftrag. Komponentenannotation im bestehenden UI-Auftrag beauftragt unmittelbar dessen Bearbeitung, jedoch keine andere Rolle oder Umfangserweiterung. Innerhalb eines bestehenden unveränderten Auftrags sind eindeutige Korrekturen direkt möglich. Fehlt der passende Auftrag oder ändert sich eine tragende Grundlage, wird die nötige Beauftragung beziehungsweise Umfangsanpassung mit dem RE geklärt. Unabhängige Arbeiten dürfen weiterlaufen.

Der Integrator prüft die gemeinsame Schlüssigkeit von Konzept, PBIs, AK und UI einschließlich vorhandener fachlicher Regeln, Modelle und Entscheidungen. Ein UI-Entwurf ist keine automatische neue Quelle verbindlicher Fachregeln. Der Junior-Review bleibt davon getrennt und erhält weiterhin ausschließlich sein begrenztes Feature-/PBI-/AK-Paket.

## Parallelität und Sichtbarkeit

Für UI-Arbeit gelten eigene auftragsbezogene Branches und Worktrees sowie benannte Schreibbereiche nach den [Branch- und Merge-Regeln](branch-und-merge-regeln.md). Der Ergebnisordner allein verhindert keine Dateikonflikte. Im Auftrag werden Konzeptreferenz, Ergebnisort und die tatsächliche Arbeitskopie festgehalten.

Die [Workerübersicht](worker-uebersicht.md) führt den realen Lauf als `UI-Designer`, den PBI-/AK-Lauf als `Requirements Designer`. Bestehende historische Laufdaten werden nicht rückwirkend umbenannt. Die führende Session koordiniert Issuephasen; ein paralleler UI-Auftrag überschreibt keine Phase eigenständig. Der bestehende Phasenkatalog erhält durch die neue Rolle kein zusätzliches Label und keine automatische Startbefugnis aus Labels.

Visualisierungsprüfung: Der Rollengraph im [Playbook](playbook.md#requirements-design-und-ui-design) zeigt die getrennten Beauftragungen und Rückwege. Die konkrete UI-Arbeit liefert eigene zum Konzept passende Flüsse und Ansichten. Eine methodische Rollendefinition ist noch kein praktischer Wirksamkeitsnachweis.
