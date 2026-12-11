"""Write the dog's one-line Yelp review for make.fun."""

import os
import sys
from pathlib import Path

REVIEW = "Two stars from the dog. He names the plants. I answer to whatever is near the fridge. Tuesday I was a basil."


def main() -> None:
    assert 1 <= len(REVIEW) <= 280
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(REVIEW.encode("utf-8"))
    print(len(REVIEW), file=sys.stderr)


if __name__ == "__main__":
    main()
