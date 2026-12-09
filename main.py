#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Cat's One-Line Review of Your Life Choices.
Prints exactly one line."""
import sys

LINE = 'My human bought a $200 cat tree, and I have chosen, for the 400th consecutive day, the cardboard box it came in — management remains unimpressed with management.'

def main() -> None:
    sys.stdout.write(LINE + "\n")

if __name__ == "__main__":
    main()
