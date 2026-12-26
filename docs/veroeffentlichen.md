# Releases und Web-Flasher

## Einmalig

Der Web-Flasher läuft auf GitHub Pages, dafür muss das Repo öffentlich sein. Unter
Settings, Pages bei "Source" den Eintrag "GitHub Actions" wählen, am besten vor dem
ersten Release.

`main` schützen: Settings, Rules, Rulesets, "New ruleset", "Import a ruleset" und
[`.github/ruleset-main.json`](../.github/ruleset-main.json) auswählen. Danach geht jede
Änderung nur noch per Pull Request mit grüner CI, Force-Push und Löschen sind gesperrt.
Eine zweite Person muss nicht freigeben. Auch das braucht ein öffentliches Repo (oder
GitHub Pro).

## Neues Release

1. In `CHANGELOG.md` einen Abschnitt `## 1.1.0 – 2027-01-31` anlegen und mergen.
2. Auf GitHub ein Release mit dem Tag `v1.1.0` auf `main` veröffentlichen.
3. GitHub baut die Firmware (etwa 6 Minuten), hängt die Dateien an das Release und
   aktualisiert danach den [Web-Flasher](https://mikehr03.github.io/sensery/).

| Datei | Inhalt |
|---|---|
| `sensery-<version>.factory.bin` | Fertige Firmware aus `firmware/sensery.factory.yaml` |
| `sensery-esphome-<version>.zip` | Konfiguration für den ESPHome Builder |
| `sensery-enclosure-<version>.zip` | Druckdateien mit Anleitung und Lizenz |
| `SHA256SUMS` | Prüfsummen |

Bei jeder Änderung baut CI dieselben Dateien mit der Version 0.0.0. Schlägt nur der
Web-Flasher fehl, den Workflow "Web-Flasher" unter Actions noch einmal starten.
