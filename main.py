"""Text From Dad entry.

v3 money cluster: sent the $40, memo says for gas so mother thinks
dad is responsible, spend it on gas.
"""
import os

LINE = (
    "I sent the $40. The memo says 'for gas' so your mother thinks I'm "
    "responsible. Spend it on gas, and send me a photo of the pump. "
    "- Dad"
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
