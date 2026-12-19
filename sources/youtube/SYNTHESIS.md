# Tutorial synthesis: 7 reference videos

Reviewed: 2026-12-19 by Claude, from transcripts (auto-captions) and sampled frames.
Per-video notes: `<video_id>/notes.md`. Everything here is **secondary-source
evidence**. Nothing is verified against datasheets, and nothing is a design decision.

| Video | Channel | Lang | Focus | Relevance |
|---|---|---|---|---|
| [6AtTGjd1bj4](6AtTGjd1bj4/notes.md) | Dies & Das | de | 12/24 V strips: ready-made controller vs DIY (buck + level shifter) | **High** (power topology) |
| [F33oj_lJlhQ](F33oj_lJlhQ/notes.md) | simon42 | de | WS2815 12 V, ESP32, relay for standby, Home Assistant | **High** (closest to a home install) |
| [-pgU5KXqh7w](-pgU5KXqh7w/notes.md) | ResinChem Tech | en | Home Assistant integration, segments, JSON API | **High** (software/HA) |
| [exAWzMfmwQ8](exAWzMfmwQ8/notes.md) | Chris Maher | en | Beginner WLED, WS2812B 5 V, three power options | Medium (workflow; counter-example for wiring) |
| [eFPBkX-jPag](eFPBkX-jPag/notes.md) | Smart Home Circle | en | Small WS2812B + D1 mini/ESP32, HA integration | Medium |
| [TOEnFKLm9Sw](TOEnFKLm9Sw/notes.md) | Chris Maher | en | WLED install, shared 5 V PSU | Low |
| [ulNlJqxUN0s](ulNlJqxUN0s/notes.md) | Prilchen | de | Small WLED intro, 45 LEDs | Low |

## What all seven have in common

- **Firmware: WLED** on an ESP32 (or ESP8266/D1 mini), flashed with the
  install.wled.me web installer. None write custom firmware. This bears directly on
  requirement F-02.
- **LEDs: single-wire addressable strips** (WS2812B 5 V, WS2811 12/24 V COB,
  WS2815 12 V; SK6812 RGBW mentioned). No analog strips, no HUB75 panels.
- **Common ground** between LED supply and controller (stated explicitly in
  6AtTGjd1bj4 and F33oj_lJlhQ).

## Two architectures shown

1. **5 V, small/medium:** strip and ESP32 on one 5 V supply. Often the strip is
   powered *through the dev board's VIN/USB*, relying on WLED's software current
   limiter (exAWzMfmwQ8, TOEnFKLm9Sw, ulNlJqxUN0s, eFPBkX-jPag).
2. **12/24 V, larger/long runs:** strip on 12/24 V from the PSU, a DC-DC buck
   converter making 5 V for the ESP32, optional level shifter on the data line,
   optional relay to cut strip power when off (6AtTGjd1bj4, F33oj_lJlhQ). A
   ready-made WLED controller integrating these is shown as an alternative
   (6AtTGjd1bj4).

## Practices our design rules must not copy uncritically

| Practice seen | Where | Why it needs checking |
|---|---|---|
| Strip current through ESP32 VIN/USB, protected only by WLED's software limiter | exAWzMfmwQ8, ulNlJqxUN0s, eFPBkX-jPag | A firmware cap can't be the design basis (electrical-design skill) |
| **GPIO 2** as LED data pin | exAWzMfmwQ8, TOEnFKLm9Sw (frame), ulNlJqxUN0s | Likely a strapping pin on ESP32. Check against the module datasheet |
| No fuse anywhere, even with 10 A supplies | most | Every branch needs overcurrent protection or a written reason |
| 3.3 V data straight into 5 V/12 V strips without level shifting | most | Check V_IH in each LED IC datasheet |
| Datasheet LED currents "are not correct", sizing from measurement or rules of thumb (0.06 A/LED) | 6AtTGjd1bj4, ulNlJqxUN0s | We design to datasheet worst case |
| User-wired mains terminals on enclosed PSUs | TOEnFKLm9Sw, F33oj_lJlhQ | Out of scope (CLAUDE.md rule 6) |

## Recurring design inputs worth verifying (for knowledge/ and design/)

- **Data pin:** GPIO 16 (simon42, Smart Home Circle "RX2") vs GPIO 2 (Chris Maher,
  Prilchen). To check: the ESP32 GPIO constraint table (esp32-hardware skill).
- **Level shifter type:** bidirectional MOSFET (I²C-type) modules are used in
  6AtTGjd1bj4. ResinChem now recommends a unidirectional quad buffer instead. To check:
  buffer datasheets (V_IH at 3.3 V input, propagation delay vs LED timing).
- **WS2815 backup data line (BI):** simon42 ties DI and BI together at the first
  pixel. To check: the WS2815 datasheet application circuit.
- **Standby power:** WS2815 strips are said to draw notable standby power (calculator:
  7 W for 300 LEDs). Mitigation: relay on the strip's +V. To check: the datasheet
  quiescent current, and data-line behaviour while the strip is unpowered.
- **Voltage choice:** 12/24 V reduces injection points (6AtTGjd1bj4, F33oj_lJlhQ). To check:
  CALC blocks with real wire gauges once the layout is known.
- **Capacitor rating:** for 12/24 V builds use a bulk capacitor rated well above
  the supply (presenter: 50 V). To check: the LED/PSU application notes.

## Hardware candidates mentioned (leads for amazon-component-research)

Description links exist for: COB WS2811 12/24 V strips (BTF-LIGHTING), WS2812B strips
(BTF-LIGHTING), 12/24 V→5 V buck converters, level shifter modules, Atom/Gledopto/
MAGWLED ready-made WLED controllers, Wago connectors, 18 AWG silicone wire, aluminium
diffuser channels. None are confirmed parts. Product links appear in each video's
`metadata.json` description and `notes.auto.md`.

## Gaps in this ingestion

- All captions are auto-generated. German captions (ulNlJqxUN0s especially) are poor.
- The schematic shown at 33:08 in 6AtTGjd1bj4 was **not captured** as a frame
  (frame budget used up before that chapter). The pipeline now gives chapters
  priority, so a re-run would capture it.
- Frames inspected only in samples, and not at all for eFPBkX-jPag, ulNlJqxUN0s and
  -pgU5KXqh7w.
- Companion blog posts (simon42, Smart Home Circle, Prilchen) not fetched. They
  likely contain exact parts lists and wiring diagrams.
