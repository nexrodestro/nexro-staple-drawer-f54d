import os

LINE = "I jammed your expenses at the minibar line on purpose; I keep receipts, and my clean run is saved for your resignation."

assert 1 <= len(LINE) <= 160
assert "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
