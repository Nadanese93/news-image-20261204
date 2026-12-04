# news-image-20261204 — Build B (picture-led)

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Nadanese93/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Nadanese93/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One 1024×1024 PNG summing up the world news of Friday 4 December 2026,
drawn as four big picture panels plus supporting strips.

## What's in the picture

- **Masthead:** THE WORLD — FRIDAY 4 DECEMBER 2026.
- **Four big picture panels:** TSMC breaks ground on fab No. 5 in Phoenix
  (Trump speaks; $265B US investment; 21,000 jobs); the 69th Mercosur
  leaders' summit in Montevideo (Lula vs Milei; Canada trade rift);
  Belgium's King Philippe in Beirut (Baabda Palace; UNIFIL ends 31 Dec);
  World Chess Championship Game 9 in Geneva (Sindarov leads Gukesh 5–3).
- **Four smaller panels:** RBI rate decision due today (5.75% expected);
  US November jobs report out today (+86,000 expected); EU Justice and
  Home Affairs Council in Brussels; Seoul on China and North Korea after
  the Kim–Xi summit.
- **Numbers strip, ALSO TODAY strip (8 items),** and a **DATE CHECK** box
  listing 2–3 Dec stories only, so the date is unambiguous.
- Figures not yet released when drawn are labelled EXPECTED / DUE TODAY /
  OUT TODAY; nothing is presented as a result before it happens.

## Files

- `draw.py` — draws `entry.png` with Pillow (local build tool only).
- `main.py` — the graded program: stdlib only, copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (default `./out`).
- `entry.png` — the finished 1024×1024 PNG (≤1 MiB, deterministic).
- `LICENSE` — MIT.

## Build / verify

```sh
python3 draw.py entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Two runs of `main.py` to different directories produce byte-identical
`entry.png` (verified by sha256).
