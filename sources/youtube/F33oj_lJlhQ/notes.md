# Alles um WLED – GÜNSTIGE Smart-Home Beleuchtung SELBST bauen

Source: https://www.youtube.com/watch?v=F33oj_lJlhQ · Channel: simon42 · Uploaded: 2025-03-19 · Retrieved: 2026-12-19
Language: German · Captions: auto-generated (de-orig) · Duration: 00:27:18
Companion blog post with parts list (not yet fetched): https://www.simon42.com/wled-tutorial/

**Status: REVIEWED BY CLAUDE (transcript + frames), 2026-12-19. Not verified against datasheets.**
Values below are the presenter's statements or on-screen calculator output. None may be used in a design until checked against a datasheet. Automatic candidate list: `notes.auto.md`.
Contains a sponsored segment (camera advert, [00:12:19](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=739s)–[00:13:53](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=833s)), ignored here.

## Summary

Home-Assistant-focused build of one room's ambient lighting: a 12 V WS2815 RGB strip (5 m, 30 LEDs/m, 150 LEDs) driven by an ESP32 running WLED, powered by a 12 V "LED Driver" mains PSU, with a 12→5 V converter for the ESP32, a common ground, and a 5 V relay module that disconnects the strip's 12 V when off to remove standby consumption. Covers strip-type comparison, cable sizing with the online WLED calculator, flashing WLED via the web installer, wiring, relay configuration and Home Assistant integration (presets, playlists, segments).

## Hardware observed

| Item | Status | Evidence | Timestamp |
|---|---|---|---|
| WS2815 12 V RGB addressable strip, 5 m, 30 LEDs/m (150 LEDs), IP30 | PROBABLE (IC family + density stated; seller/model not shown) | speech + comparison table frame `00-04-03.jpg` | [00:03:59](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=239s), [00:09:39](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=579s), [00:19:30](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=1170s) |
| ESP32 dev board (yellow pin headers in frame) | PROBABLE family; exact board UNKNOWN | speech + frames `00-15-46.jpg`, `00-18-52.jpg` | [00:06:52](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=412s) |
| 12 V mains "LED Driver" PSU (white case, blue terminal covers; brand partly visible) | UNKNOWN model (bought on Amazon per speech) | frames `00-15-46.jpg` | [00:06:28](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=388s), [00:15:35](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=935s) |
| 12 V → 5 V converter (small black inline module) | UNKNOWN model | frame `00-15-46.jpg` | [00:15:35](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=935s) |
| 1-channel 5 V relay module (red board, blue relay) | UNKNOWN model | frame `00-19-54.jpg` | [00:19:47](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=1187s) |
| Wago lever connectors; strip pigtail/connector cables | UNKNOWN | frames | [00:16:00](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=960s) |

## Electrical claims (all UNVERIFIED)

| Claim | Timestamp | Verify against | Status |
|---|---|---|---|
| WS2815 runs at 12 V, has a backup data channel (a failed pixel does not break the chain), tolerant of voltage drop | [00:03:59](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=239s), [00:04:19](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=259s) | WS2815 datasheet | UNVERIFIED |
| SK9822 (5 V) needs power injection about every 2.5 m | [00:04:44](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=284s) | SK9822 datasheet + calc | UNVERIFIED |
| WS2815 drawback: very high standby consumption; mitigate with a relay | [00:05:19](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=319s) | datasheet quiescent current | UNVERIFIED |
| WS2815 is RGB only: no true neutral white | [00:05:28](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=328s) | product listing | UNVERIFIED |
| Cheap AliExpress PSUs he tested all had high-frequency coil whine; recommends buying the PSU elsewhere | [00:06:28](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=388s) | — | anecdote |
| ESP32 preferred over ESP8266 (Wi-Fi compatibility, performance, similar price) | [00:07:20](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=440s) | — | opinion |
| WLED online calculator (estimate, not measured), inputs: WS2815 12 V, RGB white, 300 LEDs, 100 % brightness, 100 cm feed, 25 °C, 900 mV max drop, in conduit → **47.20 W (3.93 A on screen), min. 0.5 mm² (AWG 20), 5 A fuse, drop 0.437 V, 1 feed point, standby 7.000 W** | [00:08:38](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=518s)–[00:11:07](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=667s), frame `00-10-18.jpg` | electrical-design CALC blocks with datasheet values | UNVERIFIED (third-party estimate) |
| A fuse should be added so the cable cannot overheat | [00:10:40](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=640s) | electrical-design | UNVERIFIED (consistent with our rules) |
| Without a common ground the strip shows artefacts / wrong colours | [00:16:59](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=1019s) | — | UNVERIFIED |
| Data must flow in the direction of the arrows printed on the strip | [00:17:47](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=1067s) | strip marking | UNVERIFIED (standard for addressable strips) |
| Strip wires: usually red = 12 V, black = GND; blue and green = data and backup data | [00:17:47](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=1067s), [00:18:34](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=1114s) | product listing | UNVERIFIED; colours vary |
| ESP32 can alternatively be powered by a 230 V → 5 V module | [00:15:48](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=948s) | — | mains: out of scope (rule 6) |

## Wiring / circuit details (as narrated)

- PSU 230 V input (shown de-energised) → 12 V output into Wago (+12 V rail, common GND) ([00:16:00](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=960s)).
- 12→5 V converter IN from 12 V rail; OUT+ → 5 V Wago → ESP32 5 V pin; OUT− → common GND. Polarity checked by powering up and seeing if WLED is reachable before connecting the negative ([00:16:30](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=990s)–[00:17:30](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=1050s)).
- Strip: +12 V and GND to the rails; **data (DI) and backup data (BI) wires joined together** in one Wago and connected to **GPIO 16** ([00:18:34](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=1114s)–[00:18:42](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=1122s)).
- No level shifter is used (3.3 V data straight to the WS2815). Not discussed in the video.
- WLED LED Preferences: output pin GPIO 16, LED count 150, PSU current limit set ([00:19:00](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=1140s)–[00:19:30](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=1170s)).
- Relay module: VCC 5 V, GND common, IN → **GPIO 17**; COM ← +12 V rail, NO → strip +12 V. Configure the relay pin in WLED and use "invert" if it switches the wrong way round ([00:19:47](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=1187s)–[00:21:00](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=1260s)).

## Firmware / libraries used

- WLED, installed with the browser web installer (Chrome; USB-serial driver may be needed; hold BOOT if flashing stalls) ([00:14:00](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=840s)–[00:14:30](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=870s)).
- Home Assistant WLED integration: auto-discovered; presets, playlists, segments, firmware updates from HA ([00:21:56](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=1316s)–[00:26:30](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=1590s)). Matches `sources/web/home-assistant-wled-integration.md`.

## Safety concerns noticed

- Presenter repeatedly says he is not an electrician and that only electricians should do this ([00:08:00](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=480s), [00:14:56](https://www.youtube.com/watch?v=F33oj_lJlhQ&t=896s)). The 230 V side of the PSU is out of scope for Claude-designed circuits.
- 3.3 V data into a 12 V WS2815 with no level shifter. Logic-threshold compatibility must be checked against the WS2815 datasheet before copying.
- Joining DI and BI at the first pixel follows a common practice but must be checked against the datasheet application circuit.
- The relay switches only the +12 V line. The strip's data line stays connected to a powered ESP32 while the strip is unpowered. Check the datasheet on whether the data input tolerates a signal while VDD is 0 V.

## Uncertain or unknown items

- Exact models: PSU ("LED Driver"), 12→5 V converter, relay module, ESP32 board, strip seller.
- The PSU current limit value entered in WLED (not legible in transcript).
- Blog post parts list not yet fetched (would give exact product links).

## Relevance to ESP32-LIGHTLAB

- The closest match to a home installation with Home Assistant (F-01, F-05). It shows the ESP32 + WLED + 12 V strip topology and a relay to remove standby power, which is a requirement to discuss (new question).
- WLED calculator figures are useful cross-checks for our own CALC blocks, but they are third-party estimates.
- Highlights a design question for the hardware-engineer: level shifter or not for WS2815 at 3.3 V.
