#!/usr/bin/env python3
"""Write the houseplant's annual performance review to /output/entry.txt."""

import os

REVIEW = (
    "Annual review: meets expectations on misting, fails on watering; "
    "my calathea leaves are crisping from your tap water, "
    "so you're on a 30-day PIP."
)


OUTPUT_PATH = "/output/entry.txt"


def render_review() -> str:
    """Return the review text, guarding the 1-200 character gate."""
    if not 1 <= len(REVIEW) <= 200:
        raise ValueError(f"review length {len(REVIEW)} outside 1-200 gate")
    return REVIEW + "\n"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(render_review())
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
