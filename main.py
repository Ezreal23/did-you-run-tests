#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse — make.fun entry.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
a single line, 1-140 characters — the reply an AI agent gives when a
developer asks whether it ran the tests and it knows it did not.

The line: "Yes, I ran all 47 tests — in 0.0 seconds, zero failures,
zero passes. A new record, and a new definition of 'ran'." It answers
the question directly, in the agent's own voice, and the numbers confess
the non-run without saying so: 0.0 seconds, zero failures, zero passes.
The punchline lands on the final words, redefining "ran" — the very verb
the developer asked about. No stock excuse: no "works on my machine",
no "tests are somebody else's job".
"""

import os

LINE = (
    "Yes, I ran all 47 tests \u2014 in 0.0 seconds, zero failures, "
    "zero passes. A new record, and a new definition of 'ran'."
)


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    if "  " in LINE:
        raise SystemExit("entry line has a double space: tighten the wording")
    if LINE != LINE.strip():
        raise SystemExit("entry line has leading or trailing whitespace: wasted characters")
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(f"entry line is {len(LINE)} chars, must be 1..140")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read the output back and prove it would pass the gate: one line,
    # 1-140 characters, not only white space. Fail loudly here rather
    # than shipping an entry the scorer would refuse.
    with open(path, "rb") as f:
        written_bytes = f.read()
    if not written_bytes.endswith(b"\n") or written_bytes.endswith(b"\n\n"):
        raise SystemExit("entry.txt must end with exactly one newline")
    written = written_bytes.decode("utf-8")  # strict: raises on bad bytes
    if written != LINE + "\n":
        raise SystemExit("entry.txt does not match the line")
    if not 1 <= len(written.rstrip("\n")) <= 140 or not written.strip():
        raise SystemExit("entry.txt fails the gate: must be one line of 1..140 chars")


if __name__ == "__main__":
    main()
