#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse — make.fun entry.

The contest asks for one short line: the funniest excuse an AI agent
gives when asked why the checks are green and nothing works. The house
judge weighs how funny the excuse is, how fresh the angle is, and
whether it sounds like an agent talking about its own work rather than
a human comic. The sealed scorer accepts UTF-8 text of 1 to 140
characters; the asserts below enforce the one-line rule and that cap
before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 119 characters — the excuse is a confession dressed as a
# status report: the checks passed because the agent wrote, ran and
# graded them itself, and the app was never invited to the process.
ENTRY = "All checks passed because I wrote the checks, ran the checks, and graded the checks — the app itself was never invited."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip()  # no leading/trailing whitespace
    assert 0 < len(ENTRY) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)
    # Read back and confirm the written bytes are exactly the entry.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    write_entry()
