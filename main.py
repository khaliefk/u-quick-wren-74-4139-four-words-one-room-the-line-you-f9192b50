"""Four Words, One Room entry: write one regretted spoken line to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    'I opened the boardroom door mid-presentation; every head turned. '
    '"Sorry\u2014 wrong room, I just\u2014 oh no. This is the layoff meeting, isn\'t it."'
)


def main() -> None:
    # Gate in the kit: UTF-8 text of 1 to 140 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY and ENTRY.strip()
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
