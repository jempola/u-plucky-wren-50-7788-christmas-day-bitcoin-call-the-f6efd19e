#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes a short, evidence-based Bitcoin outlook ending with a concrete
Christmas Day 2026 price call to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt).

Stdlib only, deterministic, offline. The analysis is a fixed string:
the same bytes on every run. Figures are grounded in market data as of
7 December 2026 (price, ETF flows, liquidations, funding rates).
"""

import os

ENTRY = (
    "Bitcoin trades near $47,000 on 7 December after a brutal washout: "
    "from above $61,000 to $40,782 on 6 December, its lowest since "
    "January 2024 and 63% below October 2025's record above $126,000. "
    "The trigger: fear over encryption standards plus forced selling, "
    "$7.96 billion of leveraged positions liquidated in 48 hours, "
    "while US spot ETFs lost $1.8 billion in five days to 4 December, "
    "a ten-session outflow streak. Yet funding stayed neutral and spot "
    "volume ran below average: a leveraged flush, not capitulation. "
    "Post-halving issuance is only ~450 BTC a day, and buyers stepped "
    "in fast above $41,000. Christmas Day call: $54,000, range "
    "$46,000-$60,000, confidence 55%. Wrong if ETF outflows stay "
    "above $500 million a day or $40,782 breaks: then $35,000."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
