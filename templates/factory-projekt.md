# Factory-Anbindung dieses Fachprojekts

<!-- Im Fachprojekt als factory.md ablegen und Platzhalter ausfüllen.
Keine Geheimnisse oder Zugangstokens eintragen. Das ist der kleine lokale Einstieg,
nicht eine Kopie der Factory-Rollen. Bestehende führende Fundstellen verwenden. -->

## Arbeitsrahmen

| Angabe | Festlegung |
| --- | --- |
| Factory-Repository | <URL des Methodenrepositorys> |
| Verwendeter Factory-Commit | <vollständige Commit-ID; bei Änderung bewusst aktualisieren> |
| Lesbarer Factory-Checkout oder anderer geprüfter Lesezugang | <Ablage mit genau diesem Stand> |
| Requirement-Quelle | <Projekt-URL> |
| Zuständige REs / Kennungen in der Quelle | <Personen und @Kennungen> |
| Product Owner | <benannte Person und Kontakt> |
| Analysten-Session / technische Identität | <Session-Zuordnung und tatsächlicher GitLab-Verfasser> |
| Quellenanbindung | factory-source.json (Connector, URL, Name der Tokenvariable); Token lokal in .env.analyst; keine Geheimnisse in dieser Datei |
| Analystenaufruf | Skill use-analyst aus der lokalen Skillbereitstellung mit analyst_source.py; persönliche Anmeldungen bleiben getrennt |
| Aktueller Startmodus | Ausdrücklicher manueller Start; weitere Antworten nach beauftragter Wiederaufnahme |
| Gesamtschau | ein |
| UI-Design-Arbeitsverzeichnis | ui-design/ |

## Führende Fachgrundlagen

| Inhalt | Führende Fundstelle und Stand |
| --- | --- |
| Featureentwürfe und Dialog | Issues der Requirement-Quelle; Entwurf im markierten Abschnitt „RE-Entwurf (Factory)“ |
| Projektziel, Gesamtbild und Systemgrenze | <vorhandene Fundstelle oder offen> |
| Domänenmodell | <vorhandene Datei, z. B. domain-model.md, oder anzulegende Fundstelle> |
| Fachliches Objektmodell | <vorhandene Datei, z. B. object-model.md, oder anzulegende Fundstelle> |
| Questions und Annahmen | <vorhandenes Register oder festgelegte führende Abschnitte; IDs vor Vergabe prüfen> |
| Entscheidungen und Quellen | <vorhandene Verzeichnisse beziehungsweise Index oder offen> |

Vorhandene produktfachliche Festlegungen behalten ihre führende Fundstelle, bis ihre Übernahme ausdrücklich geklärt ist. Fehlende Modelle dürfen als lückenhafte Gerüste beginnen; fehlendes Gesamtbild wird nicht durch Detailfragen übersprungen.

## Beauftragter Arbeitsumfang

Der Analyst entwickelt mit den REs zunächst den fachlichen Umfang genau eines benannten Feature-Issues. Er liest die relevanten zugänglichen Projektgrundlagen, verknüpft Aussagen, prüft Lücken und Widersprüche und bietet konkrete Alternativen auf der passenden Abstraktionsebene an. Er pflegt Beschreibung, beantwortete Fragen und die vereinbarte Gesamtschau. Annahmen erhalten die bestehenden beziehungsweise nächsten freien AN-IDs.

Der konkrete Startauftrag benennt Issue und erlaubte Änderungen. Er enthält keine pauschale Beauftragung für sämtliche Issues, Requirements Designer, Integrator, Junior, Implementierung oder Veröffentlichung. Laufende Änderungen an gemeinsamen Modellen werden im autorisierten Umfang koordiniert; Konflikte werden vor dem Überschreiben abgeglichen. Der spätere Requirements-Design-Start benötigt eine ausdrückliche RE-Beauftragung.

## Zugriff und Betrieb

Vor dem ersten Lauf sind für die tatsächlichen RE- und Analystenzugänge zu prüfen:

- Lesezugriff auf Factory-Version, Issue und benötigte Fachgrundlagen.
- Im beauftragten Umfang Schreibzugriff auf Issue-Beschreibung, Kommentare und gegebenenfalls Labels beziehungsweise Projektdateien.
- RE-interne Sichtbarkeit einschließlich geerbter Mitgliedschaften, Repository und Ergebnisablagen.
- Eindeutige Kennzeichnung von Assistentenbeiträgen und benutzter technischer Identität.
- Issue-Abonnement und eine erfolgreich zugestellte Benachrichtigung.

Ein Labelwechsel oder neuer Kommentar startet in diesem manuellen Modus keinen Worker. Die Session muss zum Lesen und Bearbeiten neuer Antworten ausdrücklich wiederaufgenommen werden. Ein kontinuierlicher Empfang wird nicht unterstellt.

## Getrennte Entwurfsaufträge

Die bisherige Rolle Designer heißt Requirements Designer: Sie beschreibt PBIs und AK. Der UI-Designer entwickelt ein zusammenhängendes Bedienkonzept und erhält einen eigenen ausdrücklichen Auftrag je Konzept und referenzierbarem Stand. Keine Beauftragung aus Vorlagen, Labels, Konzeptzustimmung oder dem Auftrag der anderen Rolle ableiten. Vorlagen liest er selbst aus dem genannten UI-Arbeitsverzeichnis; Originale und vorhandene Projektkonventionen erhalten. Ergebnisse getrennt pro Konzept führen. PBI-/AK-Unklarheiten gehen an den Requirements Designer, fachliche Entscheidungen an Analyst/RE; der Integrator prüft Konzept, Anforderungen und UI zusammen. Einzelheiten aus `ui-designer.md` der gebundenen Factory-Version lesen. Keine automatische Produktimplementierung oder Workerstarts. Der Analyst kann parallel weitere Konzepte klären.
