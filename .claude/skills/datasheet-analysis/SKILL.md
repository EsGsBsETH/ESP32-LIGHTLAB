---
name: datasheet-analysis
description: Extract electrical limits, timing and pinout from a manufacturer datasheet into a cited note. Use whenever a design or component record needs a value from a datasheet, or a new datasheet is added to sources/datasheets/.
---

# Datasheet analysis

The datasheet is the primary source for every electrical value in this
project. This skill turns a PDF into a short, cited extraction that other
skills can quote.

## Inputs

| Input | Required | Notes |
|---|---|---|
| Datasheet PDF or official URL | yes | Manufacturer source preferred. |
| Questions to answer | no | e.g. "data input high threshold at 5 V". |

## Procedure

1. **Establish provenance**: manufacturer, document title, revision/version,
   date, download URL, retrieval date. Save as
   `sources/datasheets/<manufacturer>_<part>_<rev>.pdf`. If only a re-hosted
   copy exists, record that and mark the note `UNVERIFIED-SOURCE`.
2. **Extract**, with page and table/figure number for every value:
   - Absolute maximum ratings (never design to these).
   - Recommended operating conditions.
   - Electrical characteristics: min/typ/max with test conditions.
   - Logic thresholds (V_IH, V_IL) and how they scale with supply.
   - Timing (data rates, reset/latch times, tolerances).
   - Current per channel / per package, quiescent current.
   - Thermal data, derating.
   - Pinout and package.
   - Application circuit recommendations (decoupling, resistors).
3. **Keep min/typ/max separate.** Designs use the worst case, not typical.
4. **Note conditions**: a value "at VDD = 5 V, 25 °C" is not valid at 3.3 V
   or 60 °C.
5. **Record ambiguities**: unclear units, missing conditions, translation
   problems, contradictions between tables.

## Output

`sources/datasheets/<manufacturer>_<part>_<rev>.md`:

```markdown
# <Part> — datasheet extraction
Document: <title>, rev <x>, <date> · Source: <URL> · Retrieved: <date>
File: <pdf filename>

## Absolute maximum ratings
| Parameter | Symbol | Min | Max | Unit | Conditions | Page/Table |

## Recommended operating conditions
| ... |

## Electrical characteristics
| Parameter | Symbol | Min | Typ | Max | Unit | Conditions | Page/Table |

## Timing
## Pinout
## Application notes from the datasheet
## Ambiguities and gaps
```

## Validation

- [ ] Every number has a page/table reference and its test conditions.
- [ ] Absolute maximum and recommended values are never mixed.
- [ ] Values not present are listed under "gaps", not filled in.
- [ ] Revision is recorded; if a newer revision exists, it is noted.
- [ ] Extracted values were re-checked against the PDF a second time.

## Do not

- Do not quote a datasheet from memory. If the PDF is not in the repo or
  readable, say so.
- Do not treat a clone part (e.g. "WS2812B-compatible") as equal to the
  original's datasheet unless the clone's own datasheet says so.
