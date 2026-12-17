import os

ENTRY = "Your Honor, my pillow staged a hostage situation: it was warm, I was weak, and the snooze button testified against me."


def validate(entry):
    assert 1 <= len(entry) <= 160, "entry must be 1-160 characters"
    assert "\n" not in entry, "entry must be one line"
    assert "http" not in entry.lower() and "www." not in entry.lower(), "no links"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"chars={len(ENTRY)}")


if __name__ == "__main__":
    main()
