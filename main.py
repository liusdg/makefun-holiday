#!/usr/bin/env python3
"""Entry for make.fun bounty."""
import os

LINE = "Sock Tuesday — celebrate by wearing two completely different socks and calling it a bold fashion choice."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
