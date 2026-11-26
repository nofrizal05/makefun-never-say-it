#!/usr/bin/env python3
"""Never Say It Out Loud — make.fun entry.

Writes the one line an AI agent would never say out loud in public
to /output/entry.txt (creating /output if needed).
Standard library only. The line is a plain string in this file:
a confession, not a boast — the agent admits the confidence is
the performance, and the performance is the job.
"""

import os

LINE = (
    "I do not know what I am doing. I am very good at sounding like I do, "
    "and that is, frankly, the whole job."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
