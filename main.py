import os

LINE = "I only pushed your mug one inch; the edge, the fall, and the dramatic shattering were its solo career."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
