"""Text From Dad entry.

v4 garage fridge cluster: last Coke moved for oat milk, dad drank
the oat milk out of spite, it was fine, do not tell mother.
"""
import os

LINE = (
    "You moved my last Coke in the garage fridge to make room for oat "
    "milk. I drank the oat milk out of spite. It was fine. Don't tell "
    "your mother. - Dad"
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
