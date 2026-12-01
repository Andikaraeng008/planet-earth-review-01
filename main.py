"""One-Star Reviews of Planet Earth. One line, one star, one complaint.

The review is a fixed constant: the same text on every run.
"""

import os

LINE = "One star. The landlord let the roof leak for 4.5 billion years, called the flood an ocean, and still expects five-star rent."

# The sealed scorer counts characters, so the check below mirrors its
# 1 to 159 window exactly; a line outside it fails before any write.


def main():
    if not 1 <= len(LINE) <= 159:
        raise ValueError("line is %d characters, outside the 1-159 gate" % len(LINE))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
