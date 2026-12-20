import os

ENTRY = (
    "Whisk an egg yolk, a spoon of Kewpie mayo and grated garlic in your bowl, "
    "stream in the steaming broth, and it emulsifies into silky, garlicky "
    "tonkotsu cream hugging every strand."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
