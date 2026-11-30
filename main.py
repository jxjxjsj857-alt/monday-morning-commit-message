#!/usr/bin/env python3
"""The Monday Morning Commit Message — make.fun entry.

Writes one single-sentence git commit message explaining why production
broke on Monday morning to /output/entry.txt.

The line: Friday's 4:59pm "harmless one-liner" meets Monday's 9am traffic
and takes prod down with it — the oldest story in engineering, told in
the voice of the commit that had to explain it.
"""

import os

MESSAGE = (
    'fix: Friday\'s 4:59pm "harmless one-liner" met Monday\'s 9am traffic '
    "and took prod down with it"
)


def main() -> None:
    text = MESSAGE.strip()
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"entry must be 1-200 characters, got {len(text)}")
    if not text or text.isspace():
        raise SystemExit("entry must not be only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
