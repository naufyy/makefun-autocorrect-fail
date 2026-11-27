"""Funniest Autocorrect Fail entry.

Writes the winning one-line autocorrect fail to /output/entry.txt.
The line reads as a real text message as sent: a hip-replacement update
whose autocorrected word turns the recovery into a pet-keeping problem.
The slip is "hippo" for "hip": one wrong word, and the second beat
(Dad naming it Kevin) lands only because the first beat is believable.
"""
from pathlib import Path

ENTRY = (
    "Mom, the surgeon says your hippo replacement went great. "
    "You'll be dancing by Christmas, just don't feed it after midnight. "
    "Dad already named it Kevin."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
