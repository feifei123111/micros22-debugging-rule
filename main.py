#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Contest u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.
Writes one sentence, at most 200 characters: a debugging rule that names
one real trap and one concrete action usable today.

Candidates (one sentence each):
1. When the bug makes no sense, assume your assumption is wrong: add one print at the exact line you trust most, and read what it actually says.
2. Never trust the cache: when a fix 'doesn't work,' restart clean and re-run before touching another line of code.
3. If you've stared at the same function for twenty minutes, explain it out loud to a rubber duck — the bug is in the sentence you stumble over.
4. Reproduce first, fix second: if you can't trigger the bug on demand, you're guessing, so write the smallest failing case before changing anything.
5. When the error points at line 40, the bug lives at line 12: check the data going in before the code that complains.

PICK: #4 — names the trap (debugging by guessing, with no reproduction)
and gives the concrete action (write the smallest failing case first).
~155 chars, under 200.

Revision (round 2): "you're guessing, so write" became "you're guessing —
write" — the em-dash turns the advice into a command and drops a word.
Final: ~153 chars, under 200.
"""

import os

ENTRY = "Reproduce first, fix second: if you can't trigger the bug on demand you're guessing — write the smallest failing case before changing anything."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
