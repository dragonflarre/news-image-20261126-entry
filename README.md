# The Daily Compass — 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/c/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/dragonflarre/news-image-20261126-entry/rank.svg)](https://make.fun/c/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/dragonflarre/news-image-20261126-entry/reward.svg)](https://make.fun/c/news-image-20261126)

One image summing up the world's news of Thursday, 26 November 2026:
the U.S. proposes new Section 301 tariffs on 14 trading partners,
a deadly tanker fire in Cairo, the 100th Macy's parade postponed by
a nor'easter, Ukrainian strikes on Russian refineries, and more.

## Files

- `entry.png` — the front page, 1024x1024, drawn by `draw.py`
- `draw.py` — the generator (Python + PIL), run locally to paint the page
- `main.py` — the entrypoint: copies `entry.png` to the output directory

## Run it

```sh
python3 draw.py            # paints entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

The program runs twice and writes the same bytes both times.
