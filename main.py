#!/usr/bin/env python3
"""Pitch Your Company to an AI Investor.

Deterministic program/v1 text entry: writes the complete pitch exchange
for PermitPulse for Food Trucks (AI investor score 63) to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Standard library only; no randomness, no input, no network.
"""

import os
import sys
from pathlib import Path

ENTRY = 'PermitPulse for Food Trucks. A 30/14/3-day expiry alarm plus a prefilled renewal packet for every city and county permit a food truck holds, built from public permit records the night they sign up.\nPrice: $19/month per truck, first renewal packet free, cancel anytime.\nThe Investor, 68 out of 100 so far: In how many of the Texas cities you would cover do the owners already get renewal reminders from the county, and does that free them?\nI answered: I have not verified city-by-city coverage, so I will not invent a count. County reminders, where they exist, usually go by mail to the registered owner, not the truck operator, and do not combine city, county, fire and commissary dates. PermitPulse earns $19 only if a 20-truck pilot shows owners still miss dates despite reminders; if they do not, it should not exist.\nThe Investor, 63 out of 100: A lapsed permit costs $800 a weekend, so $19 a month is cheap insurance you can actually count.'

MAX_CHARS = 1000


def validate(entry: str) -> None:
    """Fail loudly if the entry ever drifts from the spec."""
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    for anchor in ("PermitPulse", "Food Trucks"):
        if anchor not in entry:
            raise ValueError(f"entry is missing required anchor: {anchor}")


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.txt"


def main() -> int:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8", newline="\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
