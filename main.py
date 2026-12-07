"""Indonesia in One Line — a make.fun entry.

The entry is a single sentence (194 characters) that captures Indonesia
in one line: a $1 plate of nasi goreng on a plastic stool while the
afternoon rain drums the tin roof.

This script validates the line against the competition gate
(1-280 characters, exactly one sentence, one line) and writes it to
/output/entry.txt.
"""

ENTRY = (
    "In Indonesia, a $1 plate of nasi goreng eaten on a plastic stool "
    "while the afternoon rain drums the tin roof will ruin every "
    "restaurant back home for you — book the ticket and taste it yourself."
)

MAX_CHARS = 280

_SENTENCE_ENDINGS = (".", "!", "?")


def validate(text: str) -> None:
    """Raise ValueError unless *text* meets the one-line entry gate."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\r" in text or "\n" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    terminators = sum(text.count(mark) for mark in _SENTENCE_ENDINGS)
    if terminators != 1:
        raise ValueError(f"entry must contain exactly one sentence, got {terminators}")
    if not text.endswith(_SENTENCE_ENDINGS):
        raise ValueError("entry must end with a sentence terminator")


def main() -> None:
    validate(ENTRY)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(f"entry written: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
