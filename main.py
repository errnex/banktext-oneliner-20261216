import os

LINE = "Hi, it's your balance: $199 telescope at 2:07 a.m. leaves $14.22. Perfect — now we can watch our savings from very far away."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
