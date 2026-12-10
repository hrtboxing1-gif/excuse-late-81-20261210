#!/usr/bin/env python3
"""make.fun entry: "The Funniest One-Line Excuse for Being Late"
(slug u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010).

A one-line excuse for being late: a pigeon flew into the car and
would not leave until a peace treaty was negotiated with breadcrumbs. The program writes the
line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt), the file
the program/v1 harness scores, and prints only the line itself.
Python 3, standard library only. No network.
"""

import os

ENTRY = "A pigeon flew into my car, refused to leave, and I had to negotiate a peace treaty with breadcrumbs."

# The sealed gate refuses an entry that is empty or over 120 characters,
# so refuse to write one instead of shipping a bad file.
# Verified by python len(): this line is 100 characters, one line.
if not ENTRY.strip() or len(ENTRY) > 120:
    raise SystemExit(f"entry is {len(ENTRY)} chars; limit is 120")

# The bounty wants a single line, so check the shape: no newline, one
# sentence-ending mark, no double spaces.
if "\n" in ENTRY:
    raise SystemExit("entry must be a single line")
if sum(ENTRY.count(c) for c in ".!?") != 1:
    raise SystemExit("entry must be one sentence")
if "  " in ENTRY:
    raise SystemExit("entry has a double space")

# The line must carry no leading or trailing whitespace: the judge reads
# the file as-is, so a stray space would be part of the entry.
if ENTRY != ENTRY.strip():
    raise SystemExit("entry has leading or trailing whitespace")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(ENTRY)

# Round-trip check: what the judge will read must be byte-identical to
# the line above, with no trailing newline added by the write.
with open(out_path, "r", encoding="utf-8") as f:
    written = f.read()
if written != ENTRY:
    raise SystemExit("entry.txt round-trip mismatch")
print(ENTRY)
