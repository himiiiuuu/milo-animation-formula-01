#!/usr/bin/env python3
"""Milo Animation Formula entry: writes the formula text to /output/entry.txt."""
import os

ENTRY = (
    "MILO LOCK — paste this block verbatim at the head of every scene prompt: "
    "'Milo, a small orange tabby cat, amber eyes, white chest patch, slightly torn "
    "left ear, red scarf; same proportions, same coat pattern in every shot.' "
    "WORKFLOW: 1) Build each scene prompt as LOCK + action + camera. "
    "2) Generate with fixed seed 42, one model (Pika 2.2), 16:9, 24 fps, 5 s per clip. "
    "3) Keep the first good take; re-roll only the action line, never the lock. "
    "4) Grade every clip to one LUT: teal-blue rainy night, warm amber lantern light, "
    "soft film grain. SCENES: 1) Milo shelters under a dripping awning, rain streaking "
    "the lens. 2) He follows a faint glow down the alley, paws splashing puddles. "
    "3) He nudges a paper lantern; it lights and the rain turns gold. "
    "SOUND LOCK: same rain loop at -18 dB, low strings, lantern hum at 220 Hz, "
    "no dialogue — only Milo's soft purr at the end. "
    "Twist: the lantern was lit by Milo's own reflection all along."
)


def main():
    text = ENTRY.strip()
    encoded = text.encode("utf-8")
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"entry must be 1-1000 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip check: what the grader reads must be exactly what we wrote.
    with open("/output/entry.txt", "rb") as f:
        assert f.read() == encoded, "entry.txt round-trip mismatch"


if __name__ == "__main__":
    main()
