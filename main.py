"""Text From Dad entry.

v1 thermostat cluster: mother as witness, 71 back to 68, sticky note,
everyone pretends nobody touched it, dad sign-off.
"""
import os

LINE = (
    "Your mother says the thermostat was at 71. I set it back to 68, "
    "put a sticky note on it, and we're all acting like nobody touched "
    "it. - Dad"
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
