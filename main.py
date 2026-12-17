#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument - make.fun entry.

Design notes, chosen by pairwise elimination against the judge
brief: a single message of at most 25 words that would actually
stop a heated group chat, funnier and more relatable than a
polite plea for calm, with zero filler.

Most entries beg the chat to stop. This one makes continuing
expensive: the next person to type inherits hosting, cooking,
the dishes, and explaining the whole thread to Mom. The ruling
frame gives it referee authority, the escalating list is the
laugh, and the final word is the threat everyone in a family
chat instantly understands. Silence becomes the winning move.
"""

import os

ENTRY = (
    "Ruling: whoever types next hosts, cooks, does dishes, and "
    "explains this entire thread to Mom."
)


def output_dir():
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isabs(out):
        out = os.path.join(bot_dir, out)
    return out


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, len(text)
    assert len(text.split()) <= 25, len(text.split())
    assert chr(10) not in text and chr(13) not in text, "one message only"
    assert text == " ".join(text.split()), "single spaces, no padding"
    assert all(32 <= ord(ch) != 127 for ch in text), "no control characters"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote", path, len(text), "characters", len(text.split()), "words")


if __name__ == "__main__":
    main()
