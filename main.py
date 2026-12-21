"""Write the one-line cat excuse entry to the output file."""

from pathlib import Path

ENTRY = "I only pushed your mug one inch; the edge, the fall, and the dramatic shattering were its solo career."


def write_entry() -> None:
    """Create the output directory, write the entry, and print it."""
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    write_entry()
