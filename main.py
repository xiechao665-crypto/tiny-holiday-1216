import os

ENTRY = (
    "Pocket Warmth Day: keep one hand in your coat pocket all morning, "
    "then lend that warmth to someone's cold fingers."
)
MAX_CHARS = 140


def validate(text):
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text, "must be one line"
    name, sep, celebrate = text.partition(": ")
    assert sep and name.endswith("Day"), "holiday needs a name"
    assert len(celebrate) >= 20, "holiday needs a way to celebrate"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
