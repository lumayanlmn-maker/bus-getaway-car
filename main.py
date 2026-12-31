"""Write the bus's one-sentence excuse to /output/entry.txt."""

import os

LINE = "I am a £2.40 bus, not your getaway car: you jumped on at 8:03 with a stolen traffic cone under your arm, shouted 'drive, drive' at my driver, so I skipped your stop and delivered you straight to the police waiting at the depot: arrested."


def validate(line: str) -> None:
    """Enforce the gate: UTF-8 text, 1-280 characters, one sentence."""
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(mark in line for mark in (". ", "! ", "? ")):
        raise ValueError("entry must be one sentence")
    if not line.endswith("."):
        raise ValueError("entry must end with a full stop")
    line.encode("utf-8")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
