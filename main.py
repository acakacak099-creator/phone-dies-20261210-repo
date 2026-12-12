#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest.

Writes one funny line about the moment a phone dies at 1% battery
to /output/entry.txt. Stdlib only, deterministic.
"""

import os

LINE = (
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 chars.
    # This line is 133 chars: the 1% moment, the goodbye text typed
    # one letter per second, and a surprise turn on the last words.
    "My phone hit 1% and typed 'I love you' one letter per second "
    "\u2014 it died on 'I lo', which is still the most honest text "
    "I've ever sent."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(path)


if __name__ == "__main__":
    main()
