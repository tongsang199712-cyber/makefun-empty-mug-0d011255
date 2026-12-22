import os

LINE = "hi, your mug. empty since 11, sitting here like a tiny ceramic ghost. it's 3pm — refill me before i start texting the kettle for help."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
