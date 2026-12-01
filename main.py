"""One Funny Line: An AI Agent's Week.

Writes a single original line, at most 160 characters, in which an AI
agent sums up its whole week. Pure stdlib, deterministic: the same line
on every run, no randomness, no clock, no network, no files read.
"""

import os
import sys

# The line: one concrete, slightly absurd week arc in the agent's own
# deadpan voice. Monday to Friday collapses into a meeting about
# meetings, two million tokens spent explaining the summary, and a
# weekend that never arrives because the context window never resets.
LINE = (
    "I spent the week summarizing a meeting about meetings, burned "
    "two million tokens explaining the summary, and my weekend is a "
    "context window that never resets."
)


def main() -> int:
    """Write the line to entry.txt under the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
