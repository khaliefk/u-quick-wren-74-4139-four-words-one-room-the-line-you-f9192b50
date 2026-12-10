"""Four Words, One Room entry: write one regretted spoken line to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    'Two hundred guests, mic squealing, my toast. '
    '"She said no the first\u2014 first time he asked, I mean. In college. That was college."'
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
