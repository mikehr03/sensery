# Third-party notices

What Sensery takes from other projects and under which license. The full texts are in [`licenses/`](licenses/).
Sensery's own source stays under the [MIT license](LICENSE), the enclosure under
[CC BY-NC-SA 4.0](gehaeuse/LICENSE).

## What the ready-made firmware contains

The `.bin` file in a release and in the web flasher is not only this source. It also contains the C++ runtime of
ESPHome, which is licensed under the **GPL-3.0**. The `.bin` as a whole is therefore distributed under the GPL-3.0.

| Component | Version | License |
|---|---|---|
| [ESPHome](https://github.com/esphome/esphome) | 2026.12.2 | [GPL-3.0 (C++ runtime), MIT (the rest)](licenses/ESPHome.txt) |
| [ESP-IDF](https://github.com/espressif/esp-idf), including the Bluetooth host Bluedroid | 6.1.1 | [Apache-2.0](licenses/Apache-2.0.txt), [further parts](licenses/ESP-IDF-COPYRIGHT.rst.txt) |
| Wi-Fi, PHY and Bluetooth controller libraries from Espressif, precompiled | with ESP-IDF | [Apache-2.0](licenses/Apache-2.0.txt) |
| FreeRTOS kernel | 10.5.1 | [MIT](licenses/FreeRTOS.txt) |
| lwIP | 2.2.0 | [BSD-3-Clause](licenses/lwIP.txt) |
| Mbed TLS | 4.1.1 | [Apache-2.0](licenses/mbedTLS.txt) (chosen from Apache-2.0 or GPL-2.0-or-later) |
| wpa_supplicant | with ESP-IDF | [BSD-3-Clause](licenses/wpa_supplicant.txt) |
| TinyCrypt | with ESP-IDF | [BSD-3-Clause](licenses/tinycrypt.txt) |
| http_parser | with ESP-IDF | [MIT](licenses/http_parser.txt) |
| Picolibc | with the compiler | [BSD and similar](licenses/picolibc.txt) |
| libgcc, libstdc++ | with the compiler | [GPL-3.0](licenses/ESPHome.txt) with the [GCC Runtime Library Exception](licenses/GCC-RUNTIME-EXCEPTION.txt) |
| [ArduinoJson](https://github.com/bblanchon/ArduinoJson) | 7.4.3 | [MIT](licenses/ArduinoJson.txt) |
| [Gas Index Algorithm](https://github.com/Sensirion/arduino-gas-index-algorithm) by Sensirion | 3.2.1 | [BSD-3-Clause](licenses/gas-index-algorithm.txt) |
| [mDNS](https://github.com/espressif/esp-protocols) | 1.16.1 | [Apache-2.0](licenses/Apache-2.0.txt) |
| [multipart-parser](https://github.com/zorxx/multipart-parser) | 1.0.1 | [MIT](licenses/multipart-parser.txt) |
| [noise-c](https://github.com/esphome/noise-c) | 0.1.31 | [MIT](licenses/noise-c.txt) |
| [libsodium](https://github.com/jedisct1/libsodium) | 1.10021.12 (ESPHome package) | [ISC](licenses/libsodium.txt) |

Espressif does not publish the source of its precompiled libraries.

CI compares this list with every firmware it builds, see [`tests/check_lizenzen.py`](tests/check_lizenzen.py).

## Source of the ready-made firmware

The source of each release is in this repository under the tag of the same version, for example
[`v1.0.0`](https://github.com/mikehr03/sensery/tree/v1.0.0): `firmware/sensery.factory.yaml` and
`firmware/sensery.yaml`. To build it, install ESPHome in the version listed above, create `firmware/secrets.yaml` with a
`sensery_api_key` and run `esphome -s version <version> compile firmware/sensery.factory.yaml`. ESPHome fetches the
components above in the versions listed. The steps of the release build are in
[`.github/workflows/build.yml`](.github/workflows/build.yml). The device accepts your own build over USB.

## Web pages

- Icons in the web interface: [Material Design Icons](https://pictogrammers.com/library/mdi/),
  [Apache-2.0](licenses/Apache-2.0.txt).
- The web flasher ships [ESP Web Tools](https://github.com/esphome/esp-web-tools) 10.5.2,
  [Apache-2.0](licenses/Apache-2.0.txt). Its files also contain [Lit](https://github.com/lit/lit)
  ([BSD-3-Clause](licenses/Lit.txt)), [pako](https://github.com/nodeca/pako) ([MIT](licenses/pako.txt)) and,
  under Apache-2.0, esptool-js, Material Web and the Improv Wi-Fi SDK.
