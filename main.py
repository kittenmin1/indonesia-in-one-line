"""Indonesia in one line.

A single day, end to end: the sun climbs out of the Bromo caldera
while the valley fog is still deciding whether to lift. By lunch
you are in Padang, facing a plate of rendang that has been simmering
longer than your flight took. Evening finds you in Bali, salt drying
on your skin as the last wave folds under a gold sky. And all day the
people keep pulling you back in -- one more plate, one more story,
one more reason to stay. The country does not fit in a sentence,
but the sentence fits in a day.
"""

ENTRY = (
    "Indonesia: where sunrise over Bromo, lunch of rendang in Padang, "
    "and sunset surf in Bali all fit in one day \u2014 and the people "
    "will insist you stay for a second."
)

MAX_CHARS = 280


def validate(text):
    """Check the entry line is a usable single-line entry."""
    if not text:
        raise ValueError("entry is empty")
    if not text.strip():
        raise ValueError("entry is whitespace only")
    text.encode("utf-8")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )


def pick_output():
    """Prefer /output/entry.txt, fall back to ./output/entry.txt."""
    import os

    for candidate in ("/output/entry.txt", "./output/entry.txt"):
        folder = os.path.dirname(candidate)
        try:
            os.makedirs(folder, exist_ok=True)
            probe = os.path.join(folder, ".write_probe")
            with open(probe, "w") as handle:
                handle.write("ok")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    raise OSError("no writable output directory")


def main():
    validate(ENTRY)
    target = pick_output()
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    with open(target, "r", encoding="utf-8") as handle:
        back = handle.read()
    if back != ENTRY:
        raise ValueError("read-back does not match the entry")
    # The judge reads bytes, not the string in memory: re-check the bytes
    # actually on disk, so a stray trailing newline cannot slip past.
    with open(target, "rb") as handle:
        raw = handle.read()
    if raw.endswith(b"\n"):
        raise ValueError("entry file ends with a trailing newline byte")
    if len(raw.decode("utf-8")) > MAX_CHARS:
        raise ValueError("entry file on disk exceeds the character gate")
    print("wrote %s (%d characters, no trailing newline)" % (target, len(ENTRY)))


if __name__ == "__main__":
    main()
