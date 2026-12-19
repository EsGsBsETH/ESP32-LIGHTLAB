# How To Control LED Strip In Home Assistant Using WLED | WS2812B LED | ESP32 & D1 Mini

Source: https://www.youtube.com/watch?v=eFPBkX-jPag · Channel: Smart Home Circle · Uploaded: 2023-10-12 · Retrieved: 2026-12-19
Language: English · Captions: auto-generated (en-orig) · Duration: 00:12:13
Companion article (not yet fetched): https://smarthomecircle.com/how-to-connect-led-strip-with-home-assistant-using-wled

**Status: REVIEWED BY CLAUDE (transcript), 2026-12-19. Frames not yet inspected. Not verified against datasheets.**
Automatic candidate list: `notes.auto.md`.

## Summary

A small-scale demo: a 1 m, 30 LED WS2812B strip (later 2 × 30 = 60 LEDs) driven by a D1 mini (ESP8266) running WLED, with an ESP32 dev-board wiring variant shown as a diagram. Flashing via install.wled.me, Wi-Fi setup, the WLED UI, and adding the device to Home Assistant (auto-discovery or IP), where it appears with 24 entities. Ends with the presenter's vertical aluminium-profile lamp.

## Hardware observed

| Item | Status | Evidence | Timestamp |
|---|---|---|---|
| WS2812B strip, 1 m, 30 LEDs/m (later a second 30 LED piece added) | PROBABLE (stated; description links a "COB WS2812B 5mm" strip, which may be a different product) | speech | [00:01:06](https://www.youtube.com/watch?v=eFPBkX-jPag&t=66s), [00:10:04](https://www.youtube.com/watch?v=eFPBkX-jPag&t=604s) |
| D1 mini (ESP8266) | PROBABLE (board family stated) | speech | [00:01:30](https://www.youtube.com/watch?v=eFPBkX-jPag&t=90s) |
| ESP32 dev board (micro-USB, pin labelled RX2) | PROBABLE family; exact board UNKNOWN | speech (diagram) | [00:02:25](https://www.youtube.com/watch?v=eFPBkX-jPag&t=145s) |
| Aluminium LED profile on a vertical stand | UNKNOWN | speech | [00:11:15](https://www.youtube.com/watch?v=eFPBkX-jPag&t=675s) |

## Electrical claims (all UNVERIFIED)

| Claim | Timestamp | Verify against | Status |
|---|---|---|---|
| WLED supports WS2812B, WS2811, SK6812 | [00:00:44](https://www.youtube.com/watch?v=eFPBkX-jPag&t=44s) | WLED docs | UNVERIFIED (incomplete list) |
| Signal direction arrow on the strip: connect controller at the DIN end | [00:01:20](https://www.youtube.com/watch?v=eFPBkX-jPag&t=80s) | strip marking | UNVERIFIED (standard) |
| D1 mini: 5V → strip 5V, GND → GND, **D4** → DIN | [00:02:00](https://www.youtube.com/watch?v=eFPBkX-jPag&t=120s) | D1 mini pinout (D4 = GPIO2 on ESP8266) | UNVERIFIED |
| ESP32: strip 5 V to **VIN** (board powered by micro-USB), GND → GND, DIN → **RX2** pin | [00:02:25](https://www.youtube.com/watch?v=eFPBkX-jPag&t=145s), [00:02:53](https://www.youtube.com/watch?v=eFPBkX-jPag&t=173s) | DevKit pinout (RX2 is commonly GPIO16) | UNVERIFIED |
| Some D1 minis need D3 tied to GND to enter flashing mode | [00:04:07](https://www.youtube.com/watch?v=eFPBkX-jPag&t=247s) | board docs | UNVERIFIED |
| Home Assistant creates 24 entities for the device | [00:07:34](https://www.youtube.com/watch?v=eFPBkX-jPag&t=454s) | HA integration docs | UNVERIFIED (depends on versions) |

## Wiring / circuit details

- Both variants power the strip from the dev board's 5 V/VIN pin, i.e. from USB. Fine for 30–60 LEDs at low brightness. No separate PSU, fuse, level shifter, resistor or capacitor.
- The wiring diagram for both boards is in the companion article (not fetched).

## Firmware / libraries used

- WLED (web installer), WLED UI, Home Assistant WLED integration ("Add to Home Assistant" button or Integrations → WLED, by IP) ([00:03:00](https://www.youtube.com/watch?v=eFPBkX-jPag&t=180s)–[00:07:34](https://www.youtube.com/watch?v=eFPBkX-jPag&t=454s)).

## Safety concerns noticed

- LED power drawn through the dev board's USB/VIN path. Only acceptable for very small LED counts with a firmware current limit, which isn't mentioned here.
- 3.3 V data straight into a 5 V WS2812B (check V_IH).

## Uncertain or unknown items

- Exact boards and strip product; whether the strip is COB (description) or standard 5050 (speech).

## Relevance to ESP32-LIGHTLAB

- Home Assistant integration path (F-05): auto-discovery and the light entity with effects.
- Pin choices to cross-check: RX2 (likely GPIO 16) on ESP32 is the same GPIO used in the simon42 build. Better than GPIO 2 (see `../exAWzMfmwQ8/notes.md`), to be confirmed against our constraint table.
