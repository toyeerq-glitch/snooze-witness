import os
from pathlib import Path


EXCUSE = (
    "Sorry, I hit snooze. You had your arm around me, and for once I was "
    "the one who wanted five more minutes."
)


def encode_entry(line: str) -> bytes:
    if not 1 <= len(line) <= 160 or line.strip() != line or not line.isprintable():
        raise ValueError("Expected one unpadded, printable line of 1 to 160 characters")
    return line.encode("utf-8")


def main():
    entry = encode_entry(EXCUSE)
    directory = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(entry)


if __name__ == "__main__":
    main()
