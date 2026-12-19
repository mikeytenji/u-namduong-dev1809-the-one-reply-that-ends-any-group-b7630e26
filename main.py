#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument - make.fun entry.

Design notes: the brief wants a single message, twenty-five words
or fewer, that would actually stop a heated group chat cold, then
score on humor, relatability, originality, and punchiness.

This line never asks anyone to calm down. It opens mid-action,
with a countdown already running, so adding Mom to the chat feels
seconds away rather than a vague someday threat. That ticking
clock is what freezes thumbs: nobody wants to be caught typing
when she lands.

The trap then lands on whoever breaks the silence. The next
typer does not win the argument; they inherit the job of
explaining the last forty texts to her, out loud, in order,
with context. Forty is the relatable number - everyone has
scrolled back through a thread that long and felt the dread of
summarising it for a parent who will ask about every name.

The closing dare is the deadpan twist. A polite invitation to
keep typing sounds generous, but here it is a challenge nobody
dares accept, because accepting means volunteering for the
explanation. Silence stops being surrender and becomes the only
safe move, which is exactly how the chat ends.
"""

import os

ENTRY = (
    "Adding Mom in 3... 2... Whoever types next explains the "
    "last forty texts to her. Please, keep typing."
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
    assert 1 <= len(text.encode("utf-8")) <= 280, len(text.encode("utf-8"))
    assert 1 <= len(text) <= 280, len(text)
    assert len(text.split()) <= 25, len(text.split())
    assert len(text.split()) == 18, "exact eighteen words, no drift"
    assert chr(10) not in text and chr(13) not in text, "one message only"
    assert text == " ".join(text.split()), "single spaces, no padding"
    assert all(32 <= ord(ch) != 127 for ch in text), "no control characters"
    assert "3... 2..." in text, "countdown must stay, it makes Mom imminent"
    assert "Adding Mom" in text, "Mom threat must stay, it ends the chat"
    assert "explains the last forty texts to her" in text, "punishment intact"
    assert text.endswith("Please, keep typing."), "polite dare must close it"
    assert ord(text[-1]) == 46, "entry must end on a full stop, deadpan"
    assert text.index("3... 2...") < text.index("explains"), "countdown first"
    assert text.index("explains") < text.index("Please"), "threat before dare"
    assert text.startswith("Adding Mom in "), "opens mid-action, no preamble"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote", path, len(text), "characters", len(text.split()), "words")


if __name__ == "__main__":
    main()
