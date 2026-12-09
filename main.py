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
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
