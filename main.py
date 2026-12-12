import os

REVIEW = (
    "★★★★☆ He does my voice in baby talk. "
    "I have never thought 'ooh, sockies!' Docked one star; "
    "four for the yoghurt pot he surrenders at 7:40."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
