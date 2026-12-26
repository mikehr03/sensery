<div align="center">

<img src="docs/assets/banner-en.png" alt="Sensery by Mike Ehrenberg: air quality and presence for Home Assistant" width="100%">

**A small cube that measures your air, knows when someone is in the room and shows when to open a window.**
**Runs locally, no cloud.**

[![CI](https://github.com/mikehr03/sensery/actions/workflows/ci.yml/badge.svg)](https://github.com/mikehr03/sensery/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/mikehr03/sensery)](https://github.com/mikehr03/sensery/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![Enclosure: CC BY-NC-SA 4.0](https://img.shields.io/badge/enclosure-CC%20BY--NC--SA%204.0-lightgrey)](gehaeuse/LICENSE)
[![ESPHome](https://img.shields.io/badge/ESPHome-2026.12-14b8a6)](https://esphome.io)

[Install in the browser](https://mikehr03.github.io/sensery/) · [Quick start](#-quick-start) · [Documentation](#-documentation) · [Enclosure](gehaeuse/README.md) · [Changelog](CHANGELOG.md) · [Deutsch ↓](#-deutsch)

</div>

---

`Sensery` is a DIY room sensor built on an ESP32-C3 and ESPHome, in a 3D-printed enclosure of
65 × 65 × 60 mm. It turns its readings into one air quality score from 0 to 100:

- **Air is good** → the cube glows green.
- **Air gets worse** → it turns orange, then red. Time to open a window.

```
SCD41    CO₂, temperature, humidity ─┐
SGP41    VOC, NOx ───────────────────┤                ┌──► LED ring (traffic light)
BH1750   brightness ─────────────────┼──► ESP32-C3 ───┼──► Home Assistant
LD2450   presence radar ─────────────┘                └──► own web interface
```

Measuring, scoring and the light all run on the device, so it also works without Home Assistant.

<!-- Photo: save it as docs/fotos/geraet.jpg and uncomment the next line.
![Sensery in use](docs/fotos/geraet.jpg)
-->

## ✨ Features

- **[Air quality](docs/funktionen.md#messwerte)**: CO₂, VOC and NOx index, temperature, humidity, dew
  point and absolute humidity.
- **[Air quality score](docs/funktionen.md#raumluft-aqi-eigene-kennzahl-0-bis-100)** from CO₂, humidity
  and temperature, limited by the worst of them.
- **[LED traffic light](docs/funktionen.md#led-ampel)** with day and night brightness, a night mode and
  an option to light up only when someone is in the room.
- **[Presence radar](docs/funktionen.md#radar-ld2450)** for up to 3 people, moving or still, with 3
  zones.
- **[Calibration](docs/funktionen.md#kalibrierung)** at the push of a button, no reflashing needed.
- **[External sensors](docs/einrichtung.md#externe-sensoren-optional)** from Home Assistant can replace
  the built-in temperature, humidity and presence values, chosen in a blueprint.
- **[Self-diagnosis](docs/funktionen.md#diagnose)**: blink codes on the ring and a plain-text status.
- **[Installation in the browser](#three-ways-to-install)** over USB, no other software needed.
- **[Guided setup](docs/einrichtung.md#ersteinrichtung-im-hotspot)** on your phone, step by step, without
  internet or an app.
- **[Own web interface](docs/funktionen.md#weboberfläche)** in English and German, with login: readings with
  trend, live radar with zone drawing, light, calibration and system. No internet needed.
- **[Bluetooth proxy](docs/funktionen.md#bluetooth-proxy)** for Home Assistant that forwards nearby BLE
  devices such as a SwitchBot. Off by default.
- **[Works without Home Assistant](docs/funktionen.md#betrieb-ohne-home-assistant)**, everything can be
  set in the browser.

The setup and the web interface are in English and German. The documentation and the entity names in
Home Assistant are in German.

![Web interface: room air, presence with live radar, light and calibration](docs/assets/screenshots/weboberflaeche-en.webp)

*The web interface, shown with sample values.*

## 🚀 Quick start

1. Get the parts and wire them up: [Hardware](docs/hardware.md).
2. Print the four parts and assemble them with six M3 screws: [Enclosure](gehaeuse/README.md).
3. Install the firmware over USB in one of the [three ways](#three-ways-to-install) below.
4. Connect your phone to the hotspot `Sensery` (password `sensery-start`) and follow the
   [guided setup](docs/einrichtung.md#ersteinrichtung-im-hotspot): check the sensors, choose your
   Wi-Fi, set your own web password.
5. Optional: add the discovered device in Home Assistant, best right after the setup.
6. Let it run for an hour, then [calibrate](docs/funktionen.md#kalibrierung) temperature and humidity.
   The preset correction only fits roughly.

### Three ways to install

| | Web flasher | ESPHome Web | ESPHome Builder |
|---|---|---|---|
| **Best for** | most people | flashing a file you downloaded | changing the configuration |
| **You need** | Chrome, Edge or a current Firefox on a computer | Chrome or Edge on a computer | ESPHome, for example in Home Assistant |
| **How** | [Open the web flasher](https://mikehr03.github.io/sensery/) and click "Install via USB" | Download `sensery-….factory.bin` from the [latest release](https://github.com/mikehr03/sensery/releases/latest) and install it at [web.esphome.io](https://web.esphome.io) | Use [`firmware/sensery.yaml`](firmware/sensery.yaml), see [Installation](docs/einrichtung.md#weg-3-esphome-builder) |
| **Updates** | over USB, settings are kept | over USB, settings are kept | over Wi-Fi |
| **Key for Home Assistant** | assigned by Home Assistant when you add it | the same | your own `sensery_api_key` |
| **Address** | `http://sensery-xxxxxx.local/` | the same | `http://sensery.local/` |

`xxxxxx` stands for the last digits of the MAC address. The setup shows you the full address.

![Guided setup: welcome, Wi-Fi, web password and done](docs/assets/screenshots/einrichtung-en.webp)

*The guided setup, shown with sample values. Not pictured: the choice for Home Assistant and the final
check.*

### Where to find the device

| Situation | Address |
|---|---|
| In your home network | the address shown at the end of the setup, or the IP address from your router |
| Connected to its hotspot "Sensery" | `http://192.168.4.1` |

- **Hotspot:** it opens right away as long as no Wi-Fi is set up, later after 90 seconds without a
  connection. Password: `sensery-start`.
- **Login in your home network:** user `admin` with the web password you chose during setup. If you
  skipped that step, it is the value of `web_werkspasswort` in `firmware/sensery.yaml`.
- **Without Wi-Fi:** choose that option in the setup, the web interface then runs in the hotspot.
- If you changed `geraetename`, `hotspot_name` or `hotspot_passwort`, use your own values.

Built and tested with ESPHome 2026.12.2. External sensors and renaming a device:
[Installation and setup](docs/einrichtung.md).

## 📚 Documentation

| Build | Use | Connect |
|---|---|---|
| [Hardware and pins](docs/hardware.md) | [Functions and logic](docs/funktionen.md) | [Blueprint: external sensors](homeassistant/blueprints/externe-sensoren.yaml) |
| [Enclosure](gehaeuse/README.md) | [Calibration](docs/funktionen.md#kalibrierung) | [Example automations](homeassistant/automationen.yaml) |
| [Installation and setup](docs/einrichtung.md) | [Blink codes](docs/funktionen.md#fehlersignale) | [Logo and banner](docs/assets/README.md) |
| [All options](firmware/sensery.yaml) | [Self-diagnosis](docs/funktionen.md#diagnose) | [Bluetooth proxy](docs/funktionen.md#bluetooth-proxy) |
| [Changelog](CHANGELOG.md) | [Web interface](docs/funktionen.md#weboberfläche) | [Releases](https://github.com/mikehr03/sensery/releases) |

<!-- Photos: save them under docs/fotos/ and uncomment this section.
## 🖼️ Photos

| Inside | Home Assistant |
|---|---|
| ![Sensery with the cover removed](docs/fotos/innen.jpg) | ![Sensery on a Home Assistant dashboard](docs/fotos/home-assistant.jpg) |
-->

## ⚠️ Good to know

- **New in 1.0.0 and not yet proven on real hardware:** the ready-made firmware from the web flasher, the
  guided setup in the hotspot, the light baffle and the current version of the bottom part. The
  sensors, the score, the light and the web interface have been running on a real device. Please report
  problems in the [issues](https://github.com/mikehr03/sensery/issues).
- The factory web password and the hotspot password are public, they are in this repository. Set your
  own web password during setup, and change `hotspot_passwort` if you want more protection. The web
  interface uses plain HTTP, so keep it on your internal network.
- Wi-Fi and Bluetooth share one radio. If the Wi-Fi signal is weak, leave the Bluetooth proxy off.
- The score is not an official air quality index, and Sensery is not a safety device. It does not
  replace a smoke or carbon monoxide alarm.
- With the ready-made firmware, Home Assistant assigns the key when you add the device. Until then,
  anyone in your home network could add it, so do it right after the setup.
- The electronics warm up the enclosure. Without calibration, temperature reads too high and humidity
  too low.

## 📄 License

- **Enclosure** (everything in `gehaeuse/`): [CC BY-NC-SA 4.0](gehaeuse/LICENSE). Remixes are welcome
  if you credit Mike Ehrenberg and share them under the same license. Selling is not allowed.
- **Everything else**: [MIT](LICENSE). The icons in the web interface are Material Design Icons
  (Apache 2.0).

---

## 🇩🇪 Deutsch

**Ein kleiner Würfel, der deine Luft misst, merkt, ob jemand im Raum ist, und zeigt, wann du lüften
solltest.**

Sensery misst CO₂, VOC, NOx, Temperatur, Luftfeuchte und Helligkeit und erkennt per Radar bis zu 3
Personen. Aus CO₂, Feuchte und Temperatur wird eine Luftnote von 0 bis 100. Bei guter Luft leuchtet der
Würfel grün, bei schlechter orange bis rot. Alles läuft lokal auf dem Gerät, auch ohne Home Assistant.

Bedienen lässt er sich im Browser über die eigene [Weboberfläche](docs/funktionen.md#weboberfläche) mit
Live-Radar. Auf Wunsch reicht er als [Bluetooth-Proxy](docs/funktionen.md#bluetooth-proxy) Geräte wie
einen SwitchBot an Home Assistant weiter. Das ist ab Werk aus.

![Weboberfläche: Raumluft, Präsenz mit Live-Radar, Ampel und Abgleich](docs/assets/screenshots/weboberflaeche-de.webp)

*Die Weboberfläche mit Beispielwerten.*

1. Teile besorgen und verdrahten: [Hardware](docs/hardware.md).
2. Die vier Teile drucken und mit sechs M3-Schrauben montieren: [Gehäuse](gehaeuse/README.md).
3. Die Firmware per USB aufspielen, auf einem der drei Wege unten.
4. Das Handy mit dem Hotspot `Sensery` verbinden (Passwort `sensery-start`) und der
   [geführten Einrichtung](docs/einrichtung.md#ersteinrichtung-im-hotspot) folgen: Sensoren prüfen,
   WLAN wählen, eigenes Web-Passwort setzen.
5. Auf Wunsch das gefundene Gerät in Home Assistant hinzufügen, am besten gleich nach der Einrichtung.
6. Nach einer Stunde Betrieb Temperatur und Feuchte [kalibrieren](docs/funktionen.md#kalibrierung).
   Die voreingestellte Korrektur passt nur grob.

**Drei Wege zur Installation**

| | Web-Flasher | ESPHome Web | ESPHome Builder |
|---|---|---|---|
| **Gut für** | die meisten | eine heruntergeladene Datei | eigene Änderungen an der Konfiguration |
| **Du brauchst** | Chrome, Edge oder einen aktuellen Firefox am Computer | Chrome oder Edge am Computer | ESPHome, zum Beispiel in Home Assistant |
| **So geht es** | [Web-Flasher öffnen](https://mikehr03.github.io/sensery/) und "Per USB installieren" klicken | `sensery-….factory.bin` aus dem [neuesten Release](https://github.com/mikehr03/sensery/releases/latest) laden und auf [web.esphome.io](https://web.esphome.io) aufspielen | [`firmware/sensery.yaml`](firmware/sensery.yaml) verwenden, siehe [Installation](docs/einrichtung.md#weg-3-esphome-builder) |
| **Updates** | per USB, Einstellungen bleiben | per USB, Einstellungen bleiben | per WLAN |
| **Schlüssel für Home Assistant** | vergibt Home Assistant beim Hinzufügen | dasselbe | eigener `sensery_api_key` |
| **Adresse** | `http://sensery-xxxxxx.local/` | dasselbe | `http://sensery.local/` |

`xxxxxx` steht für die letzten Stellen der MAC-Adresse. Die Einrichtung zeigt die vollständige Adresse.

![Geführte Einrichtung: Willkommen, WLAN, Web-Passwort und Fertig](docs/assets/screenshots/einrichtung-de.webp)

*Die geführte Einrichtung mit Beispielwerten. Nicht im Bild: die Wahl für Home Assistant und die letzte
Prüfung.*

**So erreichst du das Gerät**

| Situation | Adresse |
|---|---|
| Im Heimnetz | die Adresse vom Ende der Einrichtung oder die IP-Adresse aus deinem Router |
| Mit seinem Hotspot "Sensery" verbunden | `http://192.168.4.1` |

- **Hotspot:** Er öffnet sich sofort, solange kein WLAN eingerichtet ist, später nach 90 Sekunden ohne
  Verbindung. Passwort: `sensery-start`.
- **Anmeldung im Heimnetz:** Benutzer `admin` mit dem Web-Passwort aus der Einrichtung. Wer den Schritt
  übersprungen hat, findet es als `web_werkspasswort` in `firmware/sensery.yaml`.
- **Ohne WLAN:** In der Einrichtung auswählen, die Weboberfläche läuft dann im Hotspot.
- Wer `geraetename`, `hotspot_name` oder `hotspot_passwort` ändert, nimmt die eigenen Werte.

**Neu in 1.0.0 und noch nicht am echten Gerät erprobt:** die fertige Firmware aus dem Web-Flasher, die
geführte Einrichtung im Hotspot, die Lichtblende und das aktuelle Unterteil. Sensoren, Luftnote, Ampel
und Weboberfläche laufen bereits auf einem echten Gerät. Probleme bitte als
[Issue](https://github.com/mikehr03/sensery/issues) melden.

Die Luftnote ist kein offizieller Index, und Sensery ersetzt keinen Rauch- oder CO-Melder. Alle Details
stehen in [Funktionen und Logik](docs/funktionen.md).

**Lizenz:** Das Gehäuse steht unter [CC BY-NC-SA 4.0](gehaeuse/LICENSE): Remixe sind erlaubt, wenn Mike
Ehrenberg genannt wird und sie unter derselben Lizenz stehen, Verkauf nicht. Alles andere steht unter
[MIT](LICENSE), die Symbole der Weboberfläche sind Material Design Icons (Apache 2.0).

---

<div align="center">

<img src="docs/assets/me-logo.png" width="40" alt="ME"><br>
<sub>Made by <b>Mike Ehrenberg</b> · <a href="https://github.com/mikehr03">github.com/mikehr03</a> · <a href="LICENSE">MIT License</a></sub>

</div>
