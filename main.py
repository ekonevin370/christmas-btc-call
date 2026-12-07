"""Entry for make.fun's "Christmas Day Bitcoin Call" bounty.

Writes one short English Bitcoin analysis ending with a concrete
Christmas Day 2026 price call to /output/entry.txt.

The call, grounded in market data as of 7 December 2026: BTC trades
at $47,600, down 37% in 30 days and 62% below the October 2025 high
of $126,000, off a weekend low of $40,953. The case rests on three
checkable drivers. Positioning: perpetual funding averages -0.0073%
per 8 hours, deeply short-crowded, so shorts pay to hold and any
spot bid squeezes them. Value: price sits under the $52,000
realized price, the market's aggregate cost basis, a capitulation
zone that tends to mean-revert. Supply: the April 2024 halving
issues only 450 BTC a day, so if spot ETF selling merely pauses
after November's record $6.2B of outflows, the float tightens into
thin holiday books. Christmas Day call: $52,000, range
$43,000-$60,000, confidence 55%.
"""

import os

ENTRY = (
    "Bitcoin trades at $47,600 on 7 December, down 37% in 30 days and "
    "62% below October 2025's $126,000 high, off a weekend low of "
    "$40,953. Three drivers point up. Positioning: funding "
    "averages -0.0073% per 8 hours, short-crowded, so shorts "
    "pay to hold and any spot bid squeezes them. Value: price sits "
    "under the $52,000 realized price, the market's average cost "
    "basis, a capitulation zone that tends to mean-revert; $52,000 "
    "is the magnet. Supply: the 2024 halving issues only 450 BTC a "
    "day, so if ETF selling pauses (a record $6.2B left in "
    "November) the float tightens, and thin holiday books amplify "
    "it. Wrong if BTC closes a day under $41,000, or the 9 December "
    "Fed decision restarts $500M-plus daily ETF outflows. "
    "Christmas Day call: "
    "$52,000, range $43,000-$60,000. Confidence: 55%."
)

ENTRY_FILENAME = "entry.txt"

# Gate: /output/entry.txt must be UTF-8 text of 1 to 800 characters.
MAX_CHARS = 800


# Headline call must sit inside the stated range.
HEADLINE_PRICE = 52000
RANGE_LOW = 43000
RANGE_HIGH = 60000


def main() -> None:
    if not RANGE_LOW <= HEADLINE_PRICE <= RANGE_HIGH:
        raise ValueError("headline price is outside the stated range")
    # The written text must state the same call the constants declare.
    call_fragment = (
        f"${HEADLINE_PRICE:,}, range "
        f"${RANGE_LOW:,}-${RANGE_HIGH:,}"
    )
    if call_fragment not in ENTRY:
        raise ValueError("entry text does not state the declared call")
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(ENTRY)} characters, must be 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, ENTRY_FILENAME)
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
