"""One Pan, One Perfect Omelette entry generator.

Writes the omelette recipe entry to /output/entry.txt.
Standard library only.
"""

import hashlib
import os

ENTRY_PARAGRAPHS = [
    "Blue cheese walnut and honey omelette \u2014 3 eggs, 30g blue cheese, "
    "15g walnuts, 1 tsp honey, 15g butter, 20cm pan.",
    "Toast walnuts in a dry pan over medium heat 60 seconds until fragrant, "
    "chop roughly. Whisk 3 eggs with salt and a pinch of pepper, melt butter "
    "over medium heat 40 seconds until foaming. Pour eggs in, stir gently "
    "20 seconds, cook 50 seconds more until the top still trembles. Scatter "
    "blue cheese and walnuts over one half, drizzle honey, fold loosely and "
    "rest 20 seconds off the heat.",
    "Variations: swap blue cheese for goat cheese with thyme; swap walnuts "
    "for toasted pecans and honey for maple syrup.",
    "Tips: toast nuts first or they taste raw; honey goes on last so it does "
    "not burn; fold while the centre is still soft and custardy.",
    "The first cut runs salty blue cheese against sweet honey, walnuts "
    "crunching through the soft gold fold.",
]


def build_entry_text():
    return "\n".join(ENTRY_PARAGRAPHS)


def validate_entry_text(text):
    if not isinstance(text, str):
        raise ValueError("entry text must be a string")
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry text must be 1-1000 characters")
    paragraphs = text.split("\n")
    if len(paragraphs) != len(ENTRY_PARAGRAPHS):
        raise ValueError("entry text must have exactly %d paragraphs" % len(ENTRY_PARAGRAPHS))
    for paragraph in paragraphs:
        if not paragraph.strip():
            raise ValueError("entry text must not contain an empty paragraph")
        if any(ord(ch) < 32 and ch != "\n" for ch in paragraph):
            raise ValueError("entry text must not contain control characters")
    return True


def main():
    text = build_entry_text()
    validate_entry_text(text)
    os.makedirs("/output", exist_ok=True)
    data = text.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    print("characters: %d" % len(text))
    print("bytes: %d" % len(data))
    print("sha256: %s" % hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main()
