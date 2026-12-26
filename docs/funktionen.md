# Funktionen und Logik

## Messwerte

- CO₂, Temperatur, Luftfeuchte (SCD41, alle 30 s, Median über 3 Werte).
  CO₂-Druckausgleich über einen externen Luftdrucksensor (Blueprint), sonst über
  die Höhe aus der Konfiguration.
- VOC-Index (SGP41, 1 bis 500, 100 = üblicher Wert der letzten Stunden), mit
  Temperatur und Feuchte vom SCD41 ausgeglichen. Braucht nach dem ersten Start
  etwa 1 bis 2 Stunden zum Einlernen.
- NOx-Index (SGP41, 1 bis 500, 1 = üblich), bezogen auf die letzten 24 Stunden.
  Ein reiner SGP40 liefert keinen NOx-Wert.
- Helligkeit (BH1750).
- Berechnet: Taupunkt, absolute Feuchte (Wobus), Raumluft-AQI, CO₂-Qualitätswert.
- Die ersten zwei SCD41-Messungen nach dem Start werden verworfen (rund 4 °C zu
  hoch). Kommt 5 Minuten lang kein neuer Wert, wird der Messwert ungültig.

## Quellen für Temperatur und Feuchte

Der SCD41 misst im Gehäuse zu warm. "Raumtemperatur" und "Raumfeuchte" sind die
Werte, mit denen AQI, Feuchtewarnung, Taupunkt und absolute Feuchte rechnen:

| Auswahl | Optionen |
|---|---|
| Temperaturquelle | Intern (SCD41, Standard), Extern (HA-Sensor) |
| Feuchtequelle | Intern (SCD41, Standard), Extern (HA-Sensor) |

Welche Sensoren "Extern" sind, wählst du in Home Assistant in der Automation aus
dem Blueprint "Sensery: Externe Sensoren", frei aus allen vorhandenen. Mehrere
Temperatur- oder Feuchtesensoren werden gemittelt, °F wird umgerechnet. Die
Automation ruft bei jeder Änderung und einmal pro Minute die Aktion
`esphome.<geraetename>_externe_werte` auf (Bindestriche als Unterstriche).

- Fehlt der externe Wert, gilt sofort der SCD41, kommt gar nichts mehr aus Home
  Assistant, nach 5 Minuten. "Klimaquelle aktiv" zeigt das an.
- Feuchte "Intern" wird auf die Raumtemperatur umgerechnet. Temperatur "Intern"
  zusammen mit Feuchte "Extern" vermeiden, der Taupunkt passt dann nicht.

## Kalibrierung

"Temperatur" und "Luftfeuchtigkeit" sind korrigierte SCD41-Werte:

    Temperatur = Rohwert + Korrektur Temperatur + Korrektur LED-Ring × Ringwärme

Die Ringwärme folgt der Ringleistung mit rund 16 Minuten Verzögerung. Startwerte
−3,4 °C und −5,3 °C (Messung vom 26.12.2026). Nach einem Neustart muss sich die
Korrektur etwa 45 Minuten einpendeln.

1. Referenz festlegen, der Sensery läuft seit mindestens 1 Stunde. Entweder
   externe Sensoren im Blueprint auswählen oder (auch ohne Home Assistant) den
   Wert eines Thermometers direkt neben dem Gerät bei "Referenz Temperatur" und
   "Referenz Luftfeuchtigkeit" eintragen. Die Eingabe gilt 10 Minuten und nur
   für einen Abgleich.
2. Ring 1 Stunde aus lassen ("LED Automatik" aus), "Temperatur und Feuchte kalibrieren" drücken.
3. Ring 1 Stunde gleichmäßig an lassen, noch einmal drücken.

"Kalibrierung Status" zeigt das Ergebnis oder den Grund für einen Abbruch. Alle
Korrekturwerte lassen sich auch von Hand ändern.

- **CO₂:** "SCD41 CO2-Kalibrierung 420 ppm" nur an frischer Außenluft drücken.
  Gesperrt in den ersten 5 Minuten nach dem Start und ab 800 ppm.
- **Helligkeit:** "Korrektur Helligkeit Faktor" (Standard 1), Vergleich mit einem
  Luxmeter.
- VOC, NOx und Radar brauchen keinen Abgleich, VOC und NOx lernen selbst.

## Raumluft-AQI (eigene Kennzahl, 0 bis 100)

Kein offizieller Index. Gewichtung: CO₂ 70 %, Feuchte 20 %, Temperatur 10 %.

| Teil | 100 Punkte | 0 Punkte |
|---|---|---|
| CO₂ | ≤ 600 ppm | ≥ 2000 ppm (linear dazwischen) |
| Feuchte | 40 bis 60 % | ≤ 20 % oder ≥ 80 % |
| Temperatur | 19 bis 23 °C | ≤ 12 °C oder ≥ 30 °C |

Text: ab 85 Sehr gut, ab 70 Gut, ab 50 Mittel, ab 30 Schlecht, sonst Sehr schlecht.

Der schlechteste Einzelwert begrenzt die Note. CO₂ ab 800 ppm höchstens Gut, ab
1000 Mittel, ab 1400 Schlecht, ab 2000 Sehr schlecht. Feuchte und Temperatur
allein drücken höchstens auf Schlecht. Mit dem Schalter "VOC in Luftnote"
(Standard aus) begrenzt auch VOC: ab 150 Mittel, ab 250 Schlecht, ab 400 Sehr
schlecht.

CO₂-Text: unter 800 Sehr gut, unter 1000 Gut, unter 1400 Erhöht, unter 2000
Schlecht, sonst Sehr schlecht. Warnungen: "Lüften empfohlen" ab 1000 ppm,
"Luftfeuchtigkeit zu hoch" ab 65 %.

VOC-Text (Stufen nach Sensirion): unter 100 Sehr gut, unter 150 Gut, unter 250
Erhöht, unter 400 Schlecht, sonst Sehr schlecht.

NOx-Text (eigene Stufen): 1 Sehr gut, bis 20 Gut, unter 100 Erhöht, unter 300
Schlecht, sonst Sehr schlecht. NOx fließt nicht in den AQI ein.

## LED-Ampel

| AQI | Farbe |
|---|---|
| keine Daten | Blau |
| 85 bis 100 | Grün |
| 70 bis 84 | Hellgrün |
| 50 bis 69 | Orange |
| 30 bis 49 | Rot-Orange |
| unter 30 | Rot |

- **LED Automatik:** an = Ampel, aus = Ring frei per Home Assistant steuerbar
  (Effekte: Pulsieren, Zufällig, Regenbogen, Farbwechsel).
- **Helligkeit:** tagsüber "LED Helligkeit Tag" (Standard 90 %), im Nachtfenster
  "LED Helligkeit Nacht" (Standard 25 %), gleich für alle Farben.
- **Nachtmodus:** Nur im Nachtfenster ("LED Nacht ab" 22 Uhr bis "LED Nacht bis"
  7 Uhr) bleibt der Ring unter der Helligkeitsschwelle (Standard 5 lx) aus. Bei
  AQI unter 30 leuchtet er dann ganz schwach rot. Die Uhrzeit kommt aus Home
  Assistant oder aus dem Internet (NTP); ohne Uhrzeit entscheidet nur die Helligkeit.
- **Präsenzkopplung:** Ampel nur, wenn jemand im Raum ist, plus Nachlaufzeit
  (Standard 2 min). Quelle wählbar: Radar, Präsenzmelder aus Home Assistant
  oder beides. Den Melder wählst du im Blueprint, bei mehreren
  reicht einer. Das Ergebnis steht auch als "Anwesenheit" in Home Assistant.
- Nach einem Neustart bleibt der Ring aus, bis Messwerte da sind (höchstens
  3 Minuten), danach steht Blau für fehlende Daten.

Ampel, Nachtmodus und Präsenzkopplung laufen auf dem ESP, auch ohne Home Assistant.

### Fehlersignale

Bei einem Fehler blinkt der Ring alle 30 Sekunden kurz und zeigt danach wieder
die Luftqualität. Abschaltbar mit "LED Fehlersignale".

| Blinken | Bedeutung | Was tun |
|---|---|---|
| 4 × violett | Ein Sensor ist ausgefallen oder liefert nichts | "Sensor-Status" lesen, Verkabelung prüfen, neu starten |
| 3 × weiß | Einrichtung nötig, kein WLAN eingetragen | Mit dem Hotspot des Geräts verbinden |
| 2 × blau | Seit 2 Minuten kein WLAN | Router prüfen oder über den Hotspot neu einrichten |

Dauerhaft blau heißt: keine Luftdaten. Es blinkt nur, wenn die Ampel gerade
leuchtet, also nicht im Nachtmodus, bei leerem Raum (Präsenzkopplung) oder bei
manueller Steuerung.

## Betrieb ohne Home Assistant

Messen, Luftnote, Ampel, Radar und Kalibrierung laufen komplett auf dem Gerät.
Bedienen lässt es sich über die Weboberfläche `http://<geraetename>.local/`,
siehe unten. Ohne WLAN misst das Gerät weiter und startet nicht neu.
Nach 90 Sekunden ohne WLAN öffnet es einen eigenen Hotspot. Unter
`http://192.168.4.1` lässt sich dort ein neues WLAN eintragen oder die
Weboberfläche öffnen, siehe
[Ersteinrichtung](einrichtung.md#ersteinrichtung-im-hotspot). Einen Verlauf
speichert das Gerät nicht, dafür braucht es Home Assistant.

## Radar (LD2450)

- Bis zu 3 Ziele mit X, Y, Entfernung, Winkel, Geschwindigkeit.
- Präsenz (1 s an / 10 s aus), Bewegung (1 s / 3 s), Statisch (2 s / 10 s).
- 3 Zonen mit Zählern. Koordinaten in mm: X −3000 bis 3000, Y 0 bis 6000,
  Sensor bei 0/0. Zonenmodus: Disabled, Detection, Filter.
  Koordinaten und Zonen sind in Home Assistant standardmäßig deaktiviert.
  Achtung: Detection mit leeren Zonen filtert alle Ziele heraus.

## Bluetooth-Proxy

Mit dem Schalter "Bluetooth-Proxy" reicht der Sensery Bluetooth-Geräte (BLE) in
seiner Nähe an Home Assistant weiter, zum Beispiel einen SwitchBot. Bis zu zwei
aktive Verbindungen gleichzeitig sind möglich, damit lassen sich Geräte auch
schalten. Ab Werk ist der Proxy aus, die Einstellung bleibt nach einem Neustart
erhalten.

WLAN und Bluetooth teilen sich ein Funkmodul, und Bluetooth braucht viel
Arbeitsspeicher. Bei schwachem WLAN kann die Verbindung dadurch schlechter
werden, dann den Proxy ausschalten. "Freier Arbeitsspeicher" zeigt die Reserve,
unter 25 kB warnt der Gerätestatus.

## Weboberfläche

Die Seite kommt komplett vom Gerät und lädt nichts aus dem Internet.

| Seite | Inhalt |
|---|---|
| Luft | Messwerte mit Einordnung, Hinweis zum Lüften, Verlauf seit dem Öffnen |
| Präsenz | Live-Radar, Zonen zeichnen, Radar-Einstellungen |
| Ampel | Vorschau des Rings, Helligkeit, Nachtmodus, Anwesenheit, Ring von Hand |
| Abgleich | Quellen, Abgleich mit einem Thermometer, Korrekturwerte |
| System | Gerätestatus, Funk, Web-Passwort, Neustart, alle Messwerte, Protokoll |

- **Speichern:** Geänderte Einstellungen sind markiert und gelten erst nach
  "Speichern". "Verwerfen" stellt den alten Stand wieder her. Übernimmt das Gerät
  einen Wert nicht, nennt die Seite die betroffene Einstellung. Einstellungen, die
  in Home Assistant geändert werden, gelten weiterhin sofort.
- **Aktionen** wie Neustart oder Abgleich fragen vorher nach.
- **Deutsch und Englisch:** Oben rechts umschaltbar, vorgegeben ist die Sprache des
  Browsers. Übersetzt wird nur die Anzeige, die Entitäten in Home Assistant behalten
  ihre deutschen Namen.
- **Sparsam:** Live-Daten überträgt das Gerät nur, solange die Seite offen und
  sichtbar ist. Im Hintergrund trennt sie sich nach etwa 10 Sekunden.
- **Anpassen:** Quellen sind `firmware/web/index.html` (Weboberfläche) und
  `firmware/web/einrichtung.html` (Einrichtung im Hotspot), die
  englischen Texte stehen jeweils in `EN` und `MUSTER`. Danach
  `python3 firmware/web/einbauen.py firmware/sensery.yaml` ausführen, das baut
  beide Seiten in die YAML ein. Symbole: Material Design Icons (Apache 2.0).

## Passwort der Weboberfläche

- **Ändern:** Bei "Web-Passwort" ein neues Passwort mit 8 bis 63 Zeichen
  eintragen, in der Weboberfläche oder in Home Assistant. Es gilt sofort und
  bleibt nach Neustart und Update erhalten. Benutzer ist immer `admin`.
- **Vergessen:** "Web-Passwort zurücksetzen" in Home Assistant drücken, dann gilt
  wieder das Werkspasswort.
- Das Feld zeigt das Passwort nie an. Die Weboberfläche nutzt HTTP ohne
  Verschlüsselung, ein neues Passwort also nur im eigenen Netz eintragen.

## Diagnose

"Gerätestatus" fasst in Klartext zusammen, was nicht stimmt und was hilft
(Sensor, WLAN, Einrichtung, fehlende externe Sensoren), sonst steht dort "OK".

"Sensor-Störung" geht an, wenn ein Sensor beim Start ausfällt oder im Betrieb
verstummt (5 Minuten ohne neuen Wert, Radar 1 Minute). "Sensor-Status" nennt den
betroffenen Sensor.
