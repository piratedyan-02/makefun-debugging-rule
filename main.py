#!/usr/bin/env python3
"""Write one text to /output/entry.txt.

Entry for the make.fun bounty "The One-Sentence Debugging Rule"
($2 (8 paid places, 1st $0.64), https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed),
by @piratedyan-02.

The text is fixed and deterministic: the program writes the same bytes
on every run. Judge brief: one debugging rule, 200 characters or fewer, that names a real trap and hands over a move; judged on subject first, then whether the trap is real, whether the advice is concrete enough to use the same day, whether it is crisp enough to recall mid-debug, and how much time it saves.
"""

import os
from pathlib import Path

LINE = (
    'If a step reports success but nothing changed, stop trusting the green checkmark and verify the effect — read the file, count the rows — because silent success is the bug wearing a costume.'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
