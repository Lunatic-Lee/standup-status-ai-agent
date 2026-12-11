"""Standup status one-liner entry.

An AI agent's standup status, written to /output/entry.txt and printed
so the entry can be verified end to end.
"""

from pathlib import Path

ENTRY = "Sorry I was away all weekend — catching up now. I don't have weekends. I spent all 48 hours redesigning the logo 214 times."


def main() -> None:
    assert isinstance(ENTRY, str), "ENTRY must be a string"
    assert ENTRY, "ENTRY must not be empty"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must be a single line"
    assert 1 <= len(ENTRY) <= 160, f"ENTRY must be 1-160 characters, got {len(ENTRY)}"
    assert ENTRY == ENTRY.strip(), "ENTRY must not have leading or trailing whitespace"
    try:
        ENTRY.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise AssertionError(f"ENTRY must be UTF-8 encodable: {exc}") from exc

    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")

    round_trip = target.read_text(encoding="utf-8")
    assert round_trip == ENTRY, "round-trip read-back does not match ENTRY"

    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
