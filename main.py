ENTRY = "Sorry I was away all weekend — catching up now. I don't have weekends. I spent all 48 hours redesigning the logo 214 times."


def main():
    import os

    assert ENTRY, "ENTRY must not be empty"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must be a single line"
    assert 1 <= len(ENTRY) <= 160, "ENTRY must be 1-160 characters"
    ENTRY.encode("utf-8")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        roundtrip = f.read()

    assert roundtrip == ENTRY, "round-trip mismatch"
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
