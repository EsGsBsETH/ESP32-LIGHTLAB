---
name: circuit-verification
description: Independently review electrical calculations, power budget, GPIO assignments, wiring and component compatibility, and write a review record that never approves. Use when a design document is READY_FOR_REVIEW or before any hardware is powered.
---

# Circuit verification

An independent check of the design, done by someone (the `safety-reviewer`
agent) who did not write it. The reviewer re-derives results from sources
instead of trusting the design's own numbers. The outcome is a review record;
**the reviewer never approves**. Approval is a human signature.

## Inputs

| Input | Required |
|---|---|
| Documents under review, at a specific git commit | yes |
| Their cited sources (datasheets, component records) | yes |
| `design/requirements.md` | yes |

## Review areas (all required for a full review)

1. **Electrical calculations** — recompute every CALC block from its cited
   inputs. Check units, formulas, worst case, and that each input really is
   what the cited page says.
2. **Power requirements** — load list complete (LEDs, ESP32 incl. Wi-Fi peaks,
   peripherals); PSU rating and margin; firmware-dependent caps identified as
   such.
3. **GPIO assignments** — each pin against the constraint table (flash,
   strapping, input-only, ADC2/Wi-Fi, boot behaviour, voltage limits);
   `config.h` matches the pin map.
4. **Wiring** — connection table vs pin map vs diagram vs KiCad nets; gauges
   and fuses vs electrical design; common ground; polarity.
5. **Component compatibility** — voltages, logic levels, current ratings,
   timing, connectors, between every connected pair, using component
   records; any `null` spec that the check depends on is a blocking finding.
6. **Hazards** — fire/heat, short circuits, battery or mains involvement,
   enclosure and mounting.

## Procedure

1. Record the commit hash reviewed and the exact file list.
2. For each area, write findings with severity:
   - `BLOCKER` — unsafe, wrong, or relies on missing/unverified data.
   - `MAJOR` — must be fixed before build.
   - `MINOR` — improvement.
   - `NOTE` — observation.
3. Any value that cannot be traced to a source is a `BLOCKER`.
4. Set the record's status to `CHANGES_REQUESTED` if any BLOCKER or MAJOR
   exists, else `READY_FOR_HUMAN_SIGNOFF`.

## Output

`verification/reviews/<YYYY-MM-DD>-<scope>.md` (template file arrives in
milestone 6):

```markdown
# Review: <scope>
Commit: <hash> · Reviewer: safety-reviewer (AI) · Date: <date>
Files: <list>
Areas covered: calculations | power | GPIO | wiring | compatibility | hazards
Status: CHANGES_REQUESTED | READY_FOR_HUMAN_SIGNOFF

## Findings
| ID | Area | Severity | Finding | Evidence | Required action |

## Recomputed values
| CALC | Design value | Reviewer value | Match |

## Unverified items (blocking approval)

## Human sign-off
Approved by: ______  Date: ______  (filled in by a human only)
Bench checks performed by a human: ______
```

## Validation

- [ ] Reviewer did not author the reviewed documents.
- [ ] Every area in scope is covered or explicitly marked "not in scope".
- [ ] Every finding cites evidence (file + line/section, datasheet page).
- [ ] Status is never `APPROVED`; the sign-off block is left empty.
- [ ] Unverified hardware or `null` specs appear under "Unverified items".
