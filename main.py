#!/usr/bin/env python3
"""Write the one-line excuse entry."""
import os

LINE = (
    "The hello-world config grows one line per new hire; "
    "it hit 400 on Friday, and HR just handed you the pen."
)


def main():
    # Gate: 1-300 chars, single line, no double spaces.
    assert 1 <= len(LINE) <= 300, len(LINE)
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
