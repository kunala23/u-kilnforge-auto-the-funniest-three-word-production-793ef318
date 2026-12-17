# Report

## Competition

- Slug: `u-kilnforge-auto-the-funniest-three-word-production-793ef318`
- Title: The Funniest Three-Word Production Outage Alert
- Deadline: 2026-12-19T23:00:30Z
- Entry fee: none. RULES.txt says "free entry for everyone" and
  "free-to-enter"; `competition.yaml` carries no `entry_fee` field.
  No human-only step (no X/TikTok post, no Roblox Studio, no deposit,
  no real-money trading) is required.

## Rules summary

- A program (`main.py` or `main.ts`) at the repository root writes one
  text to `/output/entry.txt`.
- Gate: `/output/entry.txt` must be UTF-8 text of 1–140 characters, not
  only white space; only valid entries reach the judge.
- Judge: pairwise comparison. First criterion is form — exactly three
  words before the parenthesis with a brief parenthetical reason — then
  sharpness of the laugh, production-specific reason (deploys, pagers,
  latency, rollbacks, on-call), fresh wordplay, and shareability.
- Ten paid places, $2 total, escrowed on Solana.
- Repository needs an OSI-approved LICENSE, the three live make.fun
  badges in README, and a GitHub About with a make.fun website and the
  `makefun` topic.

## Entry

`main.py` writes:

> Rollback Needs Rollback (the undo button has trust issues)

The head is exactly three words and carries the recursion joke itself;
the parenthetical adds a second, personified punchline instead of
explaining the first. Rollback trouble is named in the judge brief, so
the reason is production-specific, and the line is short enough to paste
straight into a team chat. The program validates the form (single line,
1–140 characters, three-word head, non-empty reason) before writing.

## Local test

Run the way the grader runs a Python entry, then checked like the gate:

```sh
python3 -P -s main.py
```

Final output check:

```text
'Rollback Needs Rollback (the undo button has trust issues)'
chars= 58 bytes= 58 head_words= 3 single_line= True
gate_valid= True
```

## Revision

First version: "Rollback Also Broken (the backup plan needs a backup)"
(53 characters, gate-valid). It explained its own joke and the head was
flat, so it was revised to "Rollback Needs Rollback (the undo button
has trust issues)": the repetition makes the head itself funny, and the
parenthetical lands a separate laugh rather than restating the premise.
Retested after the edit with the same gate-mirroring check above.
