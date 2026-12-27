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

Bei einer neuen Version von ESPHome die Versionen in
[`THIRD-PARTY-NOTICES.md`](../THIRD-PARTY-NOTICES.md) und die Texte in `licenses/` anpassen. CI
vergleicht die Liste mit der gebauten Firmware und meldet, was fehlt oder veraltet ist.

1. In `CHANGELOG.md` einen Abschnitt `## 1.1.0 – 2027-01-31` anlegen und mergen.
2. Auf GitHub ein Release mit dem Tag `v1.1.0` auf `main` veröffentlichen.
3. GitHub baut die Firmware (etwa 6 Minuten), hängt die Dateien an das Release und
   aktualisiert danach den [Web-Flasher](https://mikehr03.github.io/sensery/).
4. In den Text des Releases gehört dieser Hinweis:

   > **License:** own source MIT, enclosure CC BY-NC-SA 4.0. The ready-made firmware (`.bin`) contains
   > ESPHome and is licensed as a whole under the GPL-3.0. Source: this repository at the tag of the
   > release. Components and license texts:
   > [THIRD-PARTY-NOTICES.md](https://github.com/mikehr03/sensery/blob/main/THIRD-PARTY-NOTICES.md)
   > and `sensery-licenses-<version>.zip`.

| Datei | Inhalt |
|---|---|
| `sensery-<version>.factory.bin` | Fertige Firmware aus `firmware/sensery.factory.yaml` |
| `sensery-esphome-<version>.zip` | Konfiguration für den ESPHome Builder |
| `sensery-licenses-<version>.zip` | Lizenzen und Hinweise zur fertigen Firmware |
| `sensery-enclosure-<version>.zip` | Druckdateien mit Anleitung und Lizenz |
| `SHA256SUMS` | Prüfsummen |

Bei jeder Änderung baut CI dieselben Dateien mit der Version 0.0.0. Schlägt nur der
Web-Flasher fehl, den Workflow "Web-Flasher" unter Actions noch einmal starten.
