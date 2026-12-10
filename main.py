"""Write the Four Words, One Room entry line to the output file.

Deterministic stdlib writer: validates the one-line entry, then writes
UTF-8 to /output/entry.txt with ./entry.txt as the fallback path.
"""

from pathlib import Path

ENTRY = 'Two hundred guests, mic squealing, my toast. "She said no the first\u2014 first time he asked, I mean. In college. That was college."'


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
