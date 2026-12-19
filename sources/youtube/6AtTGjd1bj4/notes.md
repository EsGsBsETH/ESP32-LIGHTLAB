# WLED mit 12 V & 24 V / Controller und ESP 32

Source: https://www.youtube.com/watch?v=6AtTGjd1bj4 · Channel: Dies & Das · Uploaded: 2024-04-20 · Retrieved: 2026-12-19
Language: German · Captions: auto-generated (de-orig) · Duration: 00:35:48

**Status: REVIEWED BY CLAUDE (transcript + frames), 2026-12-19. Not verified against datasheets.**
Electrical values below are the presenter's statements. None may be used in a design until checked against a datasheet (CLAUDE.md rule 2). Auto-captions mishear terms; the "Level Shifter" and "DC-DC-Wandler" are mixed up in speech at times (the presenter corrects himself [00:21:50](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=1310s)).
Automatic candidate list: `notes.auto.md`, `findings.json`.

## Summary

Shows two ways to run WLED-controlled addressable LED strips at 12 V or 24 V instead of 5 V, to reduce voltage-drop problems on long runs:
1. A ready-made WLED controller ("Atom" controller, 5–24 V input) plus a mains power supply.
2. A self-built version: 12/24 V PSU → DC-DC buck converter to 5 V for the microcontroller, a 4-channel logic level shifter (3.3 V → 5 V) on the data line, and the 12/24 V strip powered directly from the PSU. Wired with Wago lever connectors on the desk for demonstration. An ESP8266 board is used because the presenter's ESP32 was broken; he states wiring is the same for ESP32 ([00:18:11](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=1091s)).

## Hardware observed

| Item | Status | Evidence | Timestamp |
|---|---|---|---|
| 2 × COB addressable strips, "WS2811", one 12 V and one 24 V version, brand BTF-LIGHTING | PROBABLE (IC family stated in speech, brand on packaging in frame; exact model/LED count/density not shown) | speech + frame `frames/00-05-49.jpg` | [00:04:48](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=288s), [00:05:04](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=304s) |
| "Atom" WLED controller, 5–24 V input, stated 16 A, built-in mic (sound reactive), IR, relay, 2 outputs (DAT1/DAT2) | PROBABLE (product family named, exact model not stated; AliExpress link in description) | speech | [00:05:49](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=349s), [00:06:23](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=383s), [00:06:54](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=414s), [00:11:47](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=707s) |
| Switchable 12–24 V power supply with barrel plug (for the Atom demo) | UNKNOWN (no model) | speech | [00:07:15](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=435s) |
| Lab power supply (stands in for a 12 V PSU in the DIY build) | UNKNOWN | speech | [00:15:00](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=900s) |
| DC-DC buck converter 12/24 V → 5 V, stated up to 5 A, finned metal case | UNKNOWN model (Amazon link in description) | speech + frame `frames/00-16-37.jpg` | [00:16:23](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=983s), [00:17:05](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=1025s) |
| ESP8266 dev board (substitute for ESP32), data on pin "D4" | PROBABLE (board family stated, exact board not shown) | speech | [00:18:11](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=1091s), [00:22:28](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=1348s) |
| 4-channel bidirectional logic level converter module (LV/HV, GND both sides) | UNKNOWN model (Amazon link in description) | speech + frame `frames/00-19-06.jpg` | [00:18:52](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=1132s), [00:24:00](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=1440s) |
| Wago lever connectors | UNKNOWN model | speech + frames | [00:14:45](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=885s) |
| Electrolytic capacitor (optional), relay (optional), series resistor, fuse — mentioned, not built | UNKNOWN | speech | [00:33:08](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=1988s)–[00:34:08](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=2048s) |

## Electrical claims (all UNVERIFIED)

| Claim (presenter) | Timestamp | Verify against | Status |
|---|---|---|---|
| Long 5 V runs suffer voltage drop; first symptom is colour shift (white turning yellowish after ~5 m on a 10 m run) | [00:02:26](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=146s), [00:02:54](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=174s) | strip datasheet, voltage-drop calc | UNVERIFIED |
| Remedy at 5 V: power injection mid-run and at the end | [00:03:00](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=180s) | electrical-design | UNVERIFIED |
| ESP32 boards run from 5 V via an on-board regulator; the MCU itself runs at 3.3 V | [00:01:00](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=60s) | board schematic, regulator datasheet | UNVERIFIED |
| Feeding 12 V to the ESP32 board destroys it | [00:04:09](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=249s) | board regulator datasheet (input max) | UNVERIFIED |
| Atom controller accepts 5–24 V, handles 16 A | [00:06:23](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=383s) | controller datasheet/listing | UNVERIFIED |
| On-screen: ~15 m of these COB strips can run from one controller | frame `00-06-36.jpg` (≈[00:06:36](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=396s)) | strip current, controller rating | UNVERIFIED |
| "Currents stated online and in datasheets are not correct" (strips draw less than stated) | [00:01:54](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=114s) | measurement by a human | UNVERIFIED — conflicts with our rule to design to datasheet worst case |
| PSU sizing: check datasheet current, add 20 % margin | [00:15:46](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=946s) | electrical-design | UNVERIFIED (design choice) |
| Buck converter used is rated up to 5 A, far more than needed for MCU + level shifter | [00:17:05](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=1025s) | converter datasheet | UNVERIFIED |
| Demo strip setup has 2160 LEDs | [00:18:28](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=1108s) | — | UNVERIFIED |
| Level shifter recommended for 12/24 V and long runs; 3.3 V data may not suffice "over a certain length" | [00:18:52](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=1132s), [00:19:25](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=1165s) | LED IC datasheet V_IH | UNVERIFIED |
| Lab supply reads 0.096 (spoken "Milliampere", value/unit unclear) at 12 V with 24 V strip connected | [00:30:09](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=1809s) | — | UNVERIFIED, unit unclear |
| Running a 24 V strip on 12 V only makes it dim; "the other way round would be bad" | [00:30:30](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=1830s) | strip datasheet | UNVERIFIED |
| Optional bulk capacitor: use 50 V rated electrolytic for 12/24 V (not 10 V as for 5 V builds) | [00:33:30](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=2010s) | capacitor + app note | UNVERIFIED |
| Relay must be rated for 12/24 V; series resistor and fuse as in his 5 V hardware video | [00:33:55](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=2035s), [00:34:08](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=2048s) | — | UNVERIFIED |

## Wiring / circuit details (DIY variant, as narrated)

- PSU +12 V → buck converter input +; PSU − → common negative (Wago) → buck converter input − ([00:20:26](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=1226s)–[00:21:34](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=1294s)).
- Buck converter 5 V out → MCU 5 V/VCC pin; MCU GND → common negative ([00:22:50](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=1370s)–[00:23:23](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=1403s)).
- Level shifter: LV = MCU 3V3 pin, HV = 5 V from buck converter, both GNDs to common negative; LV data input ← MCU D4; HV data output → strip data (green) ([00:24:00](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=1440s)–[00:28:30](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=1710s)).
- Strip: +12 V directly from PSU, GND to common negative, data from level shifter HV side ([00:29:00](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=1740s)).
- Strip wire colours on these BTF strips: red = +V, white = GND, green = data ([00:11:47](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=707s)–[00:12:30](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=750s)). **Do not generalise; colours vary by product.**
- He puts two negatives under one Wago slot and says not to copy that ([00:21:08](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=1268s)).
- Schematic is shown on screen from the chapter "Zusätzliche Bauteile / Der Schaltplan wird eingeblendet" ([00:33:08](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=1988s)). **No frame was extracted at that point** (frame budget used up earlier); re-run with the improved frame priority to capture it.

## Firmware / libraries used

- WLED (stock), including a sound-reactive build on the Atom controller ([00:10:30](https://www.youtube.com/watch?v=6AtTGjd1bj4&t=630s)). WLED app used for control.

## Safety concerns noticed

- Mains PSU with barrel plug and a lab supply; no mention of fusing in the DIY build actually shown (fuse only mentioned verbally at the end).
- Presenter's advice that datasheet currents are "not correct" must not override worst-case design.
- Overloaded Wago connector (acknowledged by presenter).
- Applying a higher strip voltage than rated would damage the strip (stated by presenter).

## Uncertain or unknown items

- Exact models of: strips (LED count, LEDs/m, length), Atom controller, buck converter, level shifter, PSU.
- What the "0,096" current reading was (unit spoken as mA; likely misheard or misspoken).
- Content of the on-screen schematic (not captured in frames).

## Relevance to ESP32-LIGHTLAB

- Directly relevant to requirements B-03 (5/12/24 V) and C-04/D-02: higher strip voltage reduces injection points for long runs.
- Shows the standard DIY topology we would analyse: separate 5 V rail for the ESP32 from a buck converter, common ground, level shifter on data.
- Offers a ready-made controller alternative (integrated regulator, relay, high current), relevant to F-02 (WLED) and to whether a custom PCB is needed at all.
- Description links (Amazon/AliExpress) for converter, level shifter, controller, strips: leads for amazon-component-research, not confirmed parts.
