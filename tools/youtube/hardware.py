"""Find hardware mentions and electrical claims in transcript segments.

This is a *candidate finder*, not an identifier. Nothing found here is ever
marked IDENTIFIED: a transcript (especially auto-generated) can mishear part
numbers. A human or Claude must confirm each candidate against the frames
and a datasheet.

Statuses produced:
- PROBABLE: text matches a known part family pattern (e.g. "WS2812B").
- UNKNOWN:  a component type is mentioned without a model ("a level shifter").
Electrical claims (a number with a unit) are always UNVERIFIED.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from captions import Segment

# Known part-family patterns relevant to ESP32 LED projects. Matching one only
# means "this family was probably mentioned", never that the exact part is known.
KNOWN_PARTS: dict[str, str] = {
    r"\bWS28\d{2}[A-Z]?\b": "addressable LED IC (WorldSemi WS28xx family)",
    r"\bSK68\d{2}\b|\bSK9822\b": "addressable LED IC (SK68xx/SK9822 family)",
    r"\bAPA10[0-9]\b": "addressable LED IC (APA10x family)",
    r"\bTM18\d{2}\b": "LED driver IC (TM18xx family)",
    r"\bESP32(?:-[A-Z0-9]+)*\b|\bESP8266\b": "Espressif microcontroller/module",
    r"\bWROOM(?:-\d+[A-Z]*)?\b": "Espressif module",
    r"\b74[A-Z]{1,4}\d{2,3}\b": "74-series logic IC (often a level shifter)",
    r"\bSN74[A-Z0-9]+\b": "74-series logic IC",
    r"\bTXS0\d{3}\b|\bTXB0\d{3}\b": "level translator IC",
    r"\bIRLZ?\d{2,3}[A-Z]?\b|\bIRF\d{3,4}[A-Z]?\b": "MOSFET",
    r"\bAMS1117\b|\bLM\d{3,4}\b|\bMP\d{4}\b": "regulator / power IC",
    r"\bINMP441\b|\bMAX\d{4,5}\b": "sensor / audio IC",
    r"\bHUB75\b": "LED matrix panel interface",
    r"\bWLED\b": "firmware (WLED)",
    r"\bFastLED\b|\bNeoPixel\b|\bAdafruit[_ ]NeoPixel\b": "LED library/product name",
}

COMPONENT_WORDS: dict[str, str] = {
    r"\blevel[ -]?shift(?:er|ing)?\b|\blogic level converter\b": "level shifter",
    r"\bpower supply\b|\bPSU\b|\bpower adapter\b|\bpower brick\b": "power supply",
    r"\bresistors?\b": "resistor",
    r"\bcapacitors?\b": "capacitor",
    r"\bfuse\b": "fuse",
    r"\bmosfet\b|\btransistor\b": "transistor/MOSFET",
    r"\bbuck(?: converter)?\b|\bstep[ -]down\b|\bregulator\b": "voltage converter/regulator",
    r"\bdiode\b": "diode",
    r"\bconnector\b|\bJST\b|\bterminal block\b|\bwago\b": "connector",
    r"\bwire\b|\bcable\b|\bAWG\b|\bgauge\b": "wire/cable",
    r"\bLED strips?\b|\bpixels?\b|\bmatrix\b|\bpanel\b": "LED strip/panel",
    r"\brelay\b": "relay",
    r"\bmicrophone\b|\bmic\b|\bsensor\b|\bPIR\b|\bbutton\b|\bencoder\b": "input/sensor",
    r"\bbreadboard\b|\bperfboard\b|\bPCB\b": "board/prototyping",
}

# A number followed by an electrical unit. Handles "5V", "5 volts", "60mA",
# "330 ohm", "1000uF", "2.5 amps", "100 W".
_UNIT = (
    r"(?:k?V\b|volts?\b|m?A\b|milliamps?\b|amps?\b|amperes?\b|k?W\b|watts?\b|"
    r"k?(?:ohms?|Ω)\b|[uµnp]F\b|microfarads?\b|AWG\b|mm2\b|mm²|LEDs?/m\b|"
    r"LEDs? per met(?:er|re)\b)"
)
CLAIM_RE = re.compile(rf"\b(\d+(?:[.,]\d+)?)\s?{_UNIT}", re.IGNORECASE)


@dataclass(frozen=True)
class Finding:
    kind: str  # "part" | "component" | "claim"
    text: str  # the matched text
    meaning: str  # family / component type / unit claim
    status: str  # PROBABLE | UNKNOWN | UNVERIFIED
    start: float
    context: str


def scan(segments: list[Segment]) -> list[Finding]:
    findings: list[Finding] = []
    for seg in segments:
        text = seg.text
        for pattern, meaning in KNOWN_PARTS.items():
            for m in re.finditer(pattern, text, re.IGNORECASE):
                findings.append(
                    Finding("part", m.group(0), meaning, "PROBABLE", seg.start, text)
                )
        for pattern, meaning in COMPONENT_WORDS.items():
            for m in re.finditer(pattern, text, re.IGNORECASE):
                findings.append(
                    Finding("component", m.group(0), meaning, "UNKNOWN", seg.start, text)
                )
        for m in CLAIM_RE.finditer(text):
            findings.append(
                Finding("claim", m.group(0), "electrical value", "UNVERIFIED", seg.start, text)
            )
    return findings


def hardware_timestamps(findings: list[Finding], min_gap: float = 10.0) -> list[float]:
    """Timestamps worth a frame: part/claim mentions, at least min_gap apart."""
    times = sorted({f.start for f in findings if f.kind in ("part", "claim")})
    out: list[float] = []
    for t in times:
        if not out or t - out[-1] >= min_gap:
            out.append(t)
    return out
