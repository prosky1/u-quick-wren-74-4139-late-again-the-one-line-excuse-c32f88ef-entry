"""Write the one-line late excuse to the harness output file."""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 I waved back at a stranger, followed through "
    "for three blocks, and now I'm in his family photos as Uncle Greg."
)
OUTPUT = Path("/output/entry.txt")


def check_gate(text: str) -> None:
    if not 1 <= len(text) <= 140:
        raise ValueError(f"excuse must be 1-140 characters, got {len(text)}")
    if "\n" in text or text.count(".") != 1 or not text.endswith("."):
        raise ValueError("excuse must be a single sentence on one line")
    if not text.strip():
        raise ValueError("excuse must not be only white space")


def main() -> None:
    check_gate(EXCUSE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    staging = OUTPUT.with_suffix(".tmp")
    staging.write_text(EXCUSE, encoding="utf-8")
    staging.replace(OUTPUT)


if __name__ == "__main__":
    main()
