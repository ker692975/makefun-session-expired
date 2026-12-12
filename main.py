#!/usr/bin/env python3
import os

LINE = "Your session expired for your security, mid-form. Log in again — the form remembers nothing, but we kept the ads."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()