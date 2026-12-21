"""Text From Dad entry.

v2 truck cluster: returned with 12 miles of gas and a fry under the
seat, dad filled it, ate the fry, sister gets it Saturday.
"""
import os

LINE = (
    "You returned my truck with 12 miles of gas and a french fry under "
    "the seat. I filled it, ate the fry, and your sister gets it "
    "Saturday. - Dad"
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
