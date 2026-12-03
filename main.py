import os
import sys

LINE = "Rooster, this $9 alarm clock crows at dawn so you don't have to \u2014 order today, sleep in tomorrow."


def valid(line):
    if not line.strip() or len(line) > 199:
        return False
    if "\n" in line or "\r" in line:
        return False
    low = line.lower()
    if "rooster" not in low or "alarm clock" not in low or "$" not in line:
        return False
    return True


def main():
    if not valid(LINE):
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
