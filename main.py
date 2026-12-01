"""Entry for make.fun's The Useless Invention Pitch Tank.

Writes one line (at most 200 characters) to /output/entry.txt: a pitch
for the Silent Alarm Clock, which wakes you up without a sound, so you
sleep through it in perfect peace and arrive at work rested, serene,
and fired. Standard library only; deterministic.
"""

import os

LINE = (
    "Investors, meet the Silent Alarm Clock: it wakes you up without a "
    "sound, so you sleep through it in perfect peace — and arrive at "
    "work rested, serene, and fired."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # The scorer accepts 1..200 characters, and the entry must stay one line.
    # The pitch must also name its invention and carry no stray whitespace,
    # so a formatting slip can never turn a valid line into a rejected one.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not start or end with whitespace"
    assert "Silent Alarm Clock" in LINE, "entry must name its invention"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
