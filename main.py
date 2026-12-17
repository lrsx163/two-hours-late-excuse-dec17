import os

TEXT = (
    "Boss, sorry \u2014 my cat sat on my phone, butt-snoozed all six alarms, "
    "then stared me awake two hours late. Omw, coffee's on me."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
