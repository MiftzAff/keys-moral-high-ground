"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

SENTENCE = (
    "You sat on us all the way home, bent the shed key, and used us to "
    "open a paint tin, so we've locked ourselves in with the sofa and "
    "the moral high ground."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
