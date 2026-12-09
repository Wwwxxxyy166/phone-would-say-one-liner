"""Entry for the make.fun bounty "The Funniest Thing Your Phone Would Say".

Writes the one-line entry to /output/entry.txt as UTF-8 text with no
trailing newline.
"""

import os

LINE = "I've been at 1% for three hours, I've silenced 47 notifications for you, and you still pick me up just to check the time — at this point I'm not your phone, I'm your emotional support brick."


def main():
    # Deterministic: always writes exactly LINE, nothing else, no newline.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
