from captions import Segment, format_timestamp, parse_vtt, timestamp_url, transcript_markdown
from hardware import hardware_timestamps, scan

MANUAL_VTT = """WEBVTT
Kind: captions
Language: en

00:00:01.000 --> 00:00:04.000
Today we wire WS2812B LEDs to an ESP32.

00:00:04.500 --> 00:00:08.000
Use a 330 ohm resistor &amp; a 1000uF capacitor.

01:02:03.250 --> 01:02:05.000
The supply is 5V, 10A.
"""

# Shape of YouTube auto captions: rolling repeats and inline word timings.
AUTO_VTT = """WEBVTT
Kind: captions
Language: en

00:00:00.000 --> 00:00:02.000 align:start position:0%
so<00:00:00.500><c> first</c><00:00:01.000><c> connect</c>

00:00:02.000 --> 00:00:02.010 align:start position:0%
so first connect


00:00:02.010 --> 00:00:04.000 align:start position:0%
so first connect
the<00:00:02.500><c> level</c><00:00:03.000><c> shifter</c>

00:00:04.000 --> 00:00:06.000 align:start position:0%
the level shifter
"""


def test_parse_manual_vtt():
    segs = parse_vtt(MANUAL_VTT)
    assert [s.text for s in segs] == [
        "Today we wire WS2812B LEDs to an ESP32.",
        "Use a 330 ohm resistor & a 1000uF capacitor.",
        "The supply is 5V, 10A.",
    ]
    assert segs[0].start == 1.0
    assert segs[2].start == 3723.25


def test_parse_auto_vtt_dedupes_rolling_lines_and_strips_tags():
    segs = parse_vtt(AUTO_VTT)
    assert [s.text for s in segs] == ["so first connect", "the level shifter"]
    assert segs[1].start == 2.01


def test_timestamps_and_urls():
    assert format_timestamp(3723.9) == "01:02:03"
    assert timestamp_url("https://www.youtube.com/watch?v=abcdefghijk", 62.7) == \
        "https://www.youtube.com/watch?v=abcdefghijk&t=62s"
    md = transcript_markdown([Segment(5, 6, "hi")], "https://www.youtube.com/watch?v=abcdefghijk")
    assert md == "- [00:00:05](https://www.youtube.com/watch?v=abcdefghijk&t=5s) hi\n"


def test_scan_finds_parts_components_and_claims():
    findings = scan(parse_vtt(MANUAL_VTT))
    parts = {f.text for f in findings if f.kind == "part"}
    comps = {f.meaning for f in findings if f.kind == "component"}
    claims = {f.text for f in findings if f.kind == "claim"}
    assert {"WS2812B", "ESP32"} <= parts
    assert {"resistor", "capacitor"} <= comps
    assert {"330 ohm", "1000uF", "5V", "10A"} <= claims
    # Nothing is ever auto-identified.
    assert {f.status for f in findings} <= {"PROBABLE", "UNKNOWN", "UNVERIFIED"}


def test_scan_avoids_plain_number_false_positives():
    findings = scan([Segment(0, 1, "In 7450 days I watched 74 videos about LM and cap")])
    assert [f for f in findings if f.kind == "part"] == []
    assert [f for f in findings if f.kind == "claim"] == []


def test_scan_level_shifter_and_74_series():
    findings = scan([Segment(0, 1, "a 74AHCT125 level shifter")])
    assert any(f.text == "74AHCT125" and f.status == "PROBABLE" for f in findings)
    assert any(f.meaning == "level shifter" and f.status == "UNKNOWN" for f in findings)


def test_hardware_timestamps_spacing():
    segs = [Segment(t, t + 1, "5V") for t in (0, 3, 12, 30)]
    assert hardware_timestamps(scan(segs), min_gap=10) == [0, 12, 30]
