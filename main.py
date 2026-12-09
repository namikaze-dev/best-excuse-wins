"""The funniest excuse for missing a deadline, in a single sentence.

The excuse is built from a morning everyone recognises: the laptop
decides 9 a.m. is the perfect moment to update, restarts twice, and
then — with perfect manners — asks its victim to rate the experience.
The turn is the last clause: the machine that caused the delay wants
a five-star review for it. It is specific, sayable out loud, and needs
no extra context to land. The whole excuse is a single line, written
out to the entry file when this script runs.
"""
import os

TEXT = "I missed the deadline because my laptop updated at 9 a.m., restarted twice, and then asked me to rate the experience."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"Wrote {len(TEXT)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
