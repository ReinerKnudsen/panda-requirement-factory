# Reviewer-Eingaben, Werkzeugangebot und tatsächliche Zugriffe unterscheiden

## Methodischer Bezug und Status

Methodische Rückmeldung FB-017 vom 11. Dezember 2026. Hier werden ausschließlich verallgemeinerbare technische und methodische Beobachtungen beurteilt. Konkrete Produktbeschreibungen, Eingabesnapshots und Befunde bleiben beim Ursprung.

Einordnung: Die verbindliche Vorgabe verlangt einen Reviewer ohne Memory und ohne zusätzliche fachliche Informationen neben Feature, PBIs und Akzeptanzkriterien. Die technische Umsetzung soll diese Grenze unterstützen. Die folgende Differenzierung ist ein Anwendungshinweis; eine vollständig leere Werkzeugliste ist keine zusätzliche Nutzeranforderung.

## Beobachtung und Aussagegrenzen

Bei einer produktfreien Startprüfung der CLI-Version 0.175.0 wurden erste Modellanfragen lokal abgefangen und vor einer Inferenz abgebrochen. Trotz gesetzter Abschaltungen enthielten sie weiterhin Werkzeugdefinitionen und eine Berechtigungsanweisung mit Schreibrechten. Eine Memory-Zusammenfassung wurde in den geprüften Anfragen nicht festgestellt. Die Probe belegt weder einen fachlichen Review noch eine tatsächliche Dateiänderung oder Memory-Erzeugung.

Eine ausdrücklich gesetzte Abschaltung der Multi-Agent-Funktion entfernte die entsprechenden Werkzeuge aus der aufgezeichneten Anfrage. Die Sichtbarkeit weiterer Werkzeugnamen bestand fort. Eine anschließende produktfreie Probe erzeugte eine synthetische Executoranforderung, die ausschließlich konstanten Text ausgeben sollte. Der Router wies sie mit „code-mode host is disabled“ vor Ausführung zurück. Damit ist diese konkrete Executorsperre beobachtet; ein tatsächlicher fachlicher Review, eine leere Werkzeugliste oder ein OS-Schreibschutz sind damit nicht nachgewiesen. Die genaue Ursache abweichender Berechtigungsangaben ist weiterhin ungeklärt; ein allgemeiner Fehler aller Clients wird daraus nicht abgeleitet.

## Beobachtung aus dem anschließenden Textreview

Für die eigentliche Ausführung wurde ein neuer eigenständiger lokaler App-Server-Prozess mit einem neuen flüchtigen Thread ohne frühere Turns verwendet. Vor Übergabe wurden die wirksamen Memory- und Funktionsschalter sowie deaktivierte Connectoren geprüft. Der Lauf erhielt genau einen Review-Turn. Der tatsächlich an das Modell übergebene fachliche Text wurde bytegenau mit dem erlaubten Snapshot abgeglichen; im Anfangskontext wurden keine Memory-Zusammenfassung, zusätzlichen Produktinformationen oder Anweisungsdateien festgestellt.

Die Rohereignisse des beobachteten Laufs enthielten keine Werkzeugversuche, Berechtigungsanfragen oder Tool-Call-Items. Der Bericht wurde unverändert durch die beauftragende Session abgelegt, ohne fachliche Übernahme oder weitere Dialogrunde mit dem Reviewer. Der eigens gestartete Prozess wurde vollständig beendet. Produktinhalt und Bericht verbleiben ausschließlich beim Ursprung.

Diese Beobachtung bestätigt die Einhaltung des vorgesehenen Textreviews in diesem einzelnen Lauf. Sie bestätigt weder die fachliche Nützlichkeit seiner Befunde noch eine allgemeine Fehlerfreiheit des Verfahrens. Sichtbare Werkzeugnamen und widersprüchliche Berechtigungsmetadaten bleiben als technische Aussagegrenzen erhalten; ein OS-Isolations-, Host-Cache- oder Provider-Audit wurde nicht durchgeführt. Vorabprobe, eigentlicher Startweg und beobachteter Lauf dürfen nicht als ein und derselbe Nachweis zusammengezogen werden.

## Methodische Bewertung

Vier Aussagen brauchen jeweils eine eigene Grundlage:

| Aussage | Geeigneter Bezug |
| --- | --- |
| Welche fachlichen Informationen und Memories wurden eingeblendet? | Tatsächliche Eingabe des betreffenden Laufs, nicht nur dessen geplanter Auftrag. |
| Welche Werkzeuge werden angeboten? | Tatsächliche Werkzeugdefinitionen des Clients. |
| Welche Zugriffe wären ausführbar? | Wirksame Beschränkung beziehungsweise begrenzte unschädliche Verifikation; eine Beschriftung allein genügt nicht. |
| Was hat der Reviewer tatsächlich getan? | Beobachteter Lauf einschließlich etwaiger Werkzeugaufrufe und tatsächlicher Ausgabe. |

Konfigurationsabsicht ist kein Ausführungsnachweis. Umgekehrt beweist ein sichtbarer Werkzeugname für sich keine Ausführung, kein zusätzliches Produktwissen und kein angelegtes Memory. Anforderungen an das fachliche Review dürfen nicht durch unbegründet hinzugefügte technische Idealbedingungen ersetzt werden.

Für das [Junior-Reviewverfahren](../../junior-review.md) gilt: Fachlicher Input bleibt auf Feature, PBIs und AK begrenzt; Memory ist ausgeschlossen; der Reviewer führt keine Werkzeuge aus und legt keine Dateien an. Die beauftragende Session hält Beobachtungen und Grenzen ehrlich fest. Ohne entsprechende Grundlage wird keine vollständig werkzeuglose oder auf Betriebssystemebene schreibgeschützte Umgebung behauptet. Ein versuchter zusätzlicher Zugriff im eigentlichen Review verletzt den vereinbarten Textreview.

## Vorgehenshinweis für die Erprobung

Bei unerwartetem Verhalten zunächst den konkreten Unterschied zwischen gewünschter Konfiguration und Beobachtung benennen. Eine begrenzte Prüfung soll eine entscheidende offene Frage klären. Sie enthält kein Produktmaterial, verändert keine Produktdateien und dient nicht zum Umgehen von Sicherheitskontrollen. Bleibt die notwendige Abgrenzung ungeklärt, wird das Hindernis benannt. Neue Erkenntnisse werden in die technische Startanleitung zurückgeführt, ohne aus jedem Befund eine zusätzliche allgemeine Freigabestufe zu machen.

Visualisierungsprüfung: Die Tabelle trennt die vier verschiedenen Aussagen ausreichend; ein weiteres Diagramm bringt derzeit keinen zusätzlichen Zusammenhang zum Ausdruck.
