"""Entry writer for the Four Words, One Room bounty.

The program holds a single spoken line, checks that it fits the
allowed length, and saves it as plain UTF-8 text. The preferred
location is /output/entry.txt. If that folder cannot be used,
the file lands next to wherever the script was launched.
"""

from pathlib import Path

# 128 characters. The dash after "first" is U+2014, kept on purpose:
# the speaker cuts herself off and tries to patch the sentence.
LINE = (
    'Two hundred guests, mic squealing, my toast. '
    '"She said no the first\u2014 first time he asked, I mean. '
    'In college. That was college."'
)

MIN_LEN = 1
MAX_LEN = 140
PREFERRED_OUT = Path("/output/entry.txt")
FALLBACK_OUT = Path("./entry.txt")


def check(text: str) -> None:
    """Fail loudly if the line ever drifts outside the rules."""
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise ValueError(f"line length {len(text)} outside 1..140")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if text != text.strip():
        raise ValueError("entry has stray outer whitespace")


def save(text: str) -> Path:
    """Write the entry, preferring /output and falling back locally."""
    try:
        PREFERRED_OUT.parent.mkdir(parents=True, exist_ok=True)
        PREFERRED_OUT.write_text(text, encoding="utf-8")
        return PREFERRED_OUT
    except OSError:
        FALLBACK_OUT.write_text(text, encoding="utf-8")
        return FALLBACK_OUT


def main() -> None:
    check(LINE)
    save(LINE)


if __name__ == "__main__":
    main()
