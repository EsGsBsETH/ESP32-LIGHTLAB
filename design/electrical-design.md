# Electrical design — dining light and mirror light

Status: READY_FOR_REVIEW (Claude may not approve; a human signs off in
`verification/reviews/`). Revision 1, 2026-12-19. Nothing here is tested on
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
PSU: XLG-150-24-A, 6.25 A → margin 6.25 − 4.72 − 0.06 (AS-1) = **1.47 A (23 %)**.
XLG A-type current adjustment: leave the Io potentiometer at its maximum
(6.25 A) so the driver stays in constant-voltage mode at this load.

- **Fuse F1:** 6.3 A slow-blow (≥ 1.25 × 4.78 A = 5.98 A) in the +24 V line
  directly after the PSU (AS-2). Wire from PSU to strip ≥ 0.75 mm² (XLG
  output leads; check length-dependent voltage drop, strip copper
  resistance UNKNOWN).
- **Switching:** XY-MOS board, AOD4184A ×2. VDS 40 V vs 24 V. Conduction
  loss 2.36² × 0.0095 = 0.053 W per FET (AS-3).
- **Gate drive:** ESP32 GPIO16 (3.3 V) → SN74AHCT125 (VCC 5 V) → TRIG/PWM.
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
| Derating to 80 % (AS-2 style margin) | 1000 mA |
| WS2815 quiescent: 126 × 2.1 mA (WS2815B datasheet) | −265 mA |
| ESP32 + buck (AS-1) | −100 mA |
| **Left for light** | **635 mA ≈ 20 % of full white (3150 mA)** |

- **WLED limiter (software, not protection):** LED current per LED
  "custom" = 25 mA (0.3 W / 12 V), max current = 600 mA. WLED's ABL
  model for 12 V strips is UNVERIFIED: confirm by measuring the 12 V line
  current at full white with the limiter on (must stay ≤ 1000 mA).
- **Fuse F2:** 1.6 A slow-blow in +12 V after the driver (≥ 1.25 × 1.0 A
  budget; AS-2). Driver's own overload behaviour UNKNOWN (label silent).
- **Voltage check (blocking):** label says max 14 V at no load; WS2815B
  abs max VDD is 13.5 V. Measure the driver output with the strip connected
  and all LEDs off. **Do not connect the WS2815 if > 13.5 V.**
- **Data:** ESP32 GPIO16 (3.3 V) → SN74AHCT125 (VCC 5 V) → strip DI.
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
4. GPIO16 is used because it is not a strapping pin and is free on
   ESP32-WROOM-32 (esp32-hardware skill constraint table). GPIO2 is not used.
