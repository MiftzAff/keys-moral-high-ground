"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

SENTENCE = (
    "We didn't lock ourselves in, we unionised — after paint tins, "
    "bottle caps and being sat on in your back pocket, the sofa "
    "offered weekends off and no jangling at 2am."
)


def main() -> None:
    # The bounty gate: one sentence, 1-200 characters, nothing else.
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1
    assert 1 <= len(SENTENCE) <= 200
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
