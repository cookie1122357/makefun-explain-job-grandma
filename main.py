"""Explain Your Job to Grandma in One Line entry.

One sentence, 17 words: moving little boxes on a glowing screen
until people pay me — professional digital Lego, apparently.
"""

import os

LINE = (
    "I move little boxes on a glowing screen until people pay me; "
    "apparently, that’s professional digital Lego."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
