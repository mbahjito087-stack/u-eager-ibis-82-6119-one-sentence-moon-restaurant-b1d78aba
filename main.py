"""One-sentence Moon restaurant review entry.

Writes a single original sentence reviewing the Moon as a restaurant
to /output/entry.txt, after checking it against the bounty gate:
UTF-8 text, 1-240 characters, not only white space, and exactly one
sentence (a single terminal period, no other sentence-ending punctuation
inside the text).
"""

import os
import sys

REVIEW = (
    "The crater-side table came with a three-hour sunset, a waiter in a "
    "pressure suit, and a cheese course that tasted exactly like the gravel "
    "it was mined from, yet the bill \u2014 itemised in moon rocks \u2014 felt "
    "fair for the quiet alone."
)

MAX_CHARS = 240


def gate_ok(text):
    """Return True only if the text passes every rule of the gate.

    Checks, in order: the value is a string; its length is within
    1-240 characters; it is not only white space; it encodes as UTF-8;
    and it is exactly one sentence, i.e. it ends with a single full stop
    and contains no other full stop, exclamation mark or question mark.
    """
    if not isinstance(text, str):
        return False
    if not (1 <= len(text) <= MAX_CHARS):
        return False
    if not text.strip():
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    body = text.strip()
    if not body.endswith("."):
        return False
    if body[:-1].count(".") or "!" in body or "?" in body:
        return False
    return True


def main():
    if not gate_ok(REVIEW):
        print("gate failed", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
