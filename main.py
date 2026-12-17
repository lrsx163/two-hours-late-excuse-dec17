import os

# Entry text is 126 bytes in UTF-8 (em dash is 3 bytes); keep it unchanged.
OUTPUT_PATH = "/output/entry.txt"

TEXT = (
    "Boss, sorry \u2014 my cat sat on my phone, butt-snoozed all six alarms, "
    "then stared me awake two hours late. Omw, coffee's on me."
)


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    path = OUTPUT_PATH
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
