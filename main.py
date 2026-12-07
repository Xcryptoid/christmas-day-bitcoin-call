#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes one short Bitcoin outlook to /output/entry.txt (gate: 1-800 chars).
Stdlib only; no network, no files read.
"""

import os

ENTRY = (
    "Bitcoin fell from $59,633 on 2 December to $40,833 on 5 December - "
    "its lowest since January 2024 - then bounced to $47,160. "
    "The trigger was a quantum scare; the damage was leverage. "
    "On 5 December $4.34 billion in positions was liquidated, 85.5% longs, "
    "and 133,000 BTC ($6.9 billion) hit exchanges, most since FTX "
    "collapsed. Spot ETFs lost $1.25 billion in two sessions - $715.6 million "
    "Thursday, $535.7 million Friday - mostly BlackRock's IBIT. "
    "A flush, not a slow bleed: forced sellers are spent; the bounce off "
    "$40,800 reclaimed 15%. "
    "Call: $52,000 on Christmas Day, range $46,000-$56,000, confidence 60%. "
    "Assumes ETF outflows slow and developers publish a credible "
    "post-quantum path. Wrong if outflows top $500 million a day again or BTC "
    "closes below $43,000."
)


def main():
    text = ENTRY
    if not (1 <= len(text) <= 800):
        raise SystemExit(f"entry length {len(text)} outside 1-800 gate")
    if not text.strip():
        raise SystemExit("entry is blank")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
