import os

TEXT = "Smash a beef patty on a screaming-hot griddle, season, melt American cheese on top, stack on toasted brioche with pickles, onion, lettuce, tomato, secret sauce."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
