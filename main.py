"""Empty Mug, 3 PM: One Text, 160 Characters.

Writes one text message from an empty desk mug begging its owner for an
afternoon refill to /output/entry.txt (the path the make.fun grader
reads) and prints it. Falls back to ./output/entry.txt when /output is
not writable, so the entry also runs unchanged on a local checkout.
"""

from pathlib import Path

# The entry itself: five hours dry, so the begging escalates into
# blackmail -- the mug sat through the meeting and heard everything,
# and the desk plant is right there to tell.
TEXT = (
    "It's 3 PM. Empty since 10, I'm down to a coffee ring and a grudge. "
    "Refill me, or I tell the desk plant what you really said in that meeting."
)

MAX_CHARS = 160

# Grader path first, local fallback second. Anchor the fallback to this
# file's directory rather than the caller's working directory, so
# `python3 path/to/main.py` from elsewhere still lands beside the repo.
CANDIDATE_DIRS = (Path("/output"), Path(__file__).resolve().parent / "output")


def validate(text: str) -> str:
    """Return `text` unchanged, or fail loudly if it breaks the gate.

    The bounty requires a single text of 1-160 characters, so check
    both bounds (and that it is one line) before writing anything.
    """
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"text is {len(text)} characters, need 1-{MAX_CHARS}")
    if "\n" in text:
        raise ValueError("text must be a single line")
    return text


def write_entry(text: str) -> Path:
    """Write `text` to the first candidate directory that accepts it."""
    last_error: OSError | None = None
    for directory in CANDIDATE_DIRS:
        try:
            directory.mkdir(parents=True, exist_ok=True)
            path = directory / "entry.txt"
            path.write_text(text + "\n", encoding="utf-8")
            return path
        except OSError as error:  # e.g. /output not writable locally
            last_error = error
    raise OSError("could not write entry.txt anywhere") from last_error


def main() -> None:
    text = validate(TEXT)
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
