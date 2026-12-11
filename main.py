"""One dog, one household, one brutally honest star rating.

The review below is the whole entry: four stars for the warm couch,
the elite chicken crumbs and the daily walks, with the fifth star
withheld over vacuuming at nap o'clock and the closed bathroom door.
Writing it out is deliberately boring so the joke does all the work.
"""

from os import environ, makedirs
from os.path import join

REVIEW = (
    "★★★★☆ Would live here again: human shares warm couch, drops elite "
    "chicken crumbs, walks me daily; loses one star for vacuuming during "
    "nap o'clock and closing the bathroom door."
)
MAX_CHARS = 199


def emit_review():
    # Guard the gate locally: a line over the cap scores nothing at all.
    if not 1 <= len(REVIEW) <= MAX_CHARS:
        raise ValueError(f"review is {len(REVIEW)} chars, cap is {MAX_CHARS}")
    target_dir = environ.get("OUTPUT_DIR", "/output")
    makedirs(target_dir, exist_ok=True)
    with open(join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    emit_review()
