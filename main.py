#!/usr/bin/env python3
"""One joke line about Wi-Fi passwords.

Writes a single punchline to /output/entry.txt.
"""

import os

LINE = (
    "The Wi-Fi password is 'incorrect', so when guests mistype it, "
    "the router helpfully confirms their password is incorrect."
)


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
