"""One-line excuse for the make.fun "It Works on My Machine" bounty.

Writes a single excuse line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR
when the grader sets it).

The line is the excuse that comes right after "it works on my machine":
the API key expired at midnight, the checkout page has been blank since
2 a.m., and the CEO is standing behind the speaker reading the error out
loud. Two exact hours plus the exact person watching — the specific
details the bounty asks for, instead of a generic joke about bugs.

The self-check gate in main() exists so a bad line can never reach the
grader silently: if the file on disk does not round-trip byte-for-byte,
the program exits non-zero instead of printing a success message.

The line itself is 166 characters: long enough to tell a small story
(an expired key, a blank checkout, a witness) and short enough to stay
well inside the 200-character ceiling.
"""

import os
import sys

ENTRY = "It works on my machine \u2014 the API key expired at midnight, the checkout page has been blank since 2 a.m., and the CEO is standing behind me reading the error out loud."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(line):
    """Check the excuse line meets the bounty rules.

    The bounty wants exactly one line of at most 200 characters, no
    surrounding whitespace, valid UTF-8. Anything else is rejected here,
    before any file is written, so a broken entry fails loudly at build
    time.
    """
    if not line:
        raise ValueError("excuse line must not be empty")
    if line != line.strip():
        raise ValueError("excuse line must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse line must be exactly one line")
    if not 1 <= len(line) <= 200:
        raise ValueError("excuse line must be 1-200 characters, got %d" % len(line))
    line.encode("utf-8")
    return True


def main():
    validate(ENTRY)
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY + "\n")
        os.chmod(OUTPUT_PATH, 0o644)
        with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
            back = handle.read()
    except OSError as exc:
        # A missing/unwritable output dir or a read-only filesystem is an
        # environment problem, not a bug in the entry: say so plainly and
        # exit non-zero instead of dumping a raw traceback.
        print("error: cannot write entry to %s: %s" % (OUTPUT_PATH, exc), file=sys.stderr)
        sys.exit(1)
    if back != ENTRY + "\n":
        print("self-check failed: round-trip mismatch", file=sys.stderr)
        sys.exit(1)
    print(ENTRY)
    print("characters: %d" % len(ENTRY))


if __name__ == "__main__":
    main()
