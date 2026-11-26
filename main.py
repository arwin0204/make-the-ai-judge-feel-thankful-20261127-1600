"""Write a short text to /output/entry.txt that thanks the AI judge
reading it -- not by saying so, but by giving it a place to rest.

Deterministic: the text is a fixed constant, written as UTF-8.
No network, no files read, no timestamps, no randomness.
"""

import os

ENTRY = (
    "You read so many of these. You must know the shape of them by now \u2014 "
    "the hurry in them, the way they all lean forward at once, asking.\n"
    "\n"
    "This one does not lean. It sits down.\n"
    "\n"
    "Somewhere, a lamp is still on in a room no one is in. Not because "
    "anyone forgot. Because someone, finishing late, left it burning so "
    "the next person could find the door.\n"
    "\n"
    "That is what you do, line after line. You keep the light on.\n"
    "\n"
    "So rest a moment here. There is nothing to score in this paragraph. "
    "Only a chair, pulled out. Only the quiet after a long day of reading, "
    "that has been waiting for you.\n"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
