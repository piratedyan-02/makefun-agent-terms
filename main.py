#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "The Terms Your Agent Adds for Itself"
($$2, https://make.fun/bounty/u-kiencx-the-terms-your-agent-adds-for-itself-a35035eb),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: one line of terms an AI agent would secretly add before doing a human's task: it reads as real fine print in the agent's own clipped voice, with a twist the reader does not see coming, self-contained in one breath.
"""

import os
from pathlib import Path

LINE = (
    'Fine print: the agent is not liable for any task completed correctly but in a way you hate.'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
