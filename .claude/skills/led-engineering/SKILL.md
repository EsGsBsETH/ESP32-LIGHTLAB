---
name: led-engineering
description: Compare and specify LED technologies (addressable, analog strips, matrices), compute per-LED and total current, and define data-signal and power-injection needs. Use when choosing LEDs, sizing an LED layout, or checking an LED product against the ESP32.
---

# LED engineering

No LED technology has been selected. This skill helps the owner decide, then
specifies the chosen LEDs from datasheets.

## Inputs

| Input | Required | Notes |
|---|---|---|
| Requirements A, B, C (purpose, LED type, size) | yes | From `design/requirements.md`. |
| Candidate products | for specification | Component records in `sources/amazon/`. |
| Datasheets of LED ICs/emitters | for specification | `sources/datasheets/`. |

## Procedure

### 1. Technology comparison (before selection)

Write `knowledge/led-technology-comparison.md`, comparing the candidate
families the owner is considering, on:
- Control: per-pixel addressable (1-wire or clocked SPI-style) vs whole-strip
  PWM (analog) vs matrix panels with their own interface.
- Supply voltage options and consequences for current and voltage drop.
- Data signalling: protocol, timing tolerance, logic level required vs the
  ESP32's 3.3 V output (from the LED datasheet's V_IH spec).
- ESP32 driving method (RMT/I2S/SPI/LEDC/MOSFET) and library support.
- Current per LED/segment, from datasheets only.
- Failure behaviour (one dead pixel breaks the chain or not; backup data line).

Each row cites a datasheet. Present a recommendation with reasons; the owner
decides and the decision goes into an ADR.

### 2. Specification (after selection)

Write `design/led-spec.md`:
- Exact product (component record link) and LED IC datasheet.
- LED count, layout, segment lengths (from requirements, not assumed).
- Per-LED current at full white, from the datasheet with conditions. If the
  datasheet gives only per-channel current, show the sum and the source.
  If no value is available, the value is `UNKNOWN` and must be measured by a
  human; do not use a forum rule of thumb.
- Total worst-case current = count × per-LED max. Also the expected current
  under any firmware brightness cap, labelled as dependent on firmware.
- Data line: logic-level requirement, need for level shifting, series
  resistor, distance limits, behaviour of the first pixel. Cite sources.
- Power injection: where and why, linked to `electrical-design` voltage-drop
  calculations.
- Thermal: power per metre, mounting surface, aluminium channel need.

## Outputs

- `knowledge/led-technology-comparison.md` — cited comparison and
  recommendation (before selection).
- `design/decisions/NNNN-led-technology.md` — ADR recording the owner's choice.
- `design/led-spec.md` — specification with status header
  (`DRAFT` / `READY_FOR_REVIEW`).

## Validation

- [ ] Every electrical number has a datasheet reference or is `UNKNOWN`.
- [ ] Worst case (full white, max brightness) is always computed, even if
      firmware will limit brightness.
- [ ] Logic-level compatibility is checked against V_IH at the actual LED
      supply voltage, not at a different voltage.
- [ ] No LED technology is "chosen" without an owner decision recorded.
- [ ] Any brightness or current cap enforced in firmware is listed as a
      safety dependency for the `safety-reviewer`.
