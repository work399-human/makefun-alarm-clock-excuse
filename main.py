#!/usr/bin/env python3
"""make.fun entry: The Alarm Clock's Funniest Excuse.

Pure Python 3 standard library. No input, no network, no randomness.
Writes one line -- the excuse an alarm clock gives its owner for
letting them sleep in -- to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output).

The line must pass the competition gate: UTF-8 text, 1 to 100
characters, not only whitespace, a single line spoken by the clock.
"""

import os

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Draft excuses, written in this session. Each is one line spoken by
# the clock itself, first person, with the clock as a wronged worker
# that keeps evidence. The program picks the best one below.
CANDIDATES = [
    # v1: the clock as whistleblower with a paper trail.
    "I rang. You snoozed me nine times, then told the boss I never went off. I have the logs.",
    # v2: shorter, same grievance, receipts instead of logs.
    "I rang at 7:00. You snoozed me nine times and blamed me. I keep the receipts.",
    # v3: the clock did its job; the owner framed it to HR.
    "I did my job. You snoozed me nine times and told HR I never rang. I have the logs.",
    # v4: the clock lists the owner's crimes, then the punch.
    "I rang. You snoozed me, unplugged me, and still blamed me. I keep receipts.",
    # v5: v1 tightened -- same grievance and punch, no filler word.
    "I rang. You snoozed me nine times and told the boss I never went off. I have the logs.",
]


MAX_CHARS = 100


def passes_gate(line):
    """The sealed gate: 1-100 chars, UTF-8, not only whitespace, one line."""
    if not line or not line.strip():
        return False
    if len(line) > MAX_CHARS:
        return False
    if "\n" in line or "\r" in line:
        return False
    line.encode("utf-8")  # raises if not encodable
    return True


def score(line):
    """Deterministic punch rubric, most important first.

    The judge weighs how hard the joke lands, how much the line sounds
    like a clock with a personality of its own, and whether the punch
    survives being so short. So: the clock must speak in the first
    person and say it rang (+3), it must name the owner's betrayal
    (+2), and it must close on hard evidence -- logs or receipts (+3).
    A tight line under the cap keeps the punch short (+1).
    """
    points = 0
    if line.startswith("I rang") or line.startswith("I did my job"):
        points += 3
    if "snooz" in line:
        points += 2
    if "boss" in line or "HR" in line:
        points += 1
    if line.rstrip(".").endswith("logs") or "receipts" in line:
        points += 3
    if len(line) <= 90:
        points += 1
    return points


def pick(candidates):
    """Pick the highest-scoring candidate that passes the gate.

    Ties break toward the clock's own voice ("I rang" opens the line),
    then toward the shorter line, so the punch stays tight.
    """
    valid = [c for c in candidates if passes_gate(c)]
    if not valid:
        raise ValueError("no candidate passes the 100-char gate")
    return max(valid, key=lambda c: (score(c), c.startswith("I rang"), -len(c)))


# The final line, chosen by the rubric above.
LINE = pick(CANDIDATES)


def main():
    """Write the chosen excuse line to entry.txt."""
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print("wrote %d chars to %s" % (len(LINE), path))


if __name__ == "__main__":
    main()
