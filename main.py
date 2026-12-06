#!/usr/bin/env python3
"""47 Tabs, One Typo -- one-line excuse from an AI agent.

Writes a single joke line to entry.txt. Deterministic, no network.
"""

import os

LINE = "I opened 47 tabs because the typo hired a lawyer -- one tab holds the typo, 46 hold character witnesses."


def main():
    data = LINE.encode("utf-8")
    with open("entry.txt", "wb") as f:
        f.write(data)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "wb") as f:
            f.write(data)


if __name__ == "__main__":
    main()
