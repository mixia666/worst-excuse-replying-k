"""The Worst Excuse for Replying k: write the excuse line to /output/entry.txt."""

import os

TEXT = "I read all three paragraphs twice, drafted a reply so thoughtful it needed footnotes, then my thumb filed for early retirement."

OUT = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(TEXT)
    # The grader collects outputs as another user, so leave it readable.
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    main()
