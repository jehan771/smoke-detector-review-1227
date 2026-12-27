#!/usr/bin/env python3
"""Smoke Detector Restaurant Review — make.fun entry.

Writes a one-line restaurant review, as witnessed by the kitchen
smoke detector, to /output/entry.txt (override with argv[1] or the
OUTPUT_PATH environment variable for local testing).

Stdlib only, no network, fully deterministic.
"""

import os
import sys

REVIEW = (
    "One star: notes of ash, panic, and a frantically waved tea towel "
    "over cremated meatloaf. He calls it rustic; I call it arson with "
    "garnish \u2014 my screaming was not applause."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def main() -> int:
    if len(sys.argv) > 1:
        output_path = sys.argv[1]
    else:
        output_path = os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT)

    directory = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(directory, exist_ok=True)

    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(REVIEW + "\n")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
