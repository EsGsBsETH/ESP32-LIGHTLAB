# ESP32-LIGHTLAB — requirements and open questions

Status: **DRAFT** — most requirements are still open.
Rule: an item stays `OPEN` until the owner (Roger) answers it or a cited source
settles it. No design work may depend on an `OPEN` item; if it must proceed,
the dependency is written down as an `ASSUMPTION` in that design document.

Legend: `OPEN` unanswered · `PARTIAL` some information, not enough ·
`ANSWERED` settled (with source or owner's answer) · `N/A` not applicable.

## 1. What is known

| ID | Fact | Source |
|---|---|---|
| K-01 | Controller is an ESP32 DevKit-style board with an ESP32-WROOM module. | Owner, 2026-12-18 |
| K-02 | The output is a physical LED installation or panel. | Owner, 2026-12-18 |
| K-03 | 1–10 YouTube tutorials will be supplied as references. | Owner, 2026-12-18 |
| K-04 | Exact components will be supplied as Amazon product listings. | Owner, 2026-12-18 |
| K-05 | 7 reference tutorials supplied (`sources/youtube/videos.txt`) and 3 related web pages (`sources/web/`). | Owner, 2026-12-18 |

| K-06 | Two installations: (1) dining room, ~5 m white strip routed out and back next to an outlet, with its own PSU, an ESP32, a capacitor and a resistor; (2) bedroom mirror with built-in PSU, existing white-only strip to be replaced by a WS28xx strip, an ESP32 and a step-down converter. All components are already owned. | Owner, 2026-12-19 |
| K-07 | Owner's deliverable: "the correct wiring to not fry the ESP or the LED". | Owner, 2026-12-19 |

Nothing else is assumed.

## 2. Open questions

### A. Purpose and scope

| ID | Question | Why it matters | Status |
|---|---|---|---|
| A-01 | What should the installation do (ambient light, sign, pixel display, animation, music-reactive, notification)? | Drives LED type, count, refresh rate and firmware. | ANSWERED: two ambient lights, controlled from Home Assistant: Part 1 dining room strip, Part 2 bedroom mirror strip (owner, 2026-12-19) |
| A-02 | Where is it installed: indoor/outdoor, wall/ceiling/free-standing, near people or children? | IP rating, enclosure, heat, safety margins. | PARTIAL: indoor; dining room (strip ~5 m, routed out and back, near a wall outlet) and bedroom mirror (owner, 2026-12-19) |
| A-03 | Is it permanent or temporary/portable? | Connectors vs soldered joints, power source. | OPEN |
| A-04 | Budget range, and is there a deadline? | Component choices. | OPEN |
| A-05 | Which of the supplied tutorials (if any) is the closest to the intended result? | Which reference design to analyse first. | ANSWERED: closest reference is exAWzMfmwQ8 (Chris Maher beginner guide) (owner, 2026-12-19) |

### B. LED technology

| ID | Question | Why it matters | Status |
|---|---|---|---|
| B-01 | LED technology: addressable (e.g. WS2812B/SK6812/WS2815/APA102/SK9822), analog RGB/RGBW/single-colour strip, matrix panel (HUB75), or undecided? | Determines drive circuit, data signalling and power. | ANSWERED 2026-12-19: dining = 24 V single-colour PWM strip; mirror = WS2815 (see design/parts-inventory.md) |
| B-02 | Colour requirement: single colour, RGB, RGBW, tunable white? | Channel count and current per LED. | OPEN |
| B-03 | Supply voltage of the LEDs (5 V, 12 V, 24 V)? | Current, voltage drop, level shifting. | ANSWERED: dining 24 V, mirror 12 V |
| B-04 | Individual pixel control needed? | Addressable vs PWM-dimmed strip. | OPEN |
| B-05 | Exact LED product (Amazon listing) and its datasheet? | Electrical specs must come from source. | OPEN |

### C. Size and layout

| ID | Question | Why it matters | Status |
|---|---|---|---|
| C-01 | Physical dimensions of the installation/panel? | LED count, wiring lengths. | OPEN |
| C-02 | LED count, or LED density (LEDs/m) and strip length? | Power budget, ESP32 RAM/refresh rate. | ANSWERED: dining 4.72 m (24 W/m); mirror 2.1 m = 126 LEDs |
| C-03 | Layout: single run, multiple segments, serpentine matrix, 3D shape? | Data routing, power injection points. | OPEN |
| C-04 | Distance from controller to first LED and from PSU to LEDs? | Signal integrity, cable gauge, voltage drop. | OPEN |

### D. Power

| ID | Question | Why it matters | Status |
|---|---|---|---|
| D-01 | Power source: mains PSU, USB power, battery? | Safety scope, runtime. | PARTIAL: mains PSUs ('trafos'); dining room PSU owned, mirror PSU built into the mirror (owner, 2026-12-19) |
| D-02 | Exact PSU (Amazon listing): output voltage, rated current, certifications? | Must be validated against the power budget. | PARTIAL: dining Mean Well XLG-150-24-A (ratings to re-confirm); mirror LETARON AED15-12V 12 V 15 W (label); output voltage measurement pending |
| D-03 | Maximum brightness required, and may firmware cap brightness/current? | Sizing PSU vs current limiting in software. | PARTIAL: owner keeps the 15 W mirror driver (2026-12-19), so mirror brightness is capped (WLED ABL) |
| D-04 | Is the ESP32 powered from the same supply as the LEDs or via USB? | Grounding, regulator choice, back-feeding risk. | OPEN |
| D-05 | Fusing and wire gauges already planned or owned? | Protection design. | PARTIAL: no fuses owned; design specifies F1–F4 |
| D-06 | Must LED standby power be cut when the light is off (relay/MOSFET on the strip supply)? | Tutorials report notable standby draw for some strips (`sources/youtube/F33oj_lJlhQ/notes.md`). | OPEN |

### E. Controller (ESP32)

| ID | Question | Why it matters | Status |
|---|---|---|---|
| E-01 | Exact DevKit board (e.g. Espressif ESP32-DevKitC V4, or a clone) and its listing/photo? | Pin header layout, on-board regulator, USB-UART chip. | PARTIAL: two ESP32 DevKit V1 (30-pin) clones, photos 2026-12-19 |
| E-02 | Exact module marking (ESP32-WROOM-32 / -32D / -32E / -32UE, flash size)? | Usable GPIOs, flash/PSRAM. | PARTIAL: board A ESP-WROOM-32 (flash size UNKNOWN); board B generic ESP-32 module, variant UNVERIFIED |
| E-03 | Pin count of the board (30, 36, 38 pins)? | Wiring diagrams must match the physical headers. | OPEN |

Owner action: a clear photo of both sides of the board and the module shield
text answers E-01 to E-03.

### F. Control, connectivity and peripherals

| ID | Question | Why it matters | Status |
|---|---|---|---|
| F-01 | How is it controlled: standalone, Wi-Fi web UI, app, Home Assistant, buttons, sensors, music input? | Firmware architecture, extra GPIO. | ANSWERED: Home Assistant (already running) via WLED (owner, 2026-12-19) |
| F-02 | Is existing firmware (e.g. WLED) acceptable, or custom firmware required? | Large difference in firmware scope. | ANSWERED: WLED firmware (owner, 2026-12-19) |
| F-03 | Any sensors or inputs (microphone, PIR, light sensor, buttons, rotary encoder)? | GPIO plan, ADC constraints. | OPEN |
| F-04 | Behaviour on power-up and Wi-Fi loss? | Defaults, safe states. | OPEN |
| F-05 | Should it integrate with Home Assistant (e.g. schedules, automations)? Is a Home Assistant server already running? | Owner supplied HA/WLED references (`sources/web/`); WLED integrates natively. | ANSWERED: yes, Home Assistant already in place (owner, 2026-12-19) |
| F-06 | Is a ready-made WLED controller (integrated regulator, level shifting, relay, fusing) acceptable instead of building around the owned ESP32 DevKit? | Shown as the simpler route in `sources/youtube/6AtTGjd1bj4/notes.md`; changes the scope of electrical design. | ANSWERED: owner's own ESP32 flashed with WLED (one per light) (owner, 2026-12-19) |

### G. Tools and environment

| ID | Question | Why it matters | Status |
|---|---|---|---|
| G-01 | Operating system of the development computer? | Install instructions for PlatformIO/KiCad/yt-dlp/FFmpeg. | OPEN |
| G-02 | Are KiCad, PlatformIO (VS Code or CLI) and a Wokwi account already set up? | Integration workflow (milestone 5). | OPEN |
| G-03 | Should this workspace live in a GitHub repository? | Versioning and review. | ANSWERED: yes, github.com/EsGsBsETH/esp32-lightlab (owner, 2026-12-18) |
| G-04 | What test equipment is available (multimeter, bench supply, oscilloscope)? | What can be verified on the bench by a human. | OPEN |

### H. Safety and compliance

| ID | Question | Why it matters | Status |
|---|---|---|---|
| H-01 | Will any mains wiring be done, and by whom? | Out of scope for Claude; needs a qualified person. | OPEN |
| H-02 | Any regulatory constraint (public space, rental, school/ETH lab rules)? | Certification and approval requirements. | OPEN |
| H-03 | Mounting surface material (wood, fabric, metal, plastic)? | Heat dissipation and fire risk. | OPEN |

## 3. Requirements (to be filled as questions are answered)

| ID | Requirement | Derived from | Status |
|---|---|---|---|
| — | None yet. | — | — |

## 4. Next inputs that unblock the most work

**Requested from the owner on 2026-12-19:** photos of both PSU labels (output V, A/W,
constant voltage vs constant current), both strips' printed markings, the existing
mirror strip, the ESP32 board, the step-down converter, capacitor and resistor
markings, and whether the dining-room strip is addressable.

Earlier list:

1. Which tutorial is closest to the intended result (A-05). All 7 are reviewed in `sources/youtube/SYNTHESIS.md`. They all use WLED with addressable strips.
2. Photo of the ESP32 board (E-01..E-03).
3. Intended purpose, size and location (A-01, A-02, C-01).
4. Amazon listings for LEDs and PSU once chosen (B-05, D-02).
