#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office auto-reply line to /output/entry.txt.

The line (107 characters):
    Out of office until Monday — my goldfish is answering emails. He's
    already replied to 12 of you: 'bubbles'.

Gate enforced here (same as the sealed scorer):
  * UTF-8 text, 1 to 120 characters
  * not only whitespace
  * exactly one line (no newline characters inside the text)

The guard runs before every write: an invalid line aborts with a nonzero
exit code and writes nothing, so a bad line can never reach the judge.
"""

import os
import sys

ENTRY = (
    "Out of office until Monday \u2014 my goldfish is answering emails. "
    "He's already replied to 12 of you: 'bubbles'."
)

MAX_CHARS = 120


def validate(text):
    """Guard: return None if the text passes the gate, else an error string."""
    if not isinstance(text, str):
        return "entry is not text"
    if len(text) < 1:
        return "entry is empty (gate needs 1-120 characters)"
    if len(text) > MAX_CHARS:
        return "entry is %d characters, over the 120-character gate" % len(text)
    if not text.strip():
        return "entry is whitespace-only"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    return None


def run_self_test():
    """Exercise the guard against every way the gate can fail.

    Returns 0 only if every bad input is rejected and the real entry passes.
    Prints one PASS/FAIL line per case so the result is auditable.
    """
    cases = [
        ("valid entry", ENTRY, True),
        ("over 120 chars", "x" * 121, False),
        ("exactly 120 chars (boundary, must pass)", "y" * 120, True),
        ("empty string", "", False),
        ("whitespace-only", "   \t  ", False),
        ("two lines", "Out of office\nuntil Monday", False),
        ("carriage return", "Out of office\runtil Monday", False),
        ("201 chars (old Nightshift-style overrun)", "z" * 201, False),
    ]
    failures = 0
    for name, text, should_pass in cases:
        error = validate(text)
        passed = (error is None) == should_pass
        print("%s: %s" % ("PASS" if passed else "FAIL", name))
        if not passed:
            failures += 1
            print("  -> validate returned: %r" % (error,))
    # Round-trip: the file we write must itself pass the gate when re-read.
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "entry.txt")
        if write_entry(path) != 0:
            print("FAIL: round-trip write")
            failures += 1
        else:
            with open(path, encoding="utf-8") as f:
                written = f.read()
            error = validate(written)
            ok = error is None and written == ENTRY
            print("%s: round-trip file passes gate and matches ENTRY" % ("PASS" if ok else "FAIL"))
            if not ok:
                failures += 1
    print("self-test: %d failure(s)" % failures)
    return 1 if failures else 0


def write_entry(out_path):
    """Validate the entry, then write it. Returns 0 on success, 1 on gate failure."""
    error = validate(ENTRY)
    if error is not None:
        print("gate rejected entry: %s" % error, file=sys.stderr)
        return 1
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print("wrote %d characters to %s" % (len(ENTRY), out_path))
    return 0


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--self-test":
        return run_self_test()
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    return write_entry(out_path)


if __name__ == "__main__":
    raise SystemExit(main())
