# Bewertung der Trennung von Fachverhalten und Architektur

## Methodischer Bezug und Status

Methodische Erkenntnis aus der Erprobung, Referenz FB-005: Fachliches Verhalten von technischen Entscheidungsfragen trennen.

Hier stehen ausschließlich verallgemeinerbare Bewertung und Vorgehenshinweise. Produktbefunde und ihr Fortschritt werden im Produktarbeitsbereich geführt. Die vorgeschlagenen Präzisierungen sind keine zusätzlich bestätigten Playbook-Regeln; siehe [Rückkopplung](README.md).

## Methodische Bewertung

Die vorhandene Regel, fachliches Verhalten vor technischen Lösungsvorschlägen zu beschreiben, braucht eine klare Fragezuordnung. Eine Frage kann fachliche Bedeutung und möglichen technischen Mechanismus vermischen. Ihre Anteile werden getrennt, ohne ein genanntes Lösungsbeispiel zur Vorgabe zu erklären.

Diese Einordnung gilt für die konkrete Frage und Antwort. Fragen zu Rollen und Berechtigungen sind nicht grundsätzlich Architekturfragen: Wer auf welche Ergebnisse unter welchen Bedingungen zugreifen darf, gehört zum beobachtbaren fachlichen Verhalten. Wie die bestätigte Regel technisch abgebildet und durchgesetzt wird, kann anschließend getrennt bearbeitet werden.

## Vorgeschlagene Prüfung vor einer Klärungsfrage

- Ändern mögliche Antworten, wer welches fachliche Ergebnis unter welchen Bedingungen erhält oder welche Prüfung als bestanden gilt? Dann ist fachliches Verhalten betroffen.
- Bleibt das vereinbarte Verhalten gleich und ändern sich seine technische Abbildung oder Durchsetzung? Dann ist eine technische beziehungsweise architektonische Frage zu behandeln.
- Sind beide Ebenen betroffen? Dann die Frage aufteilen und die wechselseitigen Auswirkungen sichtbar halten. Technische Einschränkungen können eine erneute fachliche Entscheidung erfordern.
- Ist ein genanntes Beispiel verbindliche Vorgabe, Verhaltensillustration oder zu prüfender Lösungshinweis? Seine Funktion aus dem Kontext und gegebenenfalls durch gezielte Klärung bestimmen.

Die Einordnung richtet sich nach der Auswirkung der Antwort. Das bloße Vorkommen von Wörtern wie Rolle, Zuordnung oder URL legt sie nicht fest. Schon bestätigte Vorgaben werden dabei nicht erneut pauschal zur Entscheidung gestellt.

## Technisch geprägte Begriffe auf fachliche Bedeutung prüfen

Ein Typname oder technischer Ausdruck in einer Quelle belegt zunächst deren Wortlaut. Er bestätigt für sich weder einen fachlich notwendigen Wertebereich noch eine vorgeschriebene Realisierung. Vor einer Detailfrage ist zu prüfen: Welche Eigenschaft verändert fachlich zulässige Eingaben, beobachtbare Ergebnisse oder die Abnahme? Ist die bezeichnete Eigenschaft überhaupt als Anforderung gemeint?

Bestätigte fachliche Grenzen bleiben Anforderungen, auch wenn sie technisch formuliert wurden. Ergibt die Klärung dagegen, dass eine vermutete Einschränkung keine fachliche Bedeutung hat, wird sie aus den abgeleiteten Vorgaben entfernt. Daraus entsteht nicht automatisch eine offene Architekturentscheidung: Eine technische Wahl braucht nur dann eine eigene Klärung oder einen ADR, wenn sie im jeweiligen Auftrag tatsächlich entscheidungsrelevant ist.

## Auswirkungen einer Korrektur bis zu den Ableitungen prüfen

Nach einer fachlichen Korrektur werden die betroffenen Modelle, Regeln, Szenarien, PBIs, Akzeptanzkriterien, Testfallentwürfe und Abdeckungszuordnungen auf überholte Ableitungen geprüft. Zu jedem betroffenen Element ist zu klären, ob es weiter gilt, angepasst oder zurückgenommen werden muss. Die ursprüngliche Quelle bleibt als Herkunft erhalten; ihre korrigierte Bedeutung und der dafür maßgebliche Beleg werden nachvollziehbar zugeordnet.

Eine gestrichene Einschränkung darf nicht über ein Kriterium oder einen Testfallentwurf weiter als Restanforderung wirken. Eine vorhandene Abdeckungszuordnung wird gegen die korrigierte Aussage geprüft; ihre bloße Existenz belegt keine weiterhin passende Abdeckung. Bereits vorliegende Reviewbewertungen sind dort erneut zu prüfen, wo ihre Grundlage betroffen ist. Das ist keine pauschale Wiedereröffnung aller Fragen oder PBIs.

Diese beiden Prüfschritte konkretisieren die bestehenden Vorgaben zu Evidenztrennung, fachlichen Kriterien und konsistenter Fortschreibung. Sie sind als Vorgehenshinweise zur Erprobung vorgeschlagen, keine neu bestätigten Pflichtfelder oder zusätzlichen Freigabestufen.

## Questions und ADRs verbinden

Eine fachliche Question kann eingearbeitet und geschlossen werden, während eine daraus abgeleitete Architekturentscheidung offen bleibt. Die bestätigten Regeln werden am Fachmodell gepflegt und im vorgeschlagenen ADR referenziert. Die fachliche Question verweist auf den ADR, soweit er den technischen Rest enthält. Das verhindert, dass die geschlossene Fachfrage als bereits entschiedene Architektur missverstanden wird.

Ein offener ADR darf zunächst die Entscheidungsfrage, fachlichen Bedingungen, betroffenen Objekte und bekannten Auswirkungen enthalten. Alternativen und Entscheidung bleiben als offen erkennbar, bis die Architekturarbeit sie tatsächlich untersucht. Die Vollständigkeit einer Vorlage begründet keine erfundenen Lösungsvorgaben.

## Weiterarbeit und Definition of Ready

Für die fachliche Weiterarbeit ist entscheidend, ob die Architekturantwort schon benötigt wird. Unabhängige Fachklärung kann bei einer noch offenen technischen Entscheidung weitergehen. Das sagt noch nicht, dass ein betroffenes PBI bereits umsetzungsreif oder startbar ist.

Vor der Übergabe wird die konkrete Blockierungswirkung geprüft: Verändert die offene Entscheidung PBI-Zuschnitt, Abnahmekriterien, Schnittstellen, erforderliche Vorleistungen oder wesentliche Vorgaben an die Implementierung? Müsste die Implementierung eine wesentliche, nicht delegierte Architekturentscheidung treffen, bleibt der betroffene Auftrag blockiert. Zulässige Implementierungsentscheidungen innerhalb bestätigter Grenzen bleiben Teil des Implementierungsauftrags.

Die Playbook-Formulierung „Relevante ADRs sind entschieden“ sollte dafür bei einer späteren Einarbeitung konkretisiert werden. Als Arbeitsvorschlag:

> Architekturentscheidungen, die für Zuschnitt, Abnahme oder wesentliche, nicht delegierte Implementierungsvorgaben des PBI erforderlich sind, sind getroffen. Andere offene ADRs sind mit Bezug, Auswirkung und Entscheidungszuständigkeit sichtbar. Ihre Blockierungswirkung wird für das konkrete PBI und den aktuellen Arbeitsschritt bewertet.

So blockiert ein offener ADR nicht pauschal die Fachklärung; er gilt auch nicht pauschal als unproblematisch für die Implementierung. Die bestehende Unterscheidung zwischen umsetzungsreif und startbar bleibt erhalten.

## Vorgehenshinweis für die Erprobung

Fachliches Verhalten von technischen Entscheidungsfragen trennen. Prüfe bei technisch geprägten Begriffen zunächst die fachlich benötigte Eigenschaft und bei Korrekturen auch deren bereits entstandene Ableitungen. Nutze die beschriebenen Prüfungen im jeweils relevanten Klärungsschritt. Melde zurück, ob sie eine bestehende Regel verständlicher anwendbar machen, eine echte Methodenlücke schließen oder unnötigen Aufwand erzeugen. Berichte den angewandten Methodenstand und die methodische Wirkung; Produktantworten und Produktfortschritt bleiben im Produktarbeitsbereich.
