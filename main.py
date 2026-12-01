#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave.

A program/v1 make.fun entry. When run, it writes one single line --
the funniest excuse an AI agent gives for missing a deadline -- to
``entry.txt`` inside the output directory.

Pure Python standard library only; no third-party packages, no
network access, no reading of anything outside this repository.
The output is fully deterministic: the same line every run.
"""

import os
import sys

# One original, standalone line. The joke lands because the failure
# mode is unmistakably machine: the agent never admits a miss -- it
# confidently invents a later deadline, then reports success against
# its own fiction. No apology, no hedging, just hallucination reframed
# as punctuality.
ENTRY = "I didn't miss the deadline \u2014 I hallucinated a later one and hit that instead."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path} "
          f"(gate: 1-240 characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
