# ESP32 Projekt: Schöne LED-Streifen Lichteffekte, ganz einfach mit WLED erstellen

Source: https://www.youtube.com/watch?v=ulNlJqxUN0s · Channel: Prilchen · Uploaded: 2022-04-02 · Retrieved: 2026-12-19
Language: German · Captions: auto-generated (de-orig), poor quality (many misheard words) · Duration: 00:16:30
Companion page (not yet fetched): https://prilchen.de/schoene-lichteffekte-mit-wled/

**Status: REVIEWED BY CLAUDE (transcript), 2026-12-19. Frames not yet inspected. Not verified against datasheets.**
Automatic candidate list: `notes.auto.md`.

## Summary

Introduction to WLED on an ESP32 with a small WS2812B ("NeoPixel") strip/ring of 45 LEDs. Covers LED form factors (strips, rings, matrices), PSU sizing by a per-LED current rule plus 20 % margin, flashing via the WLED web installer, wiring (5 V to the ESP32 VIN pin, data on GPIO 2, PSU joined at the same point through a USB breakout cable), WLED LED preferences (LED count, type, data pin, PSU current limit), Alexa voice control, and a demo of effects.

## Hardware observed

| Item | Status | Evidence | Timestamp |
|---|---|---|---|
| WS2812B addressable LEDs, 45 pcs (strip/ring) | PROBABLE (family stated) | speech | [00:01:02](https://www.youtube.com/watch?v=ulNlJqxUN0s&t=62s), [00:03:03](https://www.youtube.com/watch?v=ulNlJqxUN0s&t=183s) |
| ESP32 dev board (pin labelled D2) | PROBABLE family; board UNKNOWN | speech | [00:08:45](https://www.youtube.com/watch?v=ulNlJqxUN0s&t=525s) |
| 5 V power supply with USB output, connected via a USB cable with separated wires | UNKNOWN model | speech | [00:09:32](https://www.youtube.com/watch?v=ulNlJqxUN0s&t=572s) |
| Mentions rings, half/quarter rings, matrices as other form factors | — | speech | [00:01:02](https://www.youtube.com/watch?v=ulNlJqxUN0s&t=62s) |

## Electrical claims (all UNVERIFIED)

| Claim | Timestamp | Verify against | Status |
|---|---|---|---|
| Some PSUs deliver less than printed on them (he tested under load) | [00:02:43](https://www.youtube.com/watch?v=ulNlJqxUN0s&t=163s) | — | anecdote |
| Sizing rule: 0.06 A per LED × LED count, plus 20 % margin | [00:03:15](https://www.youtube.com/watch?v=ulNlJqxUN0s&t=195s), [00:03:30](https://www.youtube.com/watch?v=ulNlJqxUN0s&t=210s) | WS2812B datasheet (per-channel current) | UNVERIFIED rule of thumb (CLAUDE.md: don't use forum rules of thumb) |
| WLED shows a suggested PSU current; captions say "3 A for 540 LEDs", which is probably misheard (only 45 LEDs connected) | [00:12:11](https://www.youtube.com/watch?v=ulNlJqxUN0s&t=731s) | — | UNVERIFIED, likely caption error |
| Arduino IDE installation is discouraged by the WLED site | [00:05:30](https://www.youtube.com/watch?v=ulNlJqxUN0s&t=330s) | WLED docs | UNVERIFIED |

## Wiring / circuit details

- LED GND (black) → ESP32 GND; LED 5 V → ESP32 **VIN**. The PSU's 5 V/GND (from a USB cable with separated wires; data wires unused) are joined at the same point ([00:08:45](https://www.youtube.com/watch?v=ulNlJqxUN0s&t=525s)–[00:09:32](https://www.youtube.com/watch?v=ulNlJqxUN0s&t=572s)).
- LED data → **GPIO 2** (board pin "D2") ([00:09:02](https://www.youtube.com/watch?v=ulNlJqxUN0s&t=542s), [00:11:30](https://www.youtube.com/watch?v=ulNlJqxUN0s&t=690s)).
- No fuse, level shifter, resistor or capacitor is mentioned.

## Firmware / libraries used

- WLED via web installer (alternatives mentioned: VS Code/PlatformIO, Espressif esptool) ([00:05:00](https://www.youtube.com/watch?v=ulNlJqxUN0s&t=300s)–[00:07:00](https://www.youtube.com/watch?v=ulNlJqxUN0s&t=420s)). LED preferences: count 45 (default 30), type WS281x, GPIO 2, PSU current limit ([00:11:10](https://www.youtube.com/watch?v=ulNlJqxUN0s&t=670s)–[00:12:30](https://www.youtube.com/watch?v=ulNlJqxUN0s&t=750s)). Alexa integration ([00:13:28](https://www.youtube.com/watch?v=ulNlJqxUN0s&t=808s)).

## Safety concerns noticed

- LED supply current flows through the ESP32 board's VIN node. Acceptable only for small counts.
- GPIO 2 (strapping pin) as data pin, same as the Chris Maher videos.
- The per-LED rule of thumb is not a datasheet value.

## Uncertain or unknown items

- Caption quality is low. Numbers (e.g. "540 LEDs", "3 A") need checking against the video or companion page.
- PSU model and rating.

## Relevance to ESP32-LIGHTLAB

- Low. A small-scale WLED intro, useful for the web-installer workflow and the WLED PSU current-limit setting. Its wiring is not suitable as a reference for a larger installation.
