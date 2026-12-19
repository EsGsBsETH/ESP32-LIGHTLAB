# Electrical design — dining light and mirror light

Status: CHANGES_REQUESTED → revision 2 addresses R6–R8, R10–R12, R14–R16 of
`verification/reviews/2026-12-19-dining-mirror-rev1.md`; sourcing blockers
R1–R5 remain open. Claude may not approve. Revision 2, 2026-12-19. Nothing here is tested on
hardware; all figures are calculated.

Parts and sources: `design/parts-inventory.md`. Mains wiring of either PSU is
out of scope: both designs start at the PSU's DC output. The XLG-150's
mains connection (bare leads) must be done by a qualified person or via a
certified plug assembly.

## Assumptions

| # | Assumption | Why needed | How to remove it |
|---|---|---|---|
| AS-1 | ESP32 DevKit + LM2596 draw ≤ 0.1 A from the 12 V rail and ≤ 0.06 A from the 24 V rail (≈1.2 W at the 5 V side, 85 % converter efficiency). | No measured ESP32 current; module datasheet peaks not yet extracted. | Measure input current of buck + ESP32 with Wi-Fi active. |
| AS-2 | Fuse values below are a design choice (≥ 1.25 × load, ≤ wire rating), not from a source. | No fuse requirement is stated by the PSU labels. | Safety review / human choice. |
| AS-3 | Q1 and Q2 on the XY-MOS board share current equally. | Board circuit not documented. | Irrelevant at 0.05 W each; margin is large. |
| AS-4 | The XY-MOS board switches the low side (OUT− switched, OUT+ tied to VIN+), and TRIG/PWM GND is tied to VIN−. | Typical for this board, not documented. | Continuity check with a multimeter (step H-3). |

## 1. Dining light (24 V, non-addressable, PWM dimmed)

Load: 4.72 m × 24 W/m = 113.3 W → I = 113.3 W / 24 V = **4.72 A**.
PSU: XLG-150-24-A, 6.25 A (re-confirm, R5) → margin 6.25 − 4.72 − 0.06 (AS-1) = **1.47 A (23.5 %)**.
XLG A-type current adjustment: leave the Io potentiometer at its maximum
(6.25 A) so the driver stays in constant-voltage mode at this load.

- **Fuse F1:** 6.3 A slow-blow (≥ 1.25 × 4.78 A = 5.98 A) in the +24 V line
  directly after the PSU (AS-2). Wire from PSU to strip ≥ 0.75 mm² (XLG
  output leads; ampacity source pending, R6). Strip copper resistance
  UNKNOWN: feed +24 V/GND at both ends of the 4.72 m run if the far end
  looks dimmer (R14).
- **Fuse F3 (buck branch):** 1 A in the line to LM2596 IN+, so the thin
  buck wiring is not protected only by the 6.3 A F1 (R6; AS-2).
- **PWM frequency:** WLED default; switching loss not calculated (R13).
  Conduction loss dominates at this current; to be checked by touch/IR
  thermometer on the bench.
- **Switching:** XY-MOS board, AOD4184A ×2. VDS 40 V vs 24 V. Conduction
  loss 2.36² × 0.0095 = 0.053 W per FET (AS-3).
- **Gate drive:** ESP32 GPIO26 (3.3 V) → SN74AHCT125 (VCC 5 V) → TRIG/PWM.
  Reason: AOD4184A RDS(on) is specified from VGS 4.5 V only.
- **ESP32 supply:** LM2596 module IN 24 V (caps 35 V) → OUT set to
  **5.0 V before connecting anything** → ESP32 VIN + 74AHCT125 VCC.
- **Capacitors:** only 22 µF 50 V may go on 24 V (across LM2596 IN if
  desired). The 25 V electrolytics stay off the 24 V rail.

## 2. Mirror light (12 V WS2815, 126 LEDs)

Load at full white: 126 × 0.3 W = 37.8 W → 3.15 A. Driver: 15 W / 1.25 A.
**The strip must never run at full white.** Budget:

| Item | Current at 12 V |
|---|---|
| Driver rating | 1250 mA |
| Derating to 80 % (ASSUMPTION) | 1000 mA |
| WS2815 quiescent: 126 × 2.1 mA (WS2815B datasheet V1.0; page citation pending, R3 UNVERIFIED) | −265 mA |
| ESP32 + buck (AS-1: 1.2 W / 0.85 = 1.41 W / 12 V) | −118 mA |
| **Left for light** | **617 mA ≈ 20 % of full white (3150 mA)** |

- **WLED limiter (software, not protection):** LED current per LED
  "custom" = 25 mA (0.3 W / 12 V), max current = 550 mA (67 mA below the 617 mA budget). WLED's ABL
  model for 12 V strips is UNVERIFIED: confirm by measuring the 12 V line
  current at full white, full red, full green and full blue with the
  limiter on (each must stay ≤ 1000 mA).
- **Fuse F2:** 1.6 A slow-blow in +12 V after the driver (≥ 1.25 × 1.0 A
  budget; AS-2). Driver's own overload behaviour UNKNOWN (label silent).
- **Voltage check (blocking):** label says max 14 V at no load; WS2815B
  abs max VDD is 13.5 V. Measure the driver output with the strip connected
  and all LEDs off. **Accept only ≤ 12.6 V** (ASSUMPTION: ~7 % below the
  13.5 V absolute maximum; the datasheet's recommended VDD is not yet
  cited, R10). A multimeter cannot see turn-on overshoot.
- **Data:** ESP32 GPIO26 (3.3 V) → SN74AHCT125 (VCC 5 V) → strip DI.
  WS2815B data input range 3.7–5.3 V; 3.3 V direct is out of range.
- **Strip BI (backup input) at the first LED:** connect to GND. Source:
  BTF-LIGHTING/vendor practice (UNVERIFIED against a datasheet; the
  WS2815B datasheet only says BIN is used when DIN has no signal).
- **Bulk capacitor:** 470 µF 25 V across +12 V / GND at the strip input,
  polarity observed (25 V vs 14 V max).
- **ESP32 supply:** LM2596 IN 12 V → OUT 5.0 V (set first) → VIN.

## 3. Common rules (both lights)

1. One common ground: PSU −, buck IN−/OUT−, ESP32 GND, 74AHCT125 pin 7,
   strip GND / XY-MOS GND.
2. 74AHCT125: 0.1 µF ceramic from pin 14 to pin 7, close to the chip (TI
   datasheet §8.3). **Not in Roger's parts — must be bought.** Unused inputs
   tied to GND, unused OE pins tied to VCC (§8.4.1, disables those outputs).
3. Never power the ESP32 from USB and the buck at the same time (DevKit V1
   USB/VIN path not verified). Flash WLED over USB first, with no buck
   connected.
4. GPIO26 is used: not a strapping pin, not a flash pin, and not a PSRAM
   pin on WROVER-type modules, so it is free on both boards even though
   board B's module variant is unverified (R2). GPIO2 and GPIO16/17 are not
   used.
5. 10 kΩ from 74AHCT125 pin 2 (1A) to GND holds the input low while the
   ESP32 boots, so the strip/MOSFET sees no random data (R8).
6. LM2596 set to 5.0 ± 0.1 V: the AHCT output follows VCC and the WS2815B
   input maximum is 5.3 V (R16).
7. Mirror: run a GND wire next to the DI wire, from 74AHCT125 pin 7 to the
   strip GND pad (R15).

## Fuse hardware note (2026-12-19)

Automotive blade fuses were suggested to Roger as cheap holders, using the
nearest standard values: F1 7.5 A (instead of 6.3 A), F2 2 A (instead of
1.6 A), F3/F4 1 A. ASSUMPTION (AS-2 style): F1 7.5 A must not exceed the
ampacity of the strip power wiring (source pending, R6); F2 2 A still sits
above the 15 W driver's 1.25 A rating. To be checked in the next safety
review. Roger was told fuses may be left out only for supervised bench tests.
