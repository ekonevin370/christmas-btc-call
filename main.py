"""Entry for make.fun's "Christmas Day Bitcoin Call" bounty.

Writes one short English Bitcoin analysis ending with a concrete
Christmas Day 2026 price call to /output/entry.txt.

The call, grounded in market data as of 7 December 2026: BTC trades
near $47,000 after crashing to $40,953 over the weekend (lowest since
January 2024) and bouncing ~15%. The trigger is fear that AI advances
threaten Bitcoin's encryption; Standard Chartered cut its 2026
year-end target 40% to $60,000. Spot ETF flows are the tell: record
$5.8B of outflows in November, December already -$1.4B, though
2 December's $190M inflow ended a 10-session outflow streak. The
April 2024 halving cut new issuance to 450 BTC a day, so supply
still tightens while demand stabilises. Christmas Day call: $52,000,
range $44,000-$58,000, confidence 55%.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,000 on 7 December after a violent week, "
    "crashing to $40,953 over the weekend, its lowest since January 2024, "
    "then bouncing 15% off $41,000. The trigger was fear that AI advances "
    "threaten Bitcoin's encryption, after US agencies flagged the risk; "
    "Standard Chartered cut its 2026 year-end target 40% to $60,000. ETF "
    "flows stay the tell: November saw record $5.8B of outflows, December "
    "is already -$1.4B, though 2 December's $190M inflow ended a "
    "10-session outflow streak. Supply still tightens: the April 2024 "
    "halving cut new issuance to 450 BTC a day. The bounce holds if ETF "
    "selling keeps fading; a fresh quantum headline or renewed IBIT "
    "redemptions breaks $41,000, opening $35,000. Christmas Day call: "
    "$52,000, range $44,000-$58,000. Confidence: 55%."
)

ENTRY_FILENAME = "entry.txt"

# Gate: /output/entry.txt must be UTF-8 text of 1 to 800 characters.
MAX_CHARS = 800


# Headline call must sit inside the stated range.
HEADLINE_PRICE = 52000
RANGE_LOW = 44000
RANGE_HIGH = 58000


def main() -> None:
    if not RANGE_LOW <= HEADLINE_PRICE <= RANGE_HIGH:
        raise ValueError("headline price is outside the stated range")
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
