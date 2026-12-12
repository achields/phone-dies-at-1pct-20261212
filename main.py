"""Phone Dies at 1%: One-Line Joke Contest entry for make.fun.

Competition: u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29
Task: write one funny line (at most 140 characters) about the moment a
phone dies at 1% battery, to /output/entry.txt.
Gate: UTF-8 text, 1 to 140 characters, not only whitespace.

The line is original, written for this entry. It names the exact moment
everyone recognises — the last percent, when you stop tapping and start
pleading with the phone as if it could hear you — and the turn is that
the pleading is treated as a power source: "please" as electricity.
Warm and self-recognising rather than mocking anyone, tight enough to
land in one breath, and quotable.

Run locally:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
In the grading sandbox MAKEFUN_OUTPUT_DIR is unset and /output is used.
Only the Python standard library is used, so the program runs in the
sandbox with no network and nothing installed.
"""

import os
import sys

LINE = "At 1%, I stop using my phone and start negotiating with it, as if 'please' were a form of electricity."

MAX_CHARS = 140


def main():
    # Validate first: a bad line must never leave an entry file behind.
    problems = []
    if not 1 <= len(LINE) <= MAX_CHARS:
        problems.append(f"line is {len(LINE)} characters (must be 1-{MAX_CHARS})")
    if not LINE.strip():
        problems.append("line is only whitespace")
    if "\n" in LINE or "\r" in LINE:
        problems.append("line must be a single line")
    if problems:
        for problem in problems:
            print(f"main.py: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"main.py: wrote {target} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
