# Parts inventory and compatibility findings

Status: DRAFT (not reviewed; nothing here is APPROVED). Hardware not tested.

Sources: Roger's photos and screenshots of the parts and Amazon listings
(project thread, 2026-12-19), plus the manufacturer datasheets cited inline.

## Parts

| Part | Identification | Key values | Source |
|---|---|---|---|
| ESP32 board A | "ESP32 DEVKITV1", ESP-WROOM-32 module | VIN pin, onboard 3.3 V regulator (marking not readable) | photo |
| ESP32 board B | DevKit V1 layout, generic "ESP-32" module (XXSR69), back silk "V1171" | regulator marked "1117C 33" (AMS1117-3.3 type, UNVERIFIED) | photo |
| Step-down converter | "LM2596 DC-DC" adjustable module, W103 trimmer pot | input/output caps 100 µF 35 V; output voltage UNKNOWN until set | photo |
| Resistors | metal film 1/4 W 1 %: 10 kΩ and 1 kΩ (100 pcs each) | — | bag labels |
| Level shifter | PENGLIN PLDE436, TI SN74AHCT125N (PDIP-14) | VCC 4.5–5.5 V; VIH 2 V min, VIL 0.8 V max; IOH/IOL ±8 mA; OE active low; abs max VCC 7 V | TI datasheet §5.1, §5.2, §7.4; pins 1OE=1, 1A=2, 1Y=3, GND=7, VCC=14 |
| Level shifter (alt.) | 8-bit TXS0108E-style module | VCCA 1.4–3.6 V ≤ VCCB 1.65–5.5 V; internal pull-ups 4 kΩ/40 kΩ; one-shot ≈30 ns; keep traces short | TI TXS0108E datasheet §5.3, §7.2, §7.3 |
| MOSFET module | GERUI MOS-8 = "XY-MOS" boards: terminals VIN+/VIN-, OUT+/OUT-, TRIG/PWM + GND; two MOSFETs Q1/Q2 marked "D4184" (AOD4184A, genuineness UNVERIFIED); module resistor values/circuit UNVERIFIED | AOD4184A: VDS 40 V, VGS ±20 V, VGS(th) 1.7/2.1/2.6 V (min/typ/max), RDS(on) max 9.5 mΩ @ VGS 4.5 V, 7 mΩ @ 10 V; **no RDS(on) specified at 3.3 V** | photos; AOS AOD4184A datasheet, Abs. Max and Electrical Characteristics tables (https://www.aosmd.com/res/datasheets/AOD4184A.pdf) |
| Dining PSU | Mean Well XLG-150-24-A | 24 V, 6.25 A, 150 W, CV+CC; Io adjustable 3.2–6.25 A (A-type) | Mean Well XLG-150 spec (values to re-confirm against the PDF) |
| Dining strip | 24 V warm white 3000 K, 2835, 1200 LED / 5 m, 120 W / 5 m, cut every 6 LEDs (2.5 cm), IP20, non-addressable | 24 W/m | listing screenshot |
| Mirror strip | BTF-LIGHTING WS2815, 12 V, GRB, 60 LED/m, 5 m, 0.3 W/LED, 90 W, IP65 | 18 W/m | listing screenshot |
| Mirror PSU (built in) | LETARON AED15-12VLSTB-IP44 "LED Driver" | 12 V DC, max 1250 mA, 15 W, **max 14 V no load**, SELV, IP44, input 220–240 VAC | label photo |
| WS2815B IC | WorldSemi WS2815B | VDD abs max 9.5–13.5 V; data input VI 3.7–5.3 V; BIN backup input | WS2815B datasheet V1.0 p2–p3 |
| Capacitors | aluminium electrolytic: 470 µF 25 V, 220 µF 25 V, 22 µF 50 V | — | photos |

## Findings

1. **Mirror PSU undersized for full white.** Strip power per listing:
   60 LED/m × 0.3 W = 18 W/m. Driver 15 W → 15 / 18 = 0.83 m at full white,
   before the ESP32 and converter load. Depends on mirror strip length (OPEN).
2. **Mirror PSU no-load voltage vs WS2815 limit — CONFLICT/RISK.** Label: max
   14 V no load. WS2815B abs max VDD 13.5 V. Must be measured with the strip
   connected and all LEDs off before relying on it.
3. **Data level.** ESP32 GPIO high is 3.3 V, below the WS2815B VI range
   3.7–5.3 V. SN74AHCT125 at 5 V accepts 3.3 V (VIH 2 V) and drives ≈5 V:
   use it. CONFLICT noted: the WS2815B datasheet also gives VIH = 0.7 VDD at a
   12 V test condition, which is inconsistent with the 5.3 V input maximum;
   the 3.7–5.3 V range is used here.
4. **TXS0108E module not used** for the strip data line: auto-direction
   pass-gate with weak pull-ups, designed for short traces (datasheet §7.3.3).
5. **Dining power.** 24 W/m × 5 m = 120 W → 120 W / 24 V = 5.0 A.
   XLG-150-24-A rated 6.25 A → margin 1.25 A (20 %). Strip length used: OPEN.
6. **LM2596 output must be set to 5.0 V with a multimeter before any ESP32 is
   connected.** Converter input 24 V (dining) or 12 V (mirror) is within the
   35 V capacitor rating.
7. **MOSFET gate drive.** AOD4184A RDS(on) is only specified from
   VGS = 4.5 V; 3.3 V straight from the ESP32 is above VGS(th) max 2.6 V but
   unspecified for 4.7 A. Drive TRIG/PWM from a spare SN74AHCT125 channel at
   5 V instead. Conduction loss at 4.72 A split over Q1/Q2 (ASSUMPTION: equal
   sharing): I = 2.36 A each, P = 2.36² × 0.0095 Ω = 0.053 W each (25 °C max
   RDS(on)). VDS margin: 40 V vs 24 V.
8. **Capacitor voltage ratings.** 25 V parts are not used on the 24 V rail
   (24 V nominal + ripple leaves ~1 V margin). On the 12 V mirror rail
   (14 V max no load) 25 V parts are fine: 470 µF 25 V across the WS2815
   supply at the strip input. 22 µF 50 V is the only cap suitable for 24 V.

## Answered 2026-12-19

- Mirror strip: 2.1 m → 126 LEDs → 126 × 0.3 W = 37.8 W full white vs 15 W
  driver. Roger keeps the 15 W driver: brightness must be capped (WLED ABL)
  and a fuse added; ABL is a software limit, not protection.
- Dining strip used: 472 cm → 4.72 m × 24 W/m = 113.3 W → 4.72 A of 6.25 A
  (margin 1.47 A, 23.5 %, after 0.06 A for ESP32 + buck). Cut only at marked 2.5 cm points.

## Open

- Measured mirror PSU output voltage with strip connected, LEDs off.

74AHCT125 quantity: 8 owned (Roger, 2026-12-19); 0.1 µF ceramics and fuses still to buy.
