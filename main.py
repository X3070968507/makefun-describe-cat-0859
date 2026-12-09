#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry."""

import os

ENTRY = "Miso, my tabby with one kinked whisker, drags my left shoe into the bathtub at 3:07 a.m., climbs in, and sails it like she pays rent."


def main() -> None:
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
