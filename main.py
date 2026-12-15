"""Bitcoin Next Friday: One Number, One Reason.

Writes a single exact Bitcoin USD price call for next Friday
(18 December 2026) plus the one reason behind it, to /output/entry.txt.

The call was set on 15 December 2026, grounded in that morning's market:
Bitcoin was trading near $45,700, down about 4% in 24 hours after breaking
below $46,000, with roughly $463M of liquidations in a day, about 85% of
them longs, and the Fear and Greed gauge at 5 (extreme fear). The call is
for a modest relief bounce, not a trend reversal: the flush cleared
leveraged longs, leaving room for price to retrace toward the $47,500
level traded on 13 December before Friday.

Deterministic and offline: no network, no inputs, no randomness.
"""

import os

# One exact price for next Friday (18 December 2026) and the single reason.
ENTRY = (
    "Bitcoin $47,100 next Friday: $463M of mostly-long liquidations "
    "flushed leveraged longs below $46,000, clearing the way for a "
    "relief bounce toward $47,500."
)


def main() -> None:
    text = ENTRY.strip()
    if not text or len(text) > 160:
        raise SystemExit("entry must be 1-160 characters")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
