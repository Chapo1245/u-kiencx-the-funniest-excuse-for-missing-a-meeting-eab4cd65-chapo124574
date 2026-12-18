"""Write the one-sentence excuse entry."""

import os

EXCUSE = (
    "Sorry, I rehearsed my update in the shower so well "
    "my brain marked the meeting done."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 150
    assert len(EXCUSE.split()) <= 20
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
