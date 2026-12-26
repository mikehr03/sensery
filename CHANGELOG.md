# Changelog

All notable changes to Sensery.

## Unreleased

- **Third-party notices** with all components of the ready-made firmware, their licenses and where to get the source. The ready-made firmware as a whole is licensed under the GPL-3.0 because it contains ESPHome. Sensery's own source stays MIT.

## 1.0.0 – First public version

- **Firmware** for the ESP32-C3 with ESPHome: CO₂, VOC, NOx, temperature, humidity, brightness and presence radar, with an air quality score from 0 to 100.
- **LED traffic light** with day and night brightness, night mode, presence coupling and blink codes for errors.
- **Calibration** of temperature, humidity, CO₂ and brightness from Home Assistant or the web page.
- **External sensors** from Home Assistant through a blueprint.
- **Installation in the browser** with the web flasher, or with a ready-made file through ESPHome Web. The configuration for the ESPHome Builder is included as well.
- **Guided setup** in the device's own hotspot: sensor check, Wi-Fi, web password, with or without Home Assistant.
- **Web interface** in English and German, with login: readings with trend, live radar, zone drawing, calibration and settings. Works without Home Assistant and without internet.
- **Bluetooth proxy** for Home Assistant, off by default.
- **Enclosure** in four printed parts, held by six M3 screws.
