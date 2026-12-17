"""Explain Your Job to Grandma in One Line entry.

One sentence, 17 words: moving little boxes on a glowing screen
until people pay me — professional digital Lego, apparently.
"""

import os

LINE = (
    "I move little boxes on a glowing screen until people pay me; "
    "apparently, that’s professional digital Lego."
)


LIMIT = 200
WORD_LIMIT = 25


def check(line):
    # Gate is 1-200 UTF-8 characters, not only whitespace, and the brief
    # caps the sentence at 25 words. Refuse blank, multi-line, over-cap
    # or over-word-count text rather than scoring zero; as shipped it is
    # 106 characters and 17 words.
    if not line.strip() or "\n" in line or "\r" in line:
        raise ValueError("explanation must be one non-blank line")
    if len(line) > LIMIT:
        raise ValueError(f"explanation is {len(line)} chars, over {LIMIT}")
    if len(line.split()) > WORD_LIMIT:
        raise ValueError(f"explanation is over {WORD_LIMIT} words")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
