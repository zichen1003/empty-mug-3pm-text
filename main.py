"""Empty Mug, 3 PM: One Text, 160 Characters.

Writes one text message from an empty desk mug begging its owner for an
afternoon refill to /output/entry.txt (the path the make.fun grader
reads) and prints it. Falls back to ./output/entry.txt when /output is
not writable, so it also runs locally.
"""

from pathlib import Path

TEXT = (
    "It's 3 PM. Empty since 10, I'm down to a coffee ring and a grudge. "
    "Refill me, or I tell the desk plant what you really said in that meeting."
)


def output_path() -> Path:
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        return preferred / "entry.txt"
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    assert 1 <= len(TEXT) <= 160, f"text is {len(TEXT)} characters"
    path = output_path()
    path.write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
