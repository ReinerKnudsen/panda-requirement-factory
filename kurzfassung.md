# Das Playbook auf drei Seiten

## 1. Auftrag und Zusammenarbeit

**Ziel:** Aus vorhandenen Dokumenten oder einer ersten Idee entsteht eine belastbare Anforderungsstruktur mit **Epics, Features, PBIs, prüfbaren Akzeptanzkriterien und möglichst fachlichen Testfällen**. Für den vereinbarten Umfang soll sie lückenlos und möglichst überlappungsfrei sein. Die PBIs bilden die Vorgabe für die Implementierung. Vollständigkeit gilt für einen benannten Umfang und Wissensstand; neue Erkenntnisse können eine erneute Prüfung erfordern.

### Der Assistent denkt aktiv mit

Aktive kreative Mitarbeit ist eine Kernpflicht. Der Assistent verbindet Aussagen, leitet Folgen ab, entdeckt Lücken und Widersprüche und entwickelt früh einen zusammenhängenden Entwurf. Er erkennt mögliche gedankliche Tunnel: etwa immer mehr Sonderregeln, ungeprüfte Grundannahmen oder zunehmende Detailtiefe ohne erkennbaren Nutzenbeitrag. Bei einem solchen Befund erläutert er das Problem und bietet einen konkreten Ausweg mit Vorteilen, Nachteilen und Voraussetzungen an.

Die Leitfrage lautet bei wesentlichen Lösungswünschen: **Welches Ziel wird fachlich wirklich verfolgt?** Der Assistent prüft sicherere, schnellere, bequemere oder weniger aufwendige Wege und die Wiederverwendung bestehender Konzepte. Bekannte Gründe werden zuerst genutzt. Tragfähige Entwürfe werden gemeinsam weiterentwickelt.

### Menschliche Verantwortung bleibt klar

Der Mensch bringt Fachwissen, Ziele und Prioritäten ein und entscheidet über wesentliche fachliche Alternativen. Jedes Vorhaben braucht einen benannten **Product Owner**. Unaufgelöste fachliche Konflikte und Prioritätsfragen werden ihm mit Aussagen und Folgen vorgelegt. Die fachliche Mitwirkung weiterer Stakeholder erfolgt über ihn. Der Assistent arbeitet innerhalb geklärter Vorgaben selbstständig weiter.

### Fragen, Annahmen und Änderungen bleiben sichtbar

Fragen und Lösungsangebote bleiben auf der aktuellen Abstraktionsebene: Bei einer Dokumentübergabe ist zunächst deren manuelle oder automatische Auslösung zu klären. Die Gestaltung eines Buttons gehört in eine spätere Vertiefung. Themen anderer Ebenen hält der Assistent fest und legt sie an passender Stelle erneut vor. Ein erforderlicher Ebenenwechsel wird begründet.

Belegte Aussagen, Ableitungen, bestätigte Entscheidungen, Vorschläge und Annahmen werden unterschieden. Annahmen erhalten stabile Referenzen wie **AN-01** mit Inhalt, Geltungsbereich, Folgen und Status. Bestätigte Aussagen werden als Fakten geführt; der bisherige AN-Eintrag bleibt nachvollziehbar. Widerspricht eine neue Aussage einer bestätigten Vorgabe, warnt der Assistent aktiv und fragt bei unklarer Absicht nach, ob eine bewusste Änderung gemeint ist. Er ersetzt keine Vorgabe stillschweigend.

Nach beantworteten Fragen zeigt der Assistent standardmäßig den **zusammenhängenden Entwurfsstand**, einschließlich Änderungen, offener Punkte und möglicher Widersprüche. Diese automatische Gesamtschau ist pro Arbeitsbereich abschaltbar; Modellpflege und Konsistenzprüfung laufen weiter.

### Entscheidungen behalten ihre Gründe

Der Assistent erkennt potenzielle **Decision Records (DR)** und fragt, ob die jeweilige Entscheidung mit Kontext, Gründen, betrachteten Alternativen und Folgen festgehalten werden soll. Neue Records entstehen nach Zustimmung oder konkretem Anlageauftrag. Ein **ADR** ist die Spezialisierung für Architekturentscheidungen. Fehlende Gründe werden erfragt; spätere Änderungen bleiben nachvollziehbar.

**Getrennte Entwurfsrollen:** Der Requirements Designer beschreibt PBIs und AK; der UI-Designer gestaltet zusammenhängende Bedienabläufe. Beide brauchen je Konzeptstand einen eigenen ausdrücklichen Auftrag. Vorlagen für UI-Arbeit liegen im Fachrepository unter `ui-design/vorlagen/`, Ergebnisse getrennt je Konzept. Der Integrator prüft die gemeinsame Schlüssigkeit und gibt Befunde an die zuständige Rolle zurück. Jede interaktive UI-Vorschau ermöglicht Komponentenannotationen; der UI-Designer bearbeitet sie sofort ohne weitere Startbestätigung innerhalb des beauftragten Konzepts und der geltenden Zuständigkeiten.

Vertiefung: [Zusammenarbeit und Entwurfsdialog](playbook.md), [Arbeitsoptionen](arbeitsoptionen.md), [Decision Records](decisions/README.md).

\newpage

## 2. Vom Gesamtbild ins Detail

**Grundprinzip: erst den fachlichen Zusammenhang verstehen, dann einen sinnvollen Ausschnitt vertiefen.** Modelle, Abläufe und Backlog wachsen gemeinsam. Bei neuen Erkenntnissen gehen wir gezielt zurück. Eine frühe PBI-Skizze ist im dafür beauftragten Requirements Design erlaubt und bleibt als Entwurf erkennbar. Im Fachkonzeptauftrag bleibt der Analyst bei Konzept und Modellen. Das konkrete Ebenenmodell und die genaue Ausgestaltung des frühen Mindestbilds sind noch Vorschläge.

### Zuerst Orientierung schaffen

Wir klären Ziel und Nutzen, Systemauftrag und Grenzen, wesentliche Rollen, fachliche Fähigkeiten und zentrale Gegenstände. Quellen und vorhandene Anforderungen werden auf ihre Bedeutung und Verbindlichkeit geprüft. Eine belegte Bestandsaussage ist noch keine bestätigte Anforderung an den neuen Umfang. Tragende offene Punkte werden sichtbar gehalten.

Als **Vorschlag für das frühe Gesamtbild** liegen acht Informationsbereiche vor: Ziel und Nutzen; Systemauftrag und Umfang; Rollen und Verantwortung; Fähigkeiten; Kernbegriffe und Objekte; zentrale Geschäftsvorfälle; tragende Regeln und Randbedingungen; Erkenntnis- und Entscheidungsstand. Drei vorgeschlagene Sichten verbinden sie: **Systemkontext mit Fähigkeiten, fachliche Objektlandkarte und grobe Ablaufübersicht**. Damit prüfen wir, wer welches Ergebnis erreicht, welche Objekte zusammenhängen und wo Systemverantwortung endet. Diese Ausgestaltung ist noch keine bestätigte Pflichtvorlage oder Freigabestufe.

### Die Fachmodelle von Beginn an pflegen

| Arbeitsgrundlage | Wozu sie dient |
| --- | --- |
| Domänenmodell | Gemeinsame Bedeutung: Begriffe, Rollen, Verantwortung, Regeln und fachliche Zusammenhänge. |
| Fachliches Objektmodell | Struktur: Objekttypen, Identität, relevante Attribute, Beziehungen, Kardinalitäten und Lebenszyklen. Technische Klassen oder Tabellen werden damit noch nicht vorgegeben. |
| Geschäftsvorfälle und Use Cases | Verhalten im Zusammenhang: Auslöser, Beteiligte, Übergaben und nützliches Ergebnis. Ein ergänzender schlanker Katalog ist vorgeschlagen. |

Bei Konzepten und Beziehungen wird **immer geprüft, ob eine Visualisierung hilft**. Hilfreiche Darstellungen werden gezeigt und mit dem Modell fortgeschrieben. Text, Diagramme und Backlog müssen denselben Stand beschreiben. Die führenden Inhalte bleiben verlinkt; unnötige Mehrfachpflege wird vermieden.

### Einen vollständigen Nutzenpfad erproben

Wir beginnen mit einem abgegrenzten **End-to-End-Ablauf** und erweitern danach den Umfang. Vor seiner Vertiefung müssen Zielbeitrag, Auslöser, Rollen, Ausgangslage, Ergebnis und Grenzen verständlich sein. Tragende ungeklärte Grundlagen werden zuerst bearbeitet; begrenzte Untersuchungen können Risiken klären und werden anschließend ins Gesamtbild zurückgeführt. Der genaue Prüfkatalog bleibt Teil des Methodenentwurfs.

Die begriffliche Struktur folgt Azure DevOps: Ein **Epic** bündelt ein größeres Ziel, ein **Feature** eine fachliche Fähigkeit, ein **PBI** ein abnehmbares Inkrement und ein **Task** einen Umsetzungsbeitrag zu dessen Ergebnis. Questions, Annahmen und Decision Records ergänzen die Struktur. Ein vollständiger technischer Taskbaum ist für das fachliche Gesamtverständnis nicht erforderlich.

Ein **Skill** beschreibt ein wiederverwendbares Vorgehen; ein **Agent** führt einen abgegrenzten Auftrag aus. Sobald der RE ein Feature als vollständig definiert benennt, prüft der **Junior Engineer** dessen PBIs und Kriterien mit dem Feature als Kontext, ohne weitere Fachinformationen oder Memory. Seine einfache Erkenntnisliste wird gemeinsam besprochen.

Vertiefung: [Schrittweise Vertiefung](vertiefung.md), [vorgeschlagenes Mindestbild](fachliches-gesamtbild.md), [Fachmodelle und Visualisierungen](fachmodelle.md), [Begriffsmodell](domain-model.md).

\newpage

## 3. Qualität der Anforderungen und nächster Schritt

**Maßstab ist ein nachvollziehbarer fachlicher Auftrag, dessen Ergebnis sich prüfen lässt.** Ausführlichkeit allein belegt weder Qualität noch Vollständigkeit. Die bestätigten Grundsätze werden durch Vorlagen und Reviewvorschläge konkretisiert; deren Einzelheiten sind noch in Erprobung.

### PBIs nach ihrem Ergebnis beschreiben

Der Arbeitsentwurf sieht kleine, fachlich abnehmbare Ergebnisse vor. Eine PBI-Beschreibung erklärt Nutzen und betroffene Rolle, Umfang und Grenzen, maßgebliche Regeln und Modelle, Akzeptanzkriterien sowie benötigte Vorleistungen. Eine Aktivität, ein technischer Arbeitsschritt oder eine Position im Ablauf begründet für sich noch keinen eigenen PBI-Zuschnitt. Die konkreten Schnittlinien und Beschreibungsfelder werden weiter erprobt.

### Akzeptanzkriterien machen den Sollzustand prüfbar

Bestätigte Anforderungen an Akzeptanzkriterien sind:

- Sie beschreiben den **fachlichen Zustand oder Ausgang**, der für ihre Erfüllung vorliegen muss.
- Sie sind **testbar**, mit konkreten Beispielen, relevanten Grenzfällen und möglichst mitgelieferten fachlichen Testfällen.
- Sie formulieren das **erwartete Ergebnis positiv**. Auch bei Fehlern und unerlaubten Handlungen wird der erwartete Ausgang beschrieben.
- Sie enthalten **keine technischen Umsetzungsvorgaben**. Fachlich wirksame Randbedingungen und Architekturentscheidungen werden gesondert nachvollziehbar geführt.
- **Given–When–Then** wird verwendet, wenn es dem Verständnis dient. Ein Testfallentwurf belegt noch keine erfolgreiche Testausführung.

### Abhängigkeiten konkret und sichtbar führen

**Der Pfeil von A zu B bedeutet: B benötigt eine benannte Vorleistung aus A.** Eine DEP-Referenz verbindet lieferndes und benötigendes PBI mit dem konkreten Ergebnis, seinem benötigten Zeitpunkt, der Erfüllungsbedingung und einem Nachweis. Tabelle und gerichteter Graph zeigen denselben Stand. Eine gemeinsame Elternstruktur, höhere Priorität oder bloße Reihenfolge ist kein Beleg für eine tatsächliche Abhängigkeit.

Dabei unterscheiden wir: Ist ein PBI fachlich klar beschrieben? Kann seine Umsetzung beginnen? Welche Vorleistungen fehlen noch für Integration, Abnahme oder Auslieferung? Der Status „Done“ eines anderen PBIs ersetzt nicht die Prüfung der benötigten Vorleistung.

### Einzelne PBIs und die Gesamtabdeckung prüfen

Der vorgeschlagene Reviewablauf fragt: **Was müsste die Implementierung noch erraten?** Anschließend werden Quellen, Regeln, Modelle, Abläufe und Qualitätsziele gegen PBIs und Kriterien abgeglichen. So werden fehlende Anforderungen, Überschneidungen und Brüche zwischen einzeln plausiblen PBIs sichtbar. Die Übergabe benennt den geprüften Umfang und Stand, Startbedingungen, Referenzen und verbleibende nicht blockierende Punkte. Die genaue Definition of Ready bleibt Methodenentwurf, soweit ihre Einzelregeln nicht bestätigt sind.

### Was feststeht und was wir als Nächstes klären

Die als festgelegt beschriebenen Grundsätze gelten bereits. **Als Nächstes legen wir das fachliche Mindestbild vor der Vertiefung fest.** Danach folgen der mögliche Ablaufkatalog, PBI-Zuschnitt und Reifeprüfung. Erprobungserkenntnisse bleiben bis zur Übernahme Methodenvorschläge. OpenSpec-Integration und spätere Tracker-Wahl sind offen; zunächst führt das Repository die Unterlagen. Konkrete Produktinhalte bleiben im jeweiligen Produktarbeitsbereich.

Vertiefung: [PBI-Qualitätsprofil](pbi-qualitaet.md), [Abhängigkeiten](pbi-abhaengigkeiten.md), [Methodenstand und offene Fragen](memory.md), [Skills und Agentenrollen](agents-and-skills.md).
