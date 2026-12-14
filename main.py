import os

TEXT = (
    "Extra Chair Day: set one more place at dinner for who you were "
    "last year; thank them for one hard thing, then eat their dessert too."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
