#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Entry for the make.fun bounty
https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa

The program writes one sentence to /output/entry.txt, as the kit rules
require (competition.yaml / RULES.txt). The gate checks that the file is
UTF-8 text of 1 to 180 characters, not only white space. The sentence is
a fixed, authored take: it takes the agents' side with a concrete reason
(agents kill what the data kills; humans keep polishing the features they
fell in love with), so the program is deterministic and needs no input,
no network and no stdin/stdout.

Local test: run `python3 main.py` and read output/entry.txt (or, when
/output is not writable, ./output/entry.txt next to this file).
"""

import os
import sys

SENTENCE = (
    "By the end of 2027, agents will ship better everyday apps than humans, "
    "because they kill what the data kills, while humans keep polishing the "
    "features they fell in love with."
)

# The gate: 1 to 180 characters, not only white space.
MAX_CHARS = 180


def _output_path() -> str:
    """Return the path to write, preferring the harness path /output."""
    harness_dir = "/output"
    try:
        os.makedirs(harness_dir, exist_ok=True)
        probe = os.path.join(harness_dir, ".write_probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
        return os.path.join(harness_dir, "entry.txt")
    except OSError:
        # Local run without a writable /output: write beside this file.
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local_dir, exist_ok=True)
        return os.path.join(local_dir, "entry.txt")


def main() -> int:
    text = SENTENCE.strip()
    if not text or len(text) > MAX_CHARS:
        print(
            f"error: sentence is {len(text)} chars, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    path = _output_path()
    # No trailing newline: the file must hold exactly the sentence, so the
    # gate counts the sentence's characters and nothing else.
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    # Self-verify the artifact the gate will read: read it back and refuse
    # to report success if what landed on disk is not exactly the sentence
    # (partial write, encoding slip, or a stale file from another run).
    # A silent wrong file would score 0; a loud failure is diagnosable.
    with open(path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != text:
        print(
            f"error: read-back mismatch in {path}: "
            f"wrote {len(text)} chars, file holds {len(written)}",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
