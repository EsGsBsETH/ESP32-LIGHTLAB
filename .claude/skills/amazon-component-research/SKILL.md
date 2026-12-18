---
name: amazon-component-research
description: Record an exact product from an Amazon listing in the component database, with manufacturer, model number and electrical specs, never inventing missing values. Use when the user supplies an Amazon link or asks to compare or check listed parts.
---

# Amazon component research

Amazon listings are often incomplete, inconsistent or wrong. The job is to
capture *exactly what the listing and linked documents say*, find the real
manufacturer data where possible, and make every gap visible.

## Inputs

| Input | Required | Notes |
|---|---|---|
| Amazon product URL | yes | Supplied by the user. Keep the ASIN. |
| Role in the project | no | e.g. "LED strip candidate", "PSU candidate". |

## Procedure

1. **Read the listing** (title, bullet points, technical details table,
   product description, images with spec text, Q&A only as a hint). Record
   the retrieval date. If the page cannot be read, stop and ask the user to
   paste the listing text or screenshots; do not reconstruct it.
2. **Extract identity**: ASIN, brand/seller, manufacturer (if different),
   exact model / part number, variant chosen (length, density, colour,
   voltage). Many listings bundle variants: record which one the user means,
   or mark it `OPEN` and ask.
3. **Extract specifications** into the record. For each value keep:
   `value`, `unit`, `source` (`listing:bullets`, `listing:image-3`,
   `datasheet:<file>#p<n>`), and `confidence` (`stated` / `derived`).
   A value that appears nowhere is `null` with `source: none-found`.
4. **Find the manufacturer datasheet** for the chip or module (e.g. the LED
   IC, the PSU model). Save it to `sources/datasheets/` and run the
   `datasheet-analysis` skill. When listing and datasheet disagree, record
   both and set `CONFLICT`.
5. **Assess compatibility** with the current requirements (only against
   `ANSWERED` items). Set `compatibility.status` to one of:
   `UNASSESSED`, `INSUFFICIENT_DATA`, `CANDIDATE`, `INCOMPATIBLE`,
   `READY_FOR_REVIEW`. Never `APPROVED`.
6. **Validate** the record with the schema validator (milestone 4:
   `tools/components/validate.py`).

## Output

`sources/amazon/<asin>.yaml` (schema arrives in milestone 4). Minimum shape:

```yaml
asin: B0XXXXXXX
url: https://www.amazon.<tld>/dp/B0XXXXXXX
retrieved: 2026-12-18
title_verbatim: "..."
brand: ...
manufacturer: null        # if not stated
model_number: null        # exact, never guessed
variant: { ... }
category: led-strip | led-matrix | psu | level-shifter | wire | connector | fuse | controller | other
specs:
  supply_voltage: { value: 5, unit: V, source: "listing:bullets", confidence: stated }
  max_current:    { value: null, unit: A, source: none-found }
datasheets: [ sources/datasheets/<file>.pdf ]
certifications: { value: null, source: none-found }
conflicts: []
compatibility: { status: UNASSESSED, notes: "", reviewed_by: null }
```

## Validation

- [ ] `model_number` is exactly as printed, or `null`. Never inferred from
      a similar product.
- [ ] Every non-null spec has a `source`. Every missing spec is `null`.
- [ ] Values derived by calculation (e.g. W from V×A) say `confidence: derived`
      and show the inputs.
- [ ] Marketing terms ("waterproof", "high power") are not translated into
      numbers (e.g. "waterproof" is not "IP67" unless IP67 is stated).
- [ ] Compatibility status is never `APPROVED`.
- [ ] Certifications (CE, UL, etc.) are recorded only when stated, and are
      flagged `UNVERIFIED` (listings can claim marks falsely).

## Do not

- Do not fill specs from "typical" values of the same chip family.
- Do not rely on customer reviews for electrical values.
- Do not choose a component for the user; present candidates with gaps.
