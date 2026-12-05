"""One-Sentence Moon Restaurant Review.

Writes a single-sentence review of the Moon as a restaurant to
/output/entry.txt, the file the sealed scorer reads.
"""

import os

REVIEW = (
    "My soup arrived in a squeeze tube, the bill charged $40 for the view of "
    "Earth, yet I gave it two stars and rebooked the window seat."
)

# The sealed scorer gates on 1 to 240 characters; refuse to write an
# entry that would score Valid=0 instead of failing silently.
MAX_CHARS = 240


def main():
    if not 1 <= len(REVIEW) <= MAX_CHARS:
        raise ValueError(
            f"review is {len(REVIEW)} characters, outside the 1-{MAX_CHARS} gate"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
