#!/usr/bin/env python3
"""Baut die beiden Seiten der Weboberfläche in eine Sensery-YAML ein.

web/index.html       Weboberfläche, Text zwischen R"seite( und )seite"
web/einrichtung.html Einrichtung im Hotspot, Text zwischen R"einr( und )einr"
web/sprache.js       Umschalten auf Englisch, kommt in beide Seiten. Die Seiten sind
                     deutsch geschrieben, die Übersetzungen stehen dort in EN und
                     MUSTER (auch für Texte, die die Firmware schickt).

Aufruf: python3 firmware/web/einbauen.py [firmware/sensery.yaml]
"""
import re
import sys
from pathlib import Path

ordner = Path(__file__).parent
ziel = Path(sys.argv[1]) if len(sys.argv) > 1 else ordner.parent / "sensery.yaml"
yaml = ziel.read_text(encoding="utf-8")
start = (ordner / "index.html").read_text(encoding="utf-8")
# Das Logo steht nur in index.html.
logo = re.search(r'<svg class="zeichen".*?</svg>\s*<svg class="wort".*?</svg>', start, re.S).group()
einrichtung = (ordner / "einrichtung.html").read_text(encoding="utf-8").replace("[[logo]]", logo)

sprache = (ordner / "sprache.js").read_text(encoding="utf-8")

for marke, seite in {"seite": start, "einr": einrichtung}.items():
    seite = seite.replace("[[sprache]]", sprache)
    zeilen = [z.strip() for z in seite.splitlines() if z.strip()]
    # ESPHome verarbeitet den Text der Lambda vor dem Kompilieren.
    for muster, grund in {
        r"//": "ESPHome entfernt // als Kommentar",
        r"/\*": "ESPHome entfernt /* */ als Kommentar",
        r"\$": "$ gilt in ESPHome als Platzhalter",
        r"\bid\(": "id(...) ersetzt ESPHome durch eine Komponente",
        rf"\){marke}\"": "beendet den C++-Text",
    }.items():
        for zeile in zeilen:
            if re.search(muster, zeile):
                sys.exit(f"Nicht erlaubt ({grund}): {zeile[:120]}")
    teile = re.compile(rf'(?<=R"{marke}\()(.*?)(?=\){marke}";)', re.S)
    if len(teile.findall(yaml)) != 1:
        sys.exit(f'Stelle R"{marke}(...) in {ziel} nicht gefunden')
    neu = ("\n" + " " * 12).join(zeilen)
    yaml = teile.sub(lambda _: neu, yaml)
    print(f"{marke}: {len(chr(10).join(zeilen).encode())} Bytes")
ziel.write_text(yaml, encoding="utf-8")
