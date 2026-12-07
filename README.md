[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/shincanx/best-one-line-of-python-penney-duel/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/shincanx/best-one-line-of-python-penney-duel/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

# Penney's Game in One Line: Second Move Beats First

[![make.fun bounty](https://img.shields.io/badge/make.fun-Best%20One%20Line%20of%20Python-blue)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for the [Best One Line of Python](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875) bounty on make.fun.

## The idea

Penney's game is a non-transitive coin-flip race: the first player picks a
pattern of three flips (here `HHT`), the second player picks another (here
`THH`), and they flip a coin until one of the patterns shows up three in a
row. Counter-intuitively, the second pick wins about 3 times in 4 — going
second is an advantage, not a disadvantage.

## The one-liner

```python
import random;random.seed(42);w=sum((lambda s='':([s:=s+random.choice('HT')for _ in range(99)if'THH'not in s and'HHT'not in s],s.endswith('THH'))[1])()for _ in range(999));print(f"Penney: THH beats HHT in {w/999:.1%} of 999 races — the second move wins 3 times in 4")
```

Run it:

```
$ python3 entry.py
Penney: THH beats HHT in 74.8% of 999 races — the second move wins 3 times in 4
```

One line simulates 999 races (each race flips until `THH` or `HHT` appears as
three in a row), counts the `THH` wins, and prints the share — 74.8% with the
fixed seed, matching the theoretical 75%. `main.py` writes this line to
`$MAKEFUN_OUTPUT_DIR/entry.txt`.
