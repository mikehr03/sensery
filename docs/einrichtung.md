# Einrichtung

Vorher: [Bauteile und Verdrahtung](hardware.md), [Gehäuse drucken und montieren](../gehaeuse/README.md).

## Firmware aufspielen

Alle drei Wege gehen per USB. Danach folgt die
[Ersteinrichtung](#ersteinrichtung-im-hotspot) und das
[Kalibrieren](funktionen.md#kalibrierung). Die voreingestellte Korrektur passt nur
grob, deshalb nach dem Zusammenbau einmal abgleichen.

### Weg 1: Web-Flasher

1. <https://mikehr03.github.io/sensery/> in Chrome, Edge oder einem aktuellen
   Firefox am Computer öffnen.
2. Den ESP32-C3 per USB anschließen, "Per USB installieren" klicken und das Gerät
   auswählen. Fehlt es in der Liste, beim Einstecken die BOOT-Taste halten.
3. Beim ersten Mal "Erase device" ankreuzen. Bei einem Update nicht, dann bleiben
   Einstellungen und WLAN erhalten.

### Weg 2: ESPHome Web

1. `sensery-<version>.factory.bin` aus dem
   [neuesten Release](https://github.com/mikehr03/sensery/releases/latest) laden.
2. <https://web.esphome.io> öffnen, das Gerät verbinden und die Datei installieren.

### Weg 3: ESPHome Builder

Für eigene Änderungen und Updates per WLAN. Gebaut und getestet mit ESPHome
2026.12.2, in Home Assistant oder eigenständig.

1. Im ESPHome Builder ein Gerät anlegen und den Inhalt von
   `firmware/sensery.yaml` übernehmen.
2. Das Secret aus `firmware/secrets.yaml.example` im Builder anlegen.
3. Den Block `substitutions` ganz oben anpassen (Name, Hotspot, Höhe, Zeitzone).
   Bei mehreren Geräten braucht jedes einen eigenen `geraetename`. Wer ihn später
   ändert, lädt danach in Home Assistant die ESPHome-Integration des Geräts neu
   und trägt den neuen Namen in der Automation für externe Sensoren ein.
4. Das erste Mal per USB aufspielen, danach per WLAN (OTA).

### Unterschiede der fertigen Firmware (Weg 1 und 2)

- **Name:** Er endet auf die letzten Stellen der MAC-Adresse, zum Beispiel
  `sensery-a1b2c3`. Die Adresse ist dann `http://sensery-a1b2c3.local`, und in der
  Automation für externe Sensoren steht der Name mit dieser Endung.
- **Schlüssel:** Home Assistant vergibt ihn beim Hinzufügen, jedes Gerät bekommt
  einen eigenen. Bis dahin ist die Schnittstelle im Heimnetz offen, deshalb gleich
  nach der Einrichtung hinzufügen.
- **Updates:** nur per USB. Updates per WLAN bräuchten einen festen Schlüssel, der
  in der öffentlichen Datei für alle lesbar wäre.
- **Höhe und Zeitzone:** 100 m und Europe/Berlin. Eine andere Höhe verfälscht CO₂
  leicht, ein externer Luftdrucksensor gleicht das aus.

## In Home Assistant hinzufügen (optional)

Home Assistant findet den Sensery im Heimnetz von selbst (Einstellungen, Geräte und
Dienste). Nach Weg 3 fragt es nach dem Schlüssel `sensery_api_key`.

## Ersteinrichtung im Hotspot

Das geht mit jedem Handy oder Rechner, ohne Internet und ohne Home Assistant. Die
Sprache (Deutsch oder Englisch) lässt sich oben rechts umschalten.

1. Mit dem WLAN `Sensery` verbinden, Passwort `sensery-start` (Vorgaben aus
   `hotspot_name` und `hotspot_passwort`).
2. Die Einrichtung öffnet sich meist von selbst, sonst im Browser
   `http://192.168.4.1` aufrufen.
3. Schritt für Schritt WLAN und eigenes Web-Passwort festlegen. Übernommen wird
   alles erst am Ende mit "Speichern".
4. Sobald die Verbindung steht, schließt sich der Hotspot. Das eigene Gerät wieder
   mit dem Heimnetz verbinden und die angezeigte Adresse öffnen
   (`http://<geraetename>.local`). Klappt das nicht, steht die IP-Adresse im
   Router unter dem Gerätenamen. Anmelden mit Benutzer `admin`.

- **Falsches WLAN-Passwort:** Der Hotspot bleibt offen, dort lässt es sich korrigieren.
- **Ohne WLAN nutzen:** Den gleichnamigen Punkt in der Einrichtung wählen. Die
  Weboberfläche läuft dann im Hotspot.
- **Neuer Router:** Nach 90 Sekunden ohne WLAN öffnet sich der Hotspot wieder. Alle
  Einstellungen bleiben erhalten.
- **WLAN fest vorgeben:** Nur mit Weg 3. In der Konfiguration unter `wifi` die Zeilen
  `ssid` und `password` einkommentieren und die Werte in die Secrets eintragen.

## Externe Sensoren (optional)

Der Sensery kann Temperatur, Feuchte, Luftdruck und Präsenz auch von anderen
Sensoren aus Home Assistant übernehmen. Ohne diesen Schritt nutzt er nur seine
eigenen.

1. `homeassistant/blueprints/externe-sensoren.yaml` nach
   `config/blueprints/automation/sensery/` kopieren und Automationen neu laden.
2. Aus dem Blueprint eine Automation anlegen, den `geraetename` eintragen und die
   Sensoren auswählen.
3. Am Gerät "Temperaturquelle" und "Feuchtequelle" auf "Extern" stellen.

## Sicherheit

Die Weboberfläche ist mit dem Benutzer `admin` und einem Werkspasswort geschützt
(`web_werkspasswort` in der Konfiguration). Es ist öffentlich bekannt, deshalb
bei der Einrichtung ein eigenes festlegen oder es später unter "Web-Passwort"
ändern, in der Weboberfläche oder in Home Assistant. Bis dahin erinnert der "Gerätestatus" daran.

Auch das Hotspot-Passwort ist öffentlich bekannt. Wer in Reichweite ist, während der
Hotspot offen ist, kann das WLAN des Geräts ändern. Messwerte, Einstellungen und ein
eigenes Web-Passwort bleiben durch die Anmeldung geschützt. Mehr Schutz bietet ein
eigenes `hotspot_passwort`.

Alle anderen Zugangsdaten stehen nur in `secrets.yaml` (per `.gitignore` ausgeschlossen).
In der Konfiguration selbst stehen nur `!secret`-Verweise.
