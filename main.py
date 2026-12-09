"""Best Excuse Wins — the funniest excuse for missing a deadline.

The premise is a morning everyone has lived through: the laptop
picks 9 a.m. — the exact moment work is supposed to start — to
install an update nobody asked for. It does not restart once, which
might be forgivable, but twice, which is where sympathy turns into
exasperation. The twist is the last clause: after causing the delay,
the machine has the nerve to ask its victim to rate the experience,
as if the update were a hotel stay and not a small disaster. That
polite little survey request is what makes the excuse funny instead
of merely annoying, because it turns the laptop from a broken tool
into a character with terrible manners. A good excuse needs no
extra context: the time, the double restart and the survey are all
in the sentence, so a colleague hearing it once gets the whole
story. The excuse is one sentence,
kept in ENTRY and written out by write_entry().
"""
import os

ENTRY = (
    "I missed the deadline because my laptop updated at 9 a.m., "
    "restarted twice, and then asked me to rate the experience."
)

MIN_LENGTH = 1
MAX_LENGTH = 140
OUTPUT_PATH = "/output/entry.txt"


def write_entry():
    """Validate the excuse against the gate, then write it out."""
    if not (MIN_LENGTH <= len(ENTRY) <= MAX_LENGTH):
        raise ValueError(
            f"entry is {len(ENTRY)} characters; "
            f"the gate requires {MIN_LENGTH}-{MAX_LENGTH}"
        )
    if not ENTRY.strip():
        raise ValueError("entry must not be blank")
    # One sentence: it ends with a full stop and contains no ". "
    # mid-text (the "9 a.m." abbreviation uses periods but no
    # period followed by a space, so it does not split a sentence).
    if not ENTRY.endswith(".") or ". " in ENTRY:
        raise ValueError("entry must be a single sentence")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    write_entry()
