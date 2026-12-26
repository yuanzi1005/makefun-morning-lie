"""The small lie told every morning, in one sentence.

Not the annual resolutions about early nights or the gym, but
the daily time illusion: plenty of time, claimed at 7:46 by
someone in one sock with wet hair and no keys, while the 7:50
bus has already made its own decision. The first half sounds
confident; the evidence in the second half convicts him before
the sentence even ends, which is how the lie works in life.

The entry is written to /output/entry.txt when that directory
is available, and always echoed to stdout.
"""

import os

ENTRY = (
    "Plenty of time, I tell myself at 7:46 in one sock, with wet "
    "hair, no keys, and a 7:50 bus that has already decided to "
    "leave without me."
)


def main() -> None:
    # Exactly one sentence, at most 240 characters, no sequel.
    assert len(ENTRY) <= 240, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.count(".") == 1
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    # Confidence first, evidence second, bus last.
    print(ENTRY)  # stdout mirrors entry.txt exactly


if __name__ == "__main__":
    main()
