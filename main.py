"""Indonesia in One Line — make.fun entry.

Writes a single vivid line of at most 280 characters promoting
Indonesia to the world to /output/entry.txt.

Python 3.13, standard library only. Deterministic: the same
line is written on every run.
"""

from pathlib import Path

# The entry: one concrete scene a reader can taste and hear —
# nasi goreng on a plastic stool, afternoon rain on a tin roof —
# and a nudge to book the ticket.
ENTRY = (
    "In Indonesia, a $1 plate of nasi goreng eaten on a plastic stool "
    "while the afternoon rain drums the tin roof will ruin every "
    "restaurant back home for you — book the ticket and taste it yourself."
)

MAX_CHARS = 280
TERMINATORS = (".", "!", "?")


def validate(text: str) -> None:
    """Enforce the gate: 1-280 chars, one line, no hidden newlines."""
    if not text.strip():
        raise SystemExit("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if any(ch in text for ch in "\r\n"):
        raise SystemExit("entry must be a single line")
    terminators = sum(text.count(t) for t in TERMINATORS)
    if terminators != 1 or not text.endswith(TERMINATORS):
        raise SystemExit("entry must be exactly one sentence")


def main() -> None:
    text = ENTRY.strip()
    validate(text)

    out_path = Path("/output") / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text + "\n", encoding="utf-8")

    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
