"""What the Fridge Grumbles at 2 AM.

A program in a new repository writes one line, at most 139 characters,
to /output/entry.txt: a complaint from the refrigerator itself at 2 AM.

The line is written fresh from zero for this competition. It is the
fridge speaking in the first person, keeping count of the midnight raids,
and landing its punch on the very last word.
"""

import os

# The fridge's 2 AM complaint: first person, one concrete image (its light
# woken to watch pickles eaten over the sink), a small real grudge (four
# nights running), and the punch on the last word — "colder" is both a
# threat and the fridge being a fridge.
LINE = (
    "You have woken my light four nights running to eat pickles over the "
    "sink at 2 AM. I keep your food cold. Your secrets, I keep colder."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print("wrote %s (%d chars)" % (path, len(LINE)))


if __name__ == "__main__":
    main()
