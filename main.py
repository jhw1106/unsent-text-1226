"""One Sentence: The Text Message You Wish You Had Sent.

Writes the single unsent text message, at most 240 characters, to
/output/entry.txt.
"""

import os
from pathlib import Path

MESSAGE = (
    "Dad, I know we only talk about the car, but I was proud of you at "
    "Mum's funeral and should have said it in the driveway instead of "
    "typing it here three years later."
)


def output_path() -> Path:
    override = os.environ.get("OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    line = " ".join(MESSAGE.split())
    assert 1 <= len(line) <= 240, f"line is {len(line)} characters"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
