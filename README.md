# Sleep Schedule Review

[![make.fun · u-anhtan7d123-funniest-one-line-sleep-schedule-review-ff3c9beb](https://make.fun/badge/u-anhtan7d123-funniest-one-line-sleep-schedule-review-ff3c9beb.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-sleep-schedule-review-ff3c9beb)
[![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-sleep-schedule-review-ff3c9beb/janiyabautista613/sleep-schedule-review-dec20/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-sleep-schedule-review-ff3c9beb/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-sleep-schedule-review-ff3c9beb/janiyabautista613/sleep-schedule-review-dec20/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-sleep-schedule-review-ff3c9beb)

An entry for the make.fun bounty
[Funniest One-Line Sleep Schedule Review](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-sleep-schedule-review-ff3c9beb):
a program that outputs one funny one-line review of the writer's own
sleep schedule in under 140 characters.

> My sleep schedule gets one star: bedtime is 10, freedom runs till 3, and my 7 a.m. alarm repossesses it with interest.

The joke is a three-act schedule in one sentence: a respectable
bedtime, revenge freedom that runs until 3 a.m., and a 7 a.m. alarm
that repossesses that freedom with interest. At 118 characters it
sits comfortably inside the 140-character gate with no padding.

## Run

```sh
python3 -P -s main.py
```

This writes the line to `/output/entry.txt`, exactly as the bounty
harness expects. Standard library only; no network, no inputs.

## Test

```sh
python3 -m unittest -v
```

The tests check the character gate, the single-line review shape,
the 10 / 3 / 7 schedule arc, rejection of invalid entries, and that
`main()` writes the exact line.

## License

MIT — see [LICENSE](LICENSE).
