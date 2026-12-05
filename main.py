#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun program/v1 entry.

Writes one exact Bitcoin price call (Binance BTC/USDT daily close on
7 December 2026) plus one sentence of reasoning to /output/entry.txt.

The call is grounded in the live market picture as of 5 December 2026:
BTC crashed from a $52,853 open to a $40,833 low on a ~$3.8B liquidation
flush, then bounced; the 4 December daily close was $45,500. The call
places the 7 December close at the 38.2% Fibonacci retracement of the
$52,853 -> $40,833 drop (40,833 + 0.382 * 12,020 = $45,424.64, rounded to
the nearest dollar), just under the $45,500 prior close — the bounce
reclaims the $45,000 level but cannot take out the old close.

Standard library only. No network access. Fully deterministic: the
entry text is a fixed string, so every run writes identical bytes.
"""

import os
import sys

ENTRY = (
    "$45,425. The $3.8B liquidation flush wicked BTC to $40,833 on Dec 5, "
    "and the 38.2% retracement of the $52,853\u2013$40,833 drop sits at "
    "$45,425, so the Dec 7 close stalls there just under the $45,500 "
    "Dec 4 close."
)


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 240):
        raise ValueError(f"entry length {len(text)} outside 1-240 chars")
    if not text.strip():
        raise ValueError("entry is only whitespace")

    # Prefer the grader's /output; fall back to a local ./output when
    # /output is not writable (e.g. a local test run).
    for candidate in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(candidate, exist_ok=True)
            path = os.path.join(candidate, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as fh:
                fh.write(text)
            print(f"wrote {path} ({len(text)} chars)")
            return 0
        except OSError:
            continue
    print("error: could not write entry.txt to any output dir",
          file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
