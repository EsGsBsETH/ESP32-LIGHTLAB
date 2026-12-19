# Connection tables

Status: READY_FOR_REVIEW. Revision 2 (review R2, R6, R8, R10, R15), 2026-12-19. **Not verified on hardware.**
Source of values: `design/electrical-design.md`, `design/pin-map.md`.
Labels are as printed on the parts.

## Dining light (net names prefixed D_)

| # | From | To | Net | Wire | Fuse | Notes |
|---|---|---|---|---|---|---|
| D1 | XLG-150 V+ (output lead) | F1 in | D_24V_RAW | ≥ 0.75 mm² | — | PSU mains side: qualified person only |
| D2 | F1 out | XY-MOS VIN+ | D_24V | ≥ 0.75 mm² | F1 6.3 A T | |
| D3 | F1 out | F3 → LM2596 IN+ | D_24V | 0.25 mm² | F3 1 A | buck branch fuse |
| D4 | XLG-150 V− | XY-MOS VIN− | GND | ≥ 0.75 mm² | — | |
| D5 | XLG-150 V− | LM2596 IN− | GND | 0.25 mm² | — | |
| D6 | XY-MOS OUT+ | strip +24V pad | D_STRIP+ | ≥ 0.75 mm² | — | |
| D7 | XY-MOS OUT− | strip − pad | D_STRIP− (switched) | ≥ 0.75 mm² | — | never connect strip − to GND directly |
| D8 | LM2596 OUT+ | ESP32 VIN | D_5V | 0.25 mm² | — | set 5.0 V before connecting |
| D9 | LM2596 OUT+ | 74AHCT125 pin 14 (VCC) | D_5V | | | |
| D10 | LM2596 OUT− | ESP32 GND | GND | | | |
| D11 | LM2596 OUT− | 74AHCT125 pin 7 (GND) | GND | | | |
| D12 | 0.1 µF ceramic | pin 14 ↔ pin 7 | — | | | to buy |
| D13 | ESP32 GPIO26 (D26) | 74AHCT125 pin 2 (1A) | D_PWM_3V3 | short | | |
| D14 | 74AHCT125 pin 1 (1OE) | GND | GND | | | enables buffer 1 |
| D15 | 74AHCT125 pin 3 (1Y) | XY-MOS TRIG/PWM | D_PWM_5V | short | | |
| D16 | XY-MOS GND (signal) | GND (ESP32 GND) | GND | | | |
| D17 | 74AHCT125 pins 5, 9, 12 (2A, 3A, 4A) | GND | GND | | | unused inputs |
| D17b | 10 kΩ | pin 2 ↔ GND | — | | | boot pull-down |
| D18 | 74AHCT125 pins 4, 10, 13 (2OE, 3OE, 4OE) | pin 14 (5 V) | D_5V | | | unused outputs disabled |

## Mirror light (net names prefixed M_)

| # | From | To | Net | Wire | Fuse | Notes |
|---|---|---|---|---|---|---|
| M1 | LETARON SEC + | F2 in | M_12V_RAW | 0.5–1.5 mm² (label) | — | driver mains side unchanged |
| M2 | F2 out | strip +12V pad (start) | M_12V | 0.5 mm²+ | F2 1.6 A T | |
| M3 | F2 out | F4 → LM2596 IN+ | M_12V | 0.25 mm² | F4 1 A | buck branch fuse |
| M4 | LETARON SEC − | strip GND pad | GND | 0.5 mm²+ | — | |
| M5 | LETARON SEC − | LM2596 IN− | GND | | | |
| M6 | 470 µF 25 V | + to M_12V, − to GND at strip start | — | | | observe polarity (stripe = −) |
| M7 | LM2596 OUT+ | ESP32 VIN | M_5V | | | set 5.0 V before connecting |
| M8 | LM2596 OUT+ | 74AHCT125 pin 14 | M_5V | | | |
| M9 | LM2596 OUT− | ESP32 GND, 74AHCT125 pin 7 | GND | | | |
| M10 | 0.1 µF ceramic | pin 14 ↔ pin 7 | — | | | to buy |
| M11 | ESP32 GPIO26 (D26) | 74AHCT125 pin 2 (1A) | M_DATA_3V3 | short | | |
| M12 | 74AHCT125 pin 1 (1OE) | GND | GND | | | |
| M13 | 74AHCT125 pin 3 (1Y) | strip DI | M_DATA_5V | short as possible | | |
| M14 | strip BI (first LED) | GND | GND | | | vendor practice, UNVERIFIED |
| M15 | 74AHCT125 pins 5, 9, 12 | GND | GND | | | |
| M15b | 10 kΩ | pin 2 ↔ GND | — | | | boot pull-down |
| M15c | 74AHCT125 pin 7 | strip GND pad (wire next to DI) | GND | | | data return |
| M16 | 74AHCT125 pins 4, 10, 13 | pin 14 | M_5V | | | |

## Order of work (human, with multimeter)

1. Flash WLED onto each ESP32 over USB only. Nothing else connected.
2. Power the LM2596 alone from the PSU; turn the W103 screw until OUT reads
   **5.0 V (±0.1 V)**. Disconnect.
3. Continuity check on one XY-MOS board: VIN+ ↔ OUT+ and VIN− ↔ signal GND
   (AS-4). Report results before wiring the dining strip.
4. Mirror only: measure LETARON output with the strip connected and dark.
   **Accept only ≤ 12.6 V.**
5. Wire everything with power off; connect ground first.
6. Configure WLED (dining: PWM White on GPIO26; mirror: WS281x GRB, 126
   LEDs, GPIO26, limiter as in electrical-design.md) before turning on.
7. Mirror: measure 12 V line current at full white with the limiter on; must
   be ≤ 1.0 A, also at full red, full green and full blue.
