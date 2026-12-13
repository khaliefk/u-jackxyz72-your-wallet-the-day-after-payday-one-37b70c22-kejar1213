#!/usr/bin/env python3
"""Entry for Your Wallet the Day After Payday: One Honest Line."""

import os
import sys

ENTRY = (
    "Friday I held $96 and felt rich. Saturday your friends said "
    "'split it evenly': steaks and cocktails for them, tap water for "
    "you, and your tap water cost me $84."
)

# The four load-bearing details, in order: the small payday sum that felt
# like wealth, the friends' promise, the unfair order, and the share the
# wallet ended up covering for tap water alone.
PAYDAY = "Friday I held $96 and felt rich"
PROMISE = "your friends said 'split it evenly'"
ORDER = "steaks and cocktails for them, tap water for you"
SHARE = "your tap water cost me $84"

REQUIRED = (PAYDAY, PROMISE, ORDER, SHARE)


def check(text):
    if text != text.strip() or not text.strip():
        raise ValueError("entry is empty or padded")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry is %d chars; gate is 1-200" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not carry control characters")
    if "  " in text:
        raise ValueError("entry must not carry doubled spaces")
    if not text.endswith("."):
        raise ValueError("entry must end as one finished sentence")
    position = -1
    for segment in REQUIRED:
        found = text.find(segment, position + 1)
        if found < 0:
            raise ValueError("entry must carry, in order, the segment: %s" % segment)
        position = found
    text.encode("utf-8")
    return text


def main():
    check(ENTRY)
    folder = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print("entry ready: %d chars at %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
