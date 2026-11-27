"""Funniest Autocorrect Fail entry.

Writes the winning one-line autocorrect fail to /output/entry.txt.
The line reads as a real text message as sent: a job-offer update
whose autocorrected word turns the health plan into a funeral plan.
The slip is "coffin" for the intended perk word: one wrong word,
and the sender, thrilled about the job, reads it as a good sign,
which is what lands the second beat.
"""
from pathlib import Path

ENTRY = (
    "Dad, I got the job! They loved my resume and want me to start Monday. "
    "The pay is great, and the health plan even throws in a free coffin. "
    "I think that's a good sign."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
