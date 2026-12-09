"""The Funniest Thing Your Phone Would Say — make.fun entry.

A deterministic program: it writes exactly one line, in the phone's own
voice, to /output/entry.txt. No network, no randomness, no wall clock,
no input files — the same bytes on every run.
"""

import os

LINE = (
    "Your passcode is your birthday, your Wi-Fi is still your ex's name, "
    "and your screen time hit 11 hours yesterday \u2014 drop me one more "
    "time and I'm texting your mom everything I know."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry is {len(LINE)} characters, gate needs 1-200")
    if not LINE.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
