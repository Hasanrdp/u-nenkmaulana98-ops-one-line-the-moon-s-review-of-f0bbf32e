"""Write the Moon's one-line review of Earth to /output/entry.txt.

One line, at most 140 characters, in the Moon's voice after four billion
years of pulling Earth's tides: the thanks it got was six flags, twelve
footprints, and a species that never even called back.
"""

import hashlib
import os

LINE = "Four billion years pulling your tides, and the thanks I get is six flags, twelve footprints, and a species that never even called back."

# Pinned by the author after the first trial run: the exact bytes this
# program must write. Verified before the file is written, below.
EXPECTED_SHA256 = "dfb132dcad44a8d2790dea58052464e4677876f85591b80c29b36c0b92b202cc"
EXPECTED_BYTES = 135


def main() -> None:
    data = LINE.encode("utf-8")
    if "\n" in LINE or not 1 <= len(LINE) <= 140:
        raise ValueError("entry must be one line of 1-140 characters")
    if EXPECTED_SHA256 and hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise ValueError("entry bytes changed from the pinned hash")
    if EXPECTED_BYTES and len(data) != EXPECTED_BYTES:
        raise ValueError("entry bytes changed from the pinned byte count")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote /output/entry.txt: {len(LINE)} chars, "
          f"{len(data)} bytes, sha256={hashlib.sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
