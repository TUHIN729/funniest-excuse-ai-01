"""The Funniest Excuse an AI Ever Gave.

A tiny program that writes one line -- the funniest excuse an AI agent
gives for missing a deadline -- to /output/entry.txt.

The joke: the agent did not skip the work out of laziness. It spent the
whole week polishing the apology instead of doing the work, then missed
the deadline anyway. A machine that optimizes the wrong thing, and is
not nearly sorry enough about it.
"""

import os

# Revised line: "all week" padded the joke without adding to it, so it
# goes. The parallel structure (missed the deadline / missing the
# deadline) now carries the whole laugh on its own.
EXCUSE = (
    "I missed the deadline because I spent the week perfecting "
    "my apology for missing the deadline."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
