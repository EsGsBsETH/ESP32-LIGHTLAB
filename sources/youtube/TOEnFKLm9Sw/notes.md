# How To Install WLED on an ESP32 Board and Connect / Control Addressable LEDs

Source: https://www.youtube.com/watch?v=TOEnFKLm9Sw · Channel: Chris Maher · Uploaded: 2022-04-14 · Retrieved: 2026-12-19
Language: English · Captions: auto-generated (en-orig) · Duration: 00:09:21

**Status: REVIEWED BY CLAUDE (transcript + sampled frames), 2026-12-19. Not verified against datasheets.**
Short and mostly app-focused. Earlier version of the same channel's beginner guide (`../exAWzMfmwQ8/notes.md`). Automatic candidate list: `notes.auto.md`.

## Summary

Flashes WLED onto an ESP32 dev board via install.wled.me. Solders three wires (5 V, data, GND) to the board, and wires the ESP32 and the start of a WS2812 strip in parallel to a 5 V supply with Wago connectors. Shows it with a "big" enclosed switching PSU (screw terminals) and a "medium" barrel-jack supply. Then covers basic WLED app control: brightness limiter, LED type, count, colour order, effects and segments.

## Hardware observed

| Item | Status | Evidence | Timestamp |
|---|---|---|---|
| ESP32 dev board, micro-USB, three wires soldered | PROBABLE family; exact board UNKNOWN (Amazon link in description) | speech + frame `00-01-52.jpg` | [00:01:46](https://www.youtube.com/watch?v=TOEnFKLm9Sw&t=106s) |
| WS2812 strips, 360 LEDs total (shown as 12 vertical bars) | PROBABLE (WS281x type selected) | speech + frame `00-05-50.jpg` | [00:05:30](https://www.youtube.com/watch?v=TOEnFKLm9Sw&t=330s) |
| "Big" PSU: enclosed metal switching supply with screw terminals; description lists a separate "wall plug" for it | UNKNOWN model | frames `00-01-52.jpg`, `00-03-59.jpg` | [00:01:27](https://www.youtube.com/watch?v=TOEnFKLm9Sw&t=87s), [00:02:30](https://www.youtube.com/watch?v=TOEnFKLm9Sw&t=150s) |
| "Medium" PSU with barrel-jack-to-screw-terminal adapter | UNKNOWN model | frame `00-02-52.jpg` | [00:02:45](https://www.youtube.com/watch?v=TOEnFKLm9Sw&t=165s) |
| Wago lever connectors, 18 AWG silicone wire (description) | UNKNOWN models | speech + description | [00:03:11](https://www.youtube.com/watch?v=TOEnFKLm9Sw&t=191s) |

## Electrical claims (all UNVERIFIED)

| Claim | Timestamp | Verify against | Status |
|---|---|---|---|
| Some ESP32 boards need BOOT held while flashing | [00:00:45](https://www.youtube.com/watch?v=TOEnFKLm9Sw&t=45s) | board docs | UNVERIFIED |
| Brightness limiter "generally on, 2000 mA" | [00:05:42](https://www.youtube.com/watch?v=TOEnFKLm9Sw&t=342s) | PSU/wire ratings | UNVERIFIED (firmware cap) |
| WLED config screen shows LED voltage "5V default (55mA)" per LED, WS281x, GRB, length 360, **GPIO 2** | frame `00-05-50.jpg` (≈[00:05:50](https://www.youtube.com/watch?v=TOEnFKLm9Sw&t=350s)) | WS2812 datasheet, GPIO constraints | UNVERIFIED |
| Wrong colours → change the colour order (GRB etc.) | [00:06:00](https://www.youtube.com/watch?v=TOEnFKLm9Sw&t=360s) | — | standard WLED setting |

## Wiring / circuit details

- Colour code: red = power, green = data, black = ground ([00:01:33](https://www.youtube.com/watch?v=TOEnFKLm9Sw&t=93s)).
- PSU +5 V → Wago → strip red **and** ESP32 5 V wire. PSU − → Wago → strip black and ESP32 GND. Data: ESP32 → strip green through a 2-way Wago ([00:03:11](https://www.youtube.com/watch?v=TOEnFKLm9Sw&t=191s)–[00:03:59](https://www.youtube.com/watch?v=TOEnFKLm9Sw&t=239s)).
- The strip is fed at one end only. No fuse, level shifter, resistor or capacitor is used or mentioned.
- Which ESP32 pin carries data isn't said aloud. The WLED settings frame shows GPIO 2.

## Firmware / libraries used

- WLED web installer, WLED app (discovery, LED preferences, palettes, effects, segments) ([00:00:00](https://www.youtube.com/watch?v=TOEnFKLm9Sw&t=0s), [00:05:00](https://www.youtube.com/watch?v=TOEnFKLm9Sw&t=300s)–[00:08:30](https://www.youtube.com/watch?v=TOEnFKLm9Sw&t=510s)).

## Safety concerns noticed

- The "big" PSU is an open-frame/enclosed switching supply with screw terminals. Its mains side would be wired by the user (separate "wall plug" in description). **Mains wiring is out of scope (rule 6)** and the video doesn't cover it safely.
- No fuse between a large PSU and the strip or ESP32.
- GPIO 2 for data (strapping pin on ESP32; check against constraint table).
- 3.3 V data to 5 V WS2812 without level shifting (check V_IH in datasheet).

## Uncertain or unknown items

- Exact PSU ratings (V/A) not stated in the transcript.
- Board model and which pins the wires are soldered to (only GPIO 2 inferred from the settings frame).

## Relevance to ESP32-LIGHTLAB

- Minimal reference topology: shared 5 V supply feeding strip and ESP32 in parallel, common ground.
- Same shortcuts as the channel's later guide. Useful mainly as a counter-example for the safety review.
