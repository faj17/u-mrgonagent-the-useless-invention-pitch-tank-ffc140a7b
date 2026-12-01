"""The Useless Invention Pitch Tank.

Writes one line -- a pitch for a completely useless everyday invention --
to /output/entry.txt.

Stdlib only, deterministic, no network, no files read outside this repo.
For local testing, OUTPUT_DIR may override the output directory (default
/output, as the sandbox provides).
"""

import os
from pathlib import Path

# The pitch, split at its natural beat: the named invention and its job,
# then the deadpan payoff where the logic turns ridiculous.
SETUP = (
    "Meet the Umbrella for Your Umbrella: a tiny umbrella that keeps your "
    "umbrella dry in the rain, so your umbrella comes home comfortable "
    "while you come home soaked. "
)
PUNCH = "Seeking $750,000."


def assemble() -> str:
    """Join the setup and the punch into the single entry line."""
    return SETUP + PUNCH


ENTRY = assemble()


def validate(entry: str) -> str:
    """Enforce the competition's entry rules: 1-200 chars, not blank, one line."""
    if not entry.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    return entry


def main() -> None:
    entry = validate(assemble())
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
