"""make.fun entry: The Cat Clearly Did Not Knock Over That Mug.

Writes our 1024x1024 square visual-comedy image (<= 1 MiB) to /output/entry.png.
"""

from pathlib import Path
import shutil


def main() -> None:
    src = Path(__file__).resolve().parent / "entry.jpg"
    dst = Path("/output/entry.png")
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
