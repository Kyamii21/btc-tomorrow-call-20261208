#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's BTC price call to /output/entry.txt.
One direction, one target, one catalyst, one exact invalidation.
Standard library only; no network access; reads nothing outside the repo.
"""

import os

CALL = (
    "Tomorrow BTC rallies to $50,000 as the Anthropic-OpenAI clarification "
    "keeps unwinding the quantum-panic selloff and short covering extends "
    "the oversold bounce off Saturday's $40,875 low. "
    "The call is dead if BTC trades below $45,000."
)


def main() -> int:
    # Gate check: the entry must be 1-400 chars of non-whitespace UTF-8 text.
    if not (1 <= len(CALL) <= 400) or not CALL.strip():
        raise SystemExit("call text fails the 1-400 character gate")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
