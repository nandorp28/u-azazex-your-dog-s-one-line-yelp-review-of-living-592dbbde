import os

REVIEW = (
    "★★★★☆ He fake-throws nine times a night and laughs; "
    "I chase air nine times. One star is his. Four are for "
    "chicken skin dropped 'by accident' under the table."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
