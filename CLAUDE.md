# ESP32-LIGHTLAB — instructions for Claude

This repository is an engineering workspace for an ESP32-based physical LED
installation. It is used to research hardware, analyse tutorials, record exact
components, design circuits and wiring, write firmware and verify electrical
compatibility. Read this file fully before working here.

## Current project state

- Controller: ESP32 DevKit with an ESP32-WROOM module. **Exact board variant,
  module variant and flash size are not yet confirmed.**
- LED technology, LED count, panel size, power supply: **not selected**.
- The open questions live in `design/requirements.md`. Nothing downstream
  (circuits, wiring, firmware pin maps) may assume an answer that is still
  `OPEN` there.

## Non-negotiable rules

1. **Never invent specifications.** A value not found in a cited source is
   recorded as `null` / `UNKNOWN`, with a note of where you looked. Never fill
   a gap with a "typical" value unless it is explicitly labelled
   `ASSUMPTION` and listed in the relevant document's assumptions table.
2. **Every fact has a source.** Datasheet (with page/section), product listing
   URL, or video URL with timestamp. Tutorials are secondary sources: a claim
   from a video must be confirmed against a datasheet before it is used in a
   design.
3. **Never approve an electrical design.** Claude may set review status only to
   `DRAFT`, `READY_FOR_REVIEW`, `CHANGES_REQUESTED` or
   `READY_FOR_HUMAN_SIGNOFF`. The status `APPROVED`
   is set only by a human, by hand, in a review record under
   `verification/reviews/`. Unverified hardware is never `APPROVED`.
4. **Never claim physical testing.** Simulations (Wokwi), calculations and
   compilation are not hardware tests. Say "simulated", "calculated" or
   "compiles"; only a human can record a bench result.
5. **Independent review.** Electrical calculations, power budget, GPIO
   assignments, wiring and component compatibility each need a review by the
   `safety-reviewer` agent (read-only) before a human signs off.
6. **Mains voltage is out of scope for Claude-designed circuits.** Designs
   start at the DC output of a certified power supply. Anything on the mains
   side is flagged for a qualified person.

## Repository map

| Path | Purpose |
|---|---|
| `design/requirements.md` | Requirements and every open question. Start here. |
| `design/decisions/` | Architecture decision records (ADRs), numbered. |
| `knowledge/` | Curated, sourced engineering notes (ESP32, LED types, power). |
| `sources/youtube/` | Ingested tutorials: metadata, captions, frames, notes. |
| `sources/amazon/` | Exact product records from supplied Amazon listings. |
| `sources/datasheets/` | Datasheets (PDF) and extracted notes. |
| `sources/web/` | Reference web pages (related projects, documentation). |
| `tools/` | Project scripts, e.g. `tools/youtube/ingest.py`. Tests: `python -m pytest tools -q`. |
| `design/` | Circuits, power budget, pin map, wiring diagrams, KiCad project. |
| `firmware/` | PlatformIO project. |
| `simulation/` | Wokwi projects. |
| `verification/` | Validation scripts, review templates, review records. |
| `.claude/agents/` | Specialist agents (roles). |
| `.claude/skills/` | Task skills (procedures). |
| `.claude/hooks/` | Guardrail hooks (milestone 6). |

## Agents and skills

Skills say *how* a task is done (inputs, procedure, outputs, validation).
Agents say *who* does it; each agent preloads the skills it needs.

| Agent | Skills | Writes |
|---|---|---|
| `research-agent` | youtube-ingestion, amazon-component-research, datasheet-analysis | `sources/`, new open questions |
| `hardware-engineer` | esp32-hardware, wiring-diagrams | `knowledge/esp32-*`, `design/pin-map.md`, `design/wiring/` |
| `led-specialist` | led-engineering, datasheet-analysis | `knowledge/led-*`, `design/led-spec.md` |
| `electrical-engineer` | electrical-design, wiring-diagrams | `design/power-budget.md`, `design/electrical-design.md` |
| `firmware-engineer` | firmware-development, esp32-hardware | `firmware/`, `simulation/` |
| `safety-reviewer` | circuit-verification | nothing (read-only); its record is saved verbatim by the caller to `verification/reviews/` |

Typical flow: research-agent → led-specialist / hardware-engineer →
electrical-engineer → wiring → firmware-engineer → safety-reviewer → human
sign-off.

## Working conventions

- Small, reviewable changes. Explain non-obvious decisions in an ADR.
- Units always explicit (V, A, mA, W, Ω). Show calculations with inputs,
  formula, result and margin.
- Python: 3.11+, standard library first; any dependency goes in the tool's
  own `requirements.txt`. Every script has tests that run with `pytest`.
- Mark uncertainty explicitly: `UNKNOWN`, `UNVERIFIED`, `ASSUMPTION`,
  `CONFLICT` (two sources disagree — record both).
