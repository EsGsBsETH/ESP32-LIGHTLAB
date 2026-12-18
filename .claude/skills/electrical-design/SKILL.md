---
name: electrical-design
description: Produce the power budget, PSU sizing, wire gauge, voltage-drop, fusing, grounding and level-shifting design with every calculation shown. Use for any power, current, wire, fuse or protection question.
---

# Electrical design

All low-voltage DC design from the output terminals of a certified power
supply to the LEDs and the ESP32. Mains-side wiring is out of scope: flag it
for a qualified person.

## Inputs

| Input | Required | Notes |
|---|---|---|
| LED specification | yes | `design/led-spec.md` (counts, per-LED current). |
| ESP32 board data | yes | `knowledge/esp32-board.md`, pin map. |
| Component records | yes | PSU, wire, fuses, connectors from `sources/amazon/`. |
| Cable lengths and layout | yes | Requirement C-04. |

## Procedure

Every calculation in `design/power-budget.md` and `design/electrical-design.md`
uses this block:

```markdown
### CALC-<nn>: <what>
Inputs: <name = value unit (source)>, ...
Formula: <formula>
Result: <value unit>
Limit: <limit value unit (source)>   Margin: <percent>
Assumptions: <ASSUMPTION ids or none>
```

1. **Power budget**: sum worst-case currents of every load (LEDs at full
   white, ESP32 peak incl. Wi-Fi transmit from its datasheet, peripherals).
   Add separate "capped" scenarios only as extra rows.
2. **PSU sizing**: compare budget against the PSU's rated continuous current
   from its datasheet/listing. State the margin; recommend a derating margin
   and say it is a design choice (record it in the assumptions table).
3. **Voltage drop**: for each run, R = ρ·L/A over the full loop (both
   conductors), using the actual wire gauge and length. Include strip
   copper resistance only if the datasheet gives it; otherwise `UNKNOWN`
   and recommend measurement by a human. Derive power-injection points.
4. **Conductor and connector ratings**: current per conductor vs the rating
   from the wire/connector source, including the LED strip's own traces.
5. **Protection**: fuse per branch sized between normal load and the weakest
   conductor's rating; reverse polarity; inrush on capacitors; a bulk
   capacitor at the strip input if the LED datasheet/app note recommends one.
6. **Grounding**: common ground between ESP32 and LED supply; ground return
   path sized for the full current; avoid returning LED current through the
   ESP32 board.
7. **Signal level**: if the LED V_IH exceeds what the ESP32 provides, specify
   a level shifter from its datasheet (supply voltage, propagation delay vs
   the protocol's timing).
8. **ESP32 supply**: regulator input range, power path, simultaneous USB +
   external supply risk.

## Outputs

- `design/power-budget.md` (CALC blocks, scenarios, PSU margin).
- `design/electrical-design.md` (protection, grounding, wiring gauges,
  injection points, level shifting, assumptions table, open issues).
- Status header: `DRAFT` or `READY_FOR_REVIEW`. Never `APPROVED`.

## Validation

- [ ] Every input in every CALC block has a source or an ASSUMPTION id.
- [ ] Units are consistent; results re-computed a second time independently
      (by script once milestone 6 exists).
- [ ] Worst case is the design basis; capped scenarios are not.
- [ ] Every conductor's current ≤ its rated current, with margin stated.
- [ ] Every branch has overcurrent protection or a written reason why not.
- [ ] No mains-side design is included.
- [ ] Submitted to `circuit-verification` via the `safety-reviewer`.
