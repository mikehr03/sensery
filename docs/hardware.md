# Hardware

## Bauteile

| Bauteil | Aufgabe | Anschluss |
|---|---|---|
| ESP32-C3 Super Mini | Steuerung, WLAN | USB-C (Strom) |
| Sensirion SCD41 (Modul) | CO₂, Temperatur, Luftfeuchte | I²C 0x62 |
| Sensirion SGP41 (Modul) | VOC- und NOx-Index | I²C 0x59 |
| BH1750 (GY-302) | Helligkeit | I²C 0x23 |
| HLK-LD2450 | mmWave-Radar, bis 3 Personen, 3 Zonen | UART 256000 8N1 |
| WS2812 LED-Ring, 8 LEDs (ca. Ø 32 mm) | Luftqualitäts-Ampel | GPIO7, GRB |
| Lochrasterplatine 51 × 50 mm | Träger für alles | |

## Pinbelegung

| GPIO | Funktion |
|---|---|
| GPIO8 | I²C SDA (50 kHz) |
| GPIO9 | I²C SCL |
| GPIO21 | UART TX → LD2450 RX |
| GPIO20 | UART RX ← LD2450 TX |
| GPIO7 | Daten LED-Ring |

## Hinweise aus dem Aufbau

- SCD41: Lötstellen an SDA/SCL prüfen. Ohne Durchgang auf SDA fällt der Sensor
  beim Start aus ("Failed to stop measurements"). Steckverbinder (JST/Qwiic)
  sind robuster als fest verlötete Drähte.
- SCD41 möglichst weit weg von ESP und LED-Ring, nah an den Lüftungsschlitzen.
  Temperatur und Feuchte erst im fertigen Gehäuse kalibrieren, siehe
  [funktionen.md](funktionen.md#kalibrierung).
- LD2450: kein Metall und kein Kleber vor den Antennen. Eine dünne, gleichmäßige
  Kunststoffwand ist in Ordnung. Bluetooth des Radars ausschalten.
- ESP32-C3: Keramikantenne frei halten, keine Schraube davor.
- BH1750: braucht ein Lichtfenster, nicht ins Licht des LED-Rings richten.
