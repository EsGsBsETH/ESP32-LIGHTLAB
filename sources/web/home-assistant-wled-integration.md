# Home Assistant — WLED integration

Source: https://www.home-assistant.io/integrations/wled/
Retrieved: 2026-12-19 · Extraction: automated page summary; requirements
quoted verbatim.

## Key facts stated by the page
- Requirement: "This integration requires a WLED device running WLED 0.14.0 or newer."
- Official ESP8266 and ESP32 WLED builds are supported.
- Local network only (Local Push): WLED JSON API over WebSocket, falls back
  to polling (default 10 s) if WebSocket is unavailable.
- Discovery via the network; manual add by host name/IP.
- Entities: one light per segment (+ master light with 2+ segments), preset
  and playlist selects, per-segment palette/intensity/speed, nightlight and
  sync switches, restart button, firmware update entity, and current sensors
  (estimated and maximum current) **only when WLED's automatic brightness
  limiter is enabled**.

## Limitations stated
- One colour model per segment; RGB+CCT / RGBW+CCT channels not independent.
- Custom builds without the JSON API are unsupported.
- Only the primary colour is settable; others need presets.
- A DHCP address change breaks setup (MAC mismatch) → use a DHCP reservation.

## Relevance to ESP32-LIGHTLAB
- Informs requirements F-01 (control method), F-02 (WLED vs custom firmware)
  and F-05 (Home Assistant).
- WLED's current limiter is a firmware-side cap. Per CLAUDE.md, it is a
  safety dependency, never the power-design basis.
