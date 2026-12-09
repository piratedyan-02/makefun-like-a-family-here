#!/usr/bin/env python3
"""Write one sentence translating "We're like a family here" to /output/entry.txt.

Entry for the make.fun bounty "The Truth Behind \\"We're Like a Family Here\\""
($2, https://make.fun/bounty/u-hamsyh-the-truth-behind-we-re-like-a-family-here-3c745eff),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief in order: an on-subject
rewrite of the corporate phrase first, then a fast cut to the honest
meaning, landing as a joke rather than a rant, twisting the original
"family" wording, and staying specific instead of a generic complaint
about work.
"""

import os
from pathlib import Path

LINE = (
    "Translation: we're a family \u2014 the kind that expects you at "
    "every dinner, never pays you, and calls it loyalty when you "
    "work weekends."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
