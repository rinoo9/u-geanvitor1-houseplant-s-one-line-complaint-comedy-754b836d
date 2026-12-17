"""Houseplant's One-Line Complaint entry.

Writes the plant's text message to entry.txt in the output
directory the grader points us at, so the judge reads exactly
the line below and nothing else.
"""

import os

LINE = (
    "Day 7 without water: I told the cactus you died, "
    "so he's in charge now — he's already watered me twice."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    # The grader may read the output as a different user.
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
