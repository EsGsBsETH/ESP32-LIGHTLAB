# sources/

Raw and extracted material, one subfolder per source type. Designs cite these
files; they never cite memory.

- `youtube/` one folder per video: `metadata.json`, captions, `frames/`,
  `notes.md` (timestamps + URL on every claim). Pipeline: milestone 3.
- `amazon/` one YAML record per exact product, validated against a schema.
  Missing specifications stay `null`. Milestone 4.
- `datasheets/` manufacturer PDFs plus a `<part>.md` extraction with page
  references.
