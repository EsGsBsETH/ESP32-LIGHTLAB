# How to Set Up And Control Addressable LEDs – The ULTIMATE WLED Beginners Guide!

Source: https://www.youtube.com/watch?v=exAWzMfmwQ8 · Channel: Chris Maher · Uploaded: 2023-12-29 · Retrieved: 2026-12-19
Language: English · Captions: auto-generated (en-orig) · Duration: 00:13:33

**Status: REVIEWED BY CLAUDE (transcript, sampled frames), 2026-12-19. Not verified against datasheets.**
Values below are the presenter's statements. None may be used in a design. Contains a sponsor segment ([00:04:38](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=278s)–[00:05:28](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=328s)), ignored. The description has many affiliate links, mostly unrelated shopping links. Automatic candidate list: `notes.auto.md`.

## Summary

A beginner walkthrough. It flashes WLED onto an ESP32 dev board with the web installer, connects a 5 m, 60 LED/m WS2812B strip (300 LEDs) with jumper wires (VIN / GND / D2), and configures WLED in access-point mode. It then shows three power options with increasing WLED current-limiter settings: USB through the ESP32 (1000 mA), a 5 V 10 A brick through a barrel-jack screw adapter (4000 mA), and the brick wired to the strip's injection leads with Wago connectors (7000 mA). It ends with diffuser channels and the argument for 60 LEDs/m.

## Hardware observed

| Item | Status | Evidence | Timestamp |
|---|---|---|---|
| ESP32 dev board with CP2102 USB-UART, micro-USB | PROBABLE (USB chip named; board model not named) | speech | [00:00:21](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=21s), [00:01:35](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=95s) |
| WS2812B strip, 5 m, 60 LEDs/m, IP30, BTF-LIGHTING (300 LEDs) | PROBABLE (family, density and brand stated) | speech | [00:02:43](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=163s), [00:06:06](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=366s) |
| SK6812 (RGBW) strips, discussed as alternative | PROBABLE (family) | speech | [00:02:43](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=163s) |
| 5 V 10 A power brick with barrel-to-screw-terminal adapter | UNKNOWN model | speech | [00:09:13](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=553s) |
| Micro-USB wall charger | UNKNOWN | speech | [00:00:00](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=0s) |
| Breadboard jumper wires, JST strip connector, Wago connectors | UNKNOWN | speech | [00:05:30](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=330s), [00:06:28](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=388s), [00:10:00](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=600s) |
| Aluminium diffuser channels (straight + corner) | UNKNOWN | speech | [00:11:30](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=690s) |
| Plug-and-play WLED controllers in description (Gledopto, MAGWLED, "Domestic Automation") | leads only | description | — |

## Electrical claims (all UNVERIFIED)

| Claim | Timestamp | Verify against | Status |
|---|---|---|---|
| SK6812 differs from WS2812B by a separate white LED (better white) | [00:02:54](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=174s) | datasheets | UNVERIFIED |
| IP30 not water resistant; IP65 silicone coated; IP67 fully enclosed | [00:03:57](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=237s) | IEC 60529 / listing | UNVERIFIED |
| Strip 5 V wired to ESP32 **VIN**, data to **D2** (GPIO 2), GND to GND | [00:05:52](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=352s), [00:06:06](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=366s), [00:07:55](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=475s) | ESP32 GPIO constraints | UNVERIFIED; see safety |
| Default AP password "wled1234" | [00:07:13](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=433s) | WLED docs | UNVERIFIED |
| Board "not designed to handle a lot of current": set limiter ≤ 1000 mA when powered via micro-USB | [00:07:31](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=451s) | board schematic, USB/regulator ratings | UNVERIFIED |
| Barrel-plug screw adapters "generally rated around 5 A" → limiter 4000 mA | [00:09:34](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=574s) | adapter rating | UNVERIFIED |
| With the 10 A brick on the injection leads he uses 7000 mA "and never had issues" | [00:10:27](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=627s) | PSU + wire ratings | UNVERIFIED (anecdote) |
| 30 LEDs/m too sparse to diffuse; ≥100/m "requires too much power"; 60/m sweet spot | [00:11:10](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=670s) | — | opinion |

## Wiring / circuit details

- Test setup: ESP32 VIN → strip red (+5 V), GND → white, D2 → green (data), through the strip's JST connector. Powered from the board's micro-USB ([00:05:52](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=352s)–[00:07:00](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=420s)).
- Power option 2: strip injection leads (red/white) into a barrel-jack screw adapter on a 5 V 10 A brick. The strip data/GND still come from the ESP32 via the JST connector ([00:09:00](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=540s)–[00:09:37](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=577s)).
- Power option 3: barrel plug cut off, brick leads joined to the strip injection leads with Wago connectors ([00:10:00](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=600s)).
- No level shifter, no series resistor, no capacitor and no fuse are used or mentioned.

## Firmware / libraries used

- WLED via install.wled.me web installer, CP210x driver if the board isn't detected ([00:01:00](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=60s)–[00:02:00](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=120s)). WLED app for discovery and control ([00:08:30](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=510s)). The brightness/current limiter is set in LED Preferences ([00:07:31](https://www.youtube.com/watch?v=exAWzMfmwQ8&t=451s)).

## Safety concerns noticed

- **Strip current through the ESP32 board's VIN pin and USB port.** The only protection is WLED's software current limiter (1000 mA). The board's actual current path rating is unknown. This depends on firmware, which our rules forbid as a design basis.
- **GPIO 2 as the data pin.** On ESP32 modules GPIO 2 is generally a strapping pin and often drives the on-board LED. To be checked against our GPIO constraint table before we copy it.
- No fuse anywhere, even with a 10 A supply and 7 A limiter setting. Connector/wire ratings are "generally" estimates.
- 3.3 V data into 5 V WS2812B without a level shifter. It often works, but logic-threshold compatibility must be checked against the WS2812B datasheet.

## Uncertain or unknown items

- Exact ESP32 board, PSU brick and diffuser products.
- Whether the frames show any wiring detail beyond the narration (40 frames extracted; not all inspected).

## Relevance to ESP32-LIGHTLAB

- Clear beginner flow for WLED flashing and configuration (relevant if F-02 = WLED).
- Shows common shortcuts (USB power through the board, GPIO 2, no fuse, no level shifter, software current limiting) that our design and safety review must explicitly reject or justify.
- 60 LEDs/m + diffuser channel argument is input for B/C requirements (density, look).
