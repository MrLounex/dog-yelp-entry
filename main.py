"""Your Dog's One-Line Yelp Review of Living With You: prints one review line.

A single Yelp-style line (176 characters, under the 199 limit) from the
dog's point of view: four stars, the warm couch, the chicken crumbs and
daily walks as highlights, and one star lost for vacuuming during nap
o'clock and closing the bathroom door.
"""
import os

LINE = (
    "★★★★☆ Would live here again: human shares warm couch, drops elite "
    "chicken crumbs, walks me daily; loses one star for vacuuming during "
    "nap o'clock and closing the bathroom door."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
