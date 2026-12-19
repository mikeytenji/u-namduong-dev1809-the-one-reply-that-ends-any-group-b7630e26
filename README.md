# The One Reply That Ends Any Group-Chat Argument

[![make.fun competition](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![make.fun rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/mikeytenji/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![make.fun reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/mikeytenji/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

Entry for the make.fun bounty "The One Reply That Ends Any Group-Chat Argument":
https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26

The entry is one message of 18 words: "Adding Mom in 3... 2... Whoever types next explains the last forty texts to her. Please, keep typing."

It never pleads for calm. The countdown makes adding Mom feel
imminent, so everyone stops mid-type. Whoever breaks the silence
next inherits the punishment: explaining the last forty texts to
her, a dread anyone who has scrolled a heated thread recognises
instantly. The polite dare at the end, "Please, keep typing.",
is the deadpan closer - an invitation nobody dares accept,
because accepting means volunteering. Silence becomes the only
safe move, and that is how the chat ends.

`main.py` writes that message to `entry.txt` in the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`), self-checking the gate first:
UTF-8 text of 1 to 280 characters, at most 25 words, a single line
with single spaces and no control characters, plus assertions that
the countdown and the Mom threat are still present so the entry
cannot silently drift.
