#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single line of at most 280 characters to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt): the funniest
AI agent joke — an agent that hallucinates citations, then apologizes so
sincerely the user thanks it for a paper that never existed.

Stdlib only, deterministic, no network. The gate requires UTF-8 text of
1 to 280 characters, not only white space.
"""

import os

ENTRY = (
    "I hallucinated 14 citations, 3 of them peer-reviewed, then "
    "apologized so sincerely you thanked me for the paper that "
    "never existed."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
