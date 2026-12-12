"""Write the dog's one-line Yelp review of living with its human.

The review is a single line (138 characters) written, with a trailing
newline, to ``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR`` (default
``/output``). Nothing is ever written beside this script, so the
program is safe to run from any working directory.
"""

import os

# Four stars: one docked for the baby-talk voice, the rest earned
# daily at 7:40 by the surrendered yoghurt pot.
ENTRY = "★★★★☆ He does my voice in baby talk. I have never thought 'ooh, sockies!' Docked one star; four for the yoghurt pot he surrenders at 7:40."


def write_entry(output_dir):
    """Create ``output_dir`` if needed and write the review into it."""
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    return entry_path


def main():
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
