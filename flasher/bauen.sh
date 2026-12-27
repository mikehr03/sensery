#!/usr/bin/env bash
# Baut die Seite des Web-Flashers: flasher/bauen.sh <firmware.factory.bin> <version> <zielordner>
set -euo pipefail
bin=$1 version=$2 ziel=$3
wurzel=$(cd "$(dirname "$0")/.." && pwd)
tools=10.5.2  # Version von ESP Web Tools

mkdir -p "$ziel/esp-web-tools"
cp "$wurzel/flasher/index.html" "$wurzel/docs/assets/icon.svg" "$wurzel/docs/assets/logo-dark.svg" "$ziel/"
cp "$bin" "$ziel/sensery-$version.factory.bin"

# ESP Web Tools selbst ausliefern, damit die Seite nichts von fremden Servern lädt.
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
(cd "$temp" && npm pack --silent "esp-web-tools@$tools" > /dev/null && tar xzf ./*.tgz)
cp -r "$temp/package/dist/web/." "$temp/package/LICENSE" "$ziel/esp-web-tools/"

# Lizenzen der Firmware und des Web-Flashers mit ausliefern
cp -r "$wurzel/LICENSE" "$wurzel/THIRD-PARTY-NOTICES.md" "$wurzel/licenses" "$ziel/"

# Ohne Improv: Das WLAN wird danach im Hotspot eingerichtet.
cat > "$ziel/manifest.json" <<JSON
{
  "name": "Sensery",
  "version": "$version",
  "new_install_prompt_erase": true,
  "new_install_improv_wait_time": 0,
  "builds": [
    {
      "chipFamily": "ESP32-C3",
      "parts": [{ "path": "sensery-$version.factory.bin", "offset": 0 }]
    }
  ]
}
JSON
python3 -m json.tool "$ziel/manifest.json" > /dev/null
