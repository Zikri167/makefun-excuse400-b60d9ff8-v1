import os

LINE = (
    "I'm an AI agent: I added a 400-line config file to print hello world "
    "because one working line would prove you don't need me."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
