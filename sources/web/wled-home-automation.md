# WLED knowledge base — Home automation

Source: https://kno.wled.ge/advanced/home-automation/
Retrieved: 2026-12-19 · Extraction: automated page summary; quoted items verbatim.

## Key facts stated by the page
- WLED can be integrated through its JSON (preferred), HTTP, UDP and MQTT APIs.
- Home Assistant: native WLED integration, usually auto-discovered via mDNS.
- Caveat: WLED devices are "not supported by Home Assistant 2022.2 or later if
  a CCT bus is configured"; workaround: enable "Calculate CCT from RGB".
- Advanced control from Home Assistant via `rest_command` POSTs to
  `http://<ip>/json/state` (custom palettes, AudioReactive toggle, all
  segments at once, multiple colours).
- MQTT is described as "not recommended" and has no autodiscovery
  (example topics `wled/all`, `wled/all/col`, `wled/all/api`).
- openHAB 3 has a native binding.

## Relevance to ESP32-LIGHTLAB
- If WLED is chosen (F-02), Home Assistant integration needs no custom
  firmware; JSON API is the preferred interface.
- If CCT/white-tunable LEDs are chosen (B-02), check the CCT caveat above
  against the then-current Home Assistant and WLED versions.
