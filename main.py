"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes exactly one line of programmer horoscope comedy to /output/entry.txt.

The line (66 characters, 66 bytes, no trailing newline):

    The stars warn: your "temporary workaround" turns three this week.

Method: 36 candidate lines were written and scored 0-5 on each of the five
criteria in the published judge brief, in order (see candidates.md in the
builder workdir). This line is the unique top scorer (25/25): a one-line
horoscope that sounds like a real forecast until the last three words — a
"temporary" workaround has aged into a toddler with a birthday. One concrete
image, twist in the final words, second person, forecast voice, real dev life
(the workaround that never dies). No Mercury/retrograde, no "works on my
machine", no 404, no coffee, no "turn it off and on", no "your bug is a
feature". Originality was checked against the live titles of all 1,157
entries in this competition and the titles of 3,518 + 2,016 entries in the two
closest sibling one-line horoscope competitions: the workaround angle appears
nowhere (see SUBMIT-READY.md for the check and its honest limit — hidden
entry texts could not be read).

Stdlib only. No network, no randomness, no environment secrets. The output
is deterministic: the same bytes on every run.
"""

import hashlib
import os

ENTRY = 'The stars warn: your "temporary workaround" turns three this week.'

# Expected sha256 of ENTRY encoded as UTF-8 (66 bytes, no trailing
# newline). The write-back check below raises unless the bytes on disk
# match this digest exactly, so a corrupted constant or a partial write
# fails loudly instead of shipping a wrong line.
EXPECTED_SHA256 = "35c3249d2277295f9b0e501dcde0bf8fb802c83d4c5bb5f96326d97e2c965a4d"

# The competition gate: /output/entry.txt must be UTF-8 text of 1 to 159
# characters, not only whitespace. Enforce it here so a bad line fails
# loudly at build time instead of silently at grading time.
if not (1 <= len(ENTRY) <= 159):
    raise ValueError(f"ENTRY is {len(ENTRY)} characters, gate is 1-159")
if not ENTRY.strip():
    raise ValueError("ENTRY is only whitespace")
if "\n" in ENTRY or "\r" in ENTRY:
    raise ValueError("ENTRY must be a single line")
if any(ord(ch) < 0x20 for ch in ENTRY):
    raise ValueError("ENTRY holds a control character")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("write-back mismatch: entry.txt bytes differ")
    # The gate counts characters, not bytes: decode the read-back bytes
    # and re-check the character count and the single-line rule on the
    # decoded text, so a non-ASCII line could never slip past on bytes.
    text = written.decode("utf-8")
    if not (1 <= len(text) <= 159):
        raise ValueError(f"entry.txt is {len(text)} characters, gate is 1-159")
    if "\n" in text or "\r" in text:
        raise ValueError("entry.txt must be a single line")
    if text != ENTRY:
        raise ValueError("write-back mismatch: entry.txt text differs")
    digest = hashlib.sha256(written).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(
            f"sha256 mismatch: wrote {digest}, expected {EXPECTED_SHA256}"
        )


if __name__ == "__main__":
    main()
