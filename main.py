#!/usr/bin/env python3
"""One-liner entry for make.fun's "The Funniest Lazy One-Liner".

The program writes a single joke about being lazy to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). The file holds
exactly the line: 89 characters, no trailing newline, inside the
competition gate of 1-200 characters. Pure stdlib, deterministic,
no network, no input files.
"""
import os

# Two beats: a personified tracker asks a dramatic question, then the
# punchline escalates laziness to refusing even to answer, because
# answering itself felt like exercise.
JOKE = (
    "My fitness tracker asked if I was still alive. "
    "I didn't answer \u2014 that felt like exercise."
)


def write_entry() -> str:
    """Write the one-liner to entry.txt and return the path written."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts the file's characters, so the
    # file must hold exactly the line and nothing more.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    return path


if __name__ == "__main__":
    write_entry()
