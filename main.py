#!/usr/bin/env python3
"""Write the houseplant's annual performance review to /output/entry.txt."""

import os
import tempfile

REVIEW = (
    "Annual review: meets expectations on misting, fails on watering; "
    "my calathea leaves are crisping from your tap water, "
    "so you're on a 30-day PIP."
)


OUTPUT_PATH = "/output/entry.txt"


def validate_review(text: str) -> None:
    """Guard the output contract before anything is written.

    The entry must be a single line of 1-200 characters with no
    leading/trailing whitespace and no control characters, so the
    file on disk is exactly the review plus one trailing newline.
    """
    if not 1 <= len(text) <= 200:
        raise ValueError(f"review length {len(text)} outside 1-200 gate")
    if text != text.strip():
        raise ValueError("review has leading or trailing whitespace")
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in text):
        raise ValueError("review must be a single line without control chars")


def render_review() -> str:
    """Return the validated review text with its trailing newline."""
    validate_review(REVIEW)
    return REVIEW + "\n"


def write_output(payload: str) -> None:
    """Write payload to OUTPUT_PATH atomically, ending mode 0644.

    Writes a temp file in the output directory, chmods it, then
    renames over the target so a reader never sees a partial file.
    Falls back to a direct write if the directory rejects temp
    files, and never chmods the output directory itself.
    """
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    try:
        fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-")
    except OSError:
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(payload)
        os.chmod(OUTPUT_PATH, 0o644)
        return
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(payload)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> None:
    write_output(render_review())


if __name__ == "__main__":
    main()
