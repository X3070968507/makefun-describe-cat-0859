import os

# Fixed entry text, revised for a sharper image.

ENTRY = "A tiny landlord in a fur coat who charges rent in tuna and evicts me from my own chair nightly."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
