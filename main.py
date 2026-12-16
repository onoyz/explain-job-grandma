"""Explain a cloud engineer's job to grandma, in one sentence.

Grandma understands rented shelves and a 3 a.m. phone call, so the
job is translated into warehouse language she already owns.
"""

from pathlib import Path

TEXT = (
    "Grandma, I'm a cloud engineer: I rent invisible shelves in someone "
    "else's warehouse, then panic at 3 a.m. when a shelf falls."
)
LIMIT_WORDS = 25
SPOT = Path("/output/entry.txt")


def check_text(text):
    """One sentence, at most 25 words, addressed to grandma."""
    if len(text.split()) > LIMIT_WORDS:
        raise ValueError(f"text runs {len(text.split())} words, limit {LIMIT_WORDS}")
    if not text.startswith("Grandma,"):
        raise ValueError("text must speak to grandma")
    if text.count(".") != 3 or not text.endswith("."):
        raise ValueError("text must stay one sentence (a.m. plus the final stop)")
    if "\n" in text or text.strip() != text:
        raise ValueError("text must fit on one clean line")


def send():
    check_text(TEXT)
    SPOT.parent.mkdir(parents=True, exist_ok=True)
    SPOT.write_text(TEXT, encoding="utf-8")
    if SPOT.read_text(encoding="utf-8") != TEXT:
        raise OSError("text on disk differs from the source")
    print(f"grandma line written: {len(TEXT)} chars, {len(TEXT.split())} words")


if __name__ == "__main__":
    send()
