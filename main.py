"""Text From Dad entry.

v5 GPS cluster: not lost, scenic route, there at 6 or 6:40 if the
road has a hardware store.
"""
import os

LINE = (
    "I'm not lost, the GPS is taking the scenic route. Tell your "
    "mother we'll be there at 6, or 6:40 if this road has a hardware "
    "store. - Dad"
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
