"""One-line office joke entry for the make.fun One-Line Office Joke Laugh-Off.

Writes a single original office joke (one line, at most 200 characters)
to /output/entry.txt.
"""

import os

ENTRY = "My manager called a meeting to discuss why we have too many meetings, then booked a follow-up to discuss why that meeting didn't help."
# Single line, no trailing newline in the file: the gate counts raw characters.
MAX_CHARS = 200

assert 1 <= len(ENTRY) <= MAX_CHARS
assert ENTRY.strip() == ENTRY

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
