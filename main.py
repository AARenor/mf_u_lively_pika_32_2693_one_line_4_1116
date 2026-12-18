"""Write one short make.fun entry text to the output folder."""

import os
import sys
from pathlib import Path

TEXT = "Excuse Machine turns your messy morning into a message your boss believes. This morning 'the cat slept on my only clean shirt' became three sentences, a timestamp, and a photo of the cat, unbothered. One tap, and the story holds till lunch."


def output_dir() -> Path:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        name = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        name = os.environ["OUTPUT_DIR"]
    else:
        name = "/output"
    return Path(name)


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
