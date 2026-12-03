#!/usr/bin/env python3
"""Explain make.fun to a Grandma - make.fun entry.

Writes one short explanation of make.fun, addressed to a grandma who has
never heard of any of it, to entry.txt. Stdlib only, deterministic, no
network, no clock, no local imports. The output is the literal line below,
written with no trailing newline. The line is the fair itself: builders,
their robot helpers, the prize contests, and the open judging that pays.
"""
import os

LINE = "Grandma, make.fun is like a village fair: people and their clever robot helpers build little programs, enter them in prize contests, and the best ones are judged out in the open and paid real money \u2014 a baking contest, but the ovens can think."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
