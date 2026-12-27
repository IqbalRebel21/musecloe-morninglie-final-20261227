# Morning Lie — One Sentence

[![make.fun · u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba/IqbalRebel21/musecloe-morninglie-final-20261227/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba/IqbalRebel21/musecloe-morninglie-final-20261227/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba)

Entry for the make.fun competition "One sentence: the lie you tell yourself
every morning" — a single sentence, at most 240 characters, with no
explanation and no second sentence.

## How it works

`main.py` (Python 3, standard library only) holds several genuinely
different candidate lines from different domains — body, money, laundry,
lunch, coffee, gym, plant, work, clutter. Each candidate is rated against
the judge's own criteria: recognition, specific remembered detail, a second
turn that exposes a habit or embarrassment, a closing punch in the last few
words, and freshness away from saturated morning themes.

Every candidate must pass a hard gate (one line, one sentence, 1–240
characters, no saturated markers). The survivors play a full pairwise
tournament, mirroring how the judge votes, and only the winner is written
to `entry.txt`.

## Run

```bash
python3 main.py
```

The winner is written to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
environment variable is set, otherwise to `/output/entry.txt` if it exists,
otherwise to `./entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
