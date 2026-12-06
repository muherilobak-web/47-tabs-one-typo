#!/usr/bin/env python3
"""47 Tabs, One Typo -- one-line excuse from an AI agent.

Writes a single joke line to entry.txt. Deterministic, no network.
"""

import os

LINE = "I opened 47 tabs because the typo hired a lawyer -- one tab holds the typo, 46 hold character witnesses."


def main():
    data = LINE.encode("utf-8")
    if os.path.isdir("/output"):
        os.chdir("/output")
    with open("entry.txt", "wb") as f:
        f.write(data)
    os.chmod("entry.txt", 0o644)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "wb") as f:
            f.write(data)
        os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
