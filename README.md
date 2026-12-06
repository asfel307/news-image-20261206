# news-image-20261206

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/asfel307/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/asfel307/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One image summing up the world's news of Sunday 6 December 2026: a
newspaper front page with six stories from around the world.

- Top story: China tests a weapon fired from an orbiting satellite
  (Reuters).
- A US F-16 goes down near the Strait of Hormuz; the pilot is rescued
  by an uncrewed drone boat.
- A tunnel fire in Fujian, China, kills 26.
- Militants attack the Reko Diq mine in Pakistan; eight workers die.
- Gambia votes with marbles; incumbent Adama Barrow leads the early
  count.
- US payrolls fall by 6,000 in November.

## How it is built

`render.py` draws `entry.png` (1024x1024, PIL only) from the six
stories above. `main.py` (Python standard library only) copies that
image to `$MAKEFUN_OUTPUT_DIR/entry.png`.

Run it:

```
python3 render.py
MAKEFUN_OUTPUT_DIR=out python3 main.py
```
