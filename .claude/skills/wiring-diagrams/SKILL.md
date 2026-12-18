---
name: wiring-diagrams
description: Produce wiring diagrams and connection tables (text-based and KiCad schematic) that match the identified hardware, pin map and electrical design. Use when drawing or updating how parts connect.
---

# Wiring diagrams

A wiring diagram is only as good as the pin map and electrical design behind
it. Diagrams are generated from those documents, never invented separately.

## Inputs

| Input | Required | Notes |
|---|---|---|
| `design/pin-map.md` | yes | At least `READY_FOR_REVIEW`. |
| `design/electrical-design.md` | yes | Wire gauges, fuses, injection points. |
| Component records | yes | Terminal/pin names as printed on the parts. |

## Procedure

1. **Connection table first** — `design/wiring/connections.md`, the single
   source of truth:

   | # | From (part:pin/terminal) | To (part:pin/terminal) | Signal/net | Wire gauge / colour | Length | Fuse | Notes |
   |---|---|---|---|---|---|---|---|

   Use the labels printed on the actual parts (board silk, strip pad text,
   PSU terminals). Where unknown, write `UNKNOWN` and add an open question.
2. **Diagram** — a Mermaid or Graphviz block diagram in
   `design/wiring/diagram.md` generated from the table (power nets and data
   nets visibly distinct). Optionally a Wokwi `diagram.json` for the logic
   part (see `simulation/`).
3. **KiCad schematic** (once milestone 5 is in place) in `design/kicad/`,
   with net names identical to the connection table. Run ERC and record the
   result (`kicad-cli sch erc`).
4. **Assembly notes**: polarity marks, connector orientation, order of
   connection (ground first), and what must be checked with a multimeter by
   a human before power-up.

## Outputs

- `design/wiring/connections.md` (status header, revision, date)
- `design/wiring/diagram.md`
- `design/kicad/*` (milestone 5+)

## Validation

- [ ] Every pin in the pin map appears in the connection table, and vice versa.
- [ ] Every power connection has a gauge and fuse matching
      `electrical-design.md`.
- [ ] Ground is common between LED supply and ESP32 and shown explicitly.
- [ ] No GPIO connects to a net above its rated voltage.
- [ ] Net names identical across table, diagram and KiCad.
- [ ] KiCad ERC has no errors; warnings are listed with explanation.
- [ ] Diagram states "not verified on hardware" until a human records a
      bench check.
