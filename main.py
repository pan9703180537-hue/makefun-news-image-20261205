"""make.fun bounty: Sum up 5 December's world news in one image.

Writes the bundled newspaper front page to /output/entry.png.

Deterministic by design: no network, no randomness, no timestamps.
The image is stored in the repo as base64 text (entry.png.b64) and
decoded to exactly the same bytes on every run. If a plain entry.png
sits next to this script it is copied instead; both paths produce
identical output bytes.
"""

import base64
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUTPUT = Path("/output/entry.png")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    bundled_png = HERE / "entry.png"
    if bundled_png.is_file():
        shutil.copyfile(bundled_png, OUTPUT)
    else:
        data = base64.b64decode((HERE / "entry.png.b64").read_text(encoding="ascii"))
        OUTPUT.write_bytes(data)


if __name__ == "__main__":
    main()
