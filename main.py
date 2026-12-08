"""One-line excuse for the production outage.

Writes the single-line entry (<= 180 chars) to entry.txt inside
MAKEFUN_OUTPUT_DIR (or /output as fallback).
"""

import os

ENTRY = (
    "The Redis cache didn't fail, it just decided 4 million sessions "
    "were optional and evicted them during checkout. "
    "I stand by its confidence."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
