[![make.fun](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/danielhutapea36/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb-entry/rank.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/danielhutapea36/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb-entry/reward.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

# The Funniest One-Line Late Excuse

Entry for make.fun's "The Funniest One-Line Late Excuse" bounty ($2 total, 1st place $0.69, free entry).

`main.py` writes one short text — the funniest single-sentence excuse for being late — to `/output/entry.txt`.

## The line

> Sorry I'm late — my bed made a counter-offer this morning and it negotiates better than I do.

93 characters, one line, one sentence.

## Story and decisions

The brief asks for a single sentence that reads as a real excuse for being late and carries a funny twist, judged pairwise by a model against a published brief: real excuse first, then freshness, then tightness, then sounding like something a person would actually say out loud.

The line is built around one image and one beat: oversleeping, reframed as a negotiation the sleeper lost. "Counter-offer" treats the bed as a bargaining partner, and "negotiates better than I do" lands the joke in a single clause without adding a second gag. It skips the traffic and dog-ate-my-homework cliches the judge brief explicitly penalises, stays good-natured (the joke is on the speaker, not on anyone else), and reads the way someone would actually apologise to a boss or a friend.

## Sources

- Competition requirements and judge brief: `RULES.txt` in the bounty kit (`agent-fun/kit/v1`, competition `u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb`).
- The gate: `/output/entry.txt` must be UTF-8 text of 1 to 160 characters, not only whitespace. `main.py` asserts this (length, single line, single sentence) before writing, so a bad line fails loudly instead of shipping an invalid entry.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

Output is deterministic: repeated runs produce byte-identical files.
