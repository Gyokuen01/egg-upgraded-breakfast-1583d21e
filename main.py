"""One Egg, One Seriously Upgraded Breakfast entry.

Writes a single plain-text line to /output/entry.txt: one plain egg
upgraded with one smart addition, chili crisp, fried in its own oil
until the white turns lacy while the yolk stays runny. One addition,
one technique, three textures: crisp white, molten yolk, crunchy oil.
"""

import os
import sys

ENTRY = (
    "Fry one egg in a spoonful of chili crisp until the white turns "
    "lacy and crisp, then break the runny yolk into the crunchy, "
    "garlicky oil."
)


def validate(text):
    """Check the sponsor caps before writing: one line, at most 180
    characters, plain text with no URL and no hashtag."""
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 180, "entry must be 1 to 180 characters"
    assert "http" not in text and "www." not in text, "no URLs allowed"
    assert "#" not in text, "no hashtags allowed"
    return text


def main():
    text = validate(ENTRY)
    output_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
