# Ergänzende Skills aus lokalen Installationen

Diese beiden Skills wurden in unserer Arbeit zusätzlich zu den im Repository definierten Skills verwendet. Hier liegen weitergebbare Kopien ihrer Anweisungen und der für den reMarkable-Skill benötigten Laufzeitdateien.

| Skill | Herkunft | Verwendung |
| --- | --- | --- |
| `pdf` | OpenAI Codex PDF Skill | PDF-Erstellung, Textextraktion und Sichtprüfung. Laufzeit-Abhängigkeiten werden je Rechner bereitgestellt. |
| `remarkable-sync` | lokale Codex-Installation des RE | Markdown-PDFs formatieren und über `rmapi` hochladen. `to-remarkable.sh` und `print.css` sind enthalten. Personengebundene Hinweise und Installationsorte wurden aus der Skillbeschreibung entfernt. |

## Bereitstellen

Codex erkennt projektbezogene Skills unter `.agents/skills/`. Die Inhalte aus `pdf/` beziehungsweise `remarkable-sync/` können dorthin kopiert werden. Wenn im Ziel bereits gleichnamige Skills liegen, zuerst vergleichen und nicht überschreiben.

Der PDF-Skill beschreibt Arbeitsabläufe, installiert aber keine Programme. Der reMarkable-Skill benötigt `marked`, einen Chromium-basierten Browser, `rmapi` und eine lokale reMarkable-Anmeldung. `rmapi`-Anmeldedaten gehören ausschließlich in den persönlichen lokalen Speicher und dürfen nie ins Repository kopiert werden. Uploads benötigen Netzwerkzugriff. Anmeldung und Einrichtung sind pro Rechner separat.

## Layout

Das für dieses Repository gespeicherte reMarkable-Layout ist in `exports/remarkable-layout.json` festgelegt. Diese Konfiguration wird vom lokalen Playbook-Renderer verwendet. Der allgemeine `remarkable-sync`-Skriptpfad formatiert Markdown nach seinem eigenen CSS; zum Erzeugen des Playbook-PDFs daher den Renderer im Repository verwenden und das fertige PDF direkt hochladen.

## Abgrenzung

Die übrigen lokalen Skills, die wir verwenden, sind bereits unter `.agents/skills/` im Repository abgelegt. `engineer-requirements` stammt aus einer persönlichen Installation und widerspricht Teilen unserer aktuellen Rollen-/Methodenregeln; OpenSpec ist eine optionale, noch nicht eingeführte Ergänzung. Beide werden hier nicht als aktuelle Arbeits-Skills weitergegeben. Wenn OpenSpec später beschlossen wird, nehmen wir die benötigten Skills gezielt und mit ihrer unterstützten Lizenz/Version auf.
