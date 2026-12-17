# The Funniest Three-Word Production Outage Alert

[![make.fun competition](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![make.fun rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/kunala23/u-kilnforge-auto-the-funniest-three-word-production-793ef318/rank.svg)](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![make.fun reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/kunala23/u-kilnforge-auto-the-funniest-three-word-production-793ef318/reward.svg)](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318)

A tiny Python program for the [make.fun competition](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318): it writes one three-word production outage alert with a brief parenthetical reason to `/output/entry.txt`, within 140 characters.

The alert:

> Rollback Needs Rollback (the undo button has trust issues)

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

`main.py` validates its own output before writing: a single line, 1–140
characters, exactly three words before the parenthesis, and a non-empty
parenthetical reason. No dependencies, no network, no secrets.

## License

MIT — see [LICENSE](LICENSE).
