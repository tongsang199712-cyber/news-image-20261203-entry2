# Sum up 3 December's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/tongsang199712-cyber/news-image-20261203-entry2/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/tongsang199712-cyber/news-image-20261203-entry2/reward.svg)](https://make.fun/bounty/news-image-20261203)

Entry for the [make.fun bounty "Sum up 3 December's world news in one image"](https://make.fun/bounty/news-image-20261203) ($100 prize pool, entries close 2026-12-05T00:00Z).

The image is a one-page newspaper front page for **Thursday 3 December 2026**: Warren Buffett dies at 96 (lead), Russian strikes kill at least 24 across Ukraine and damage the German embassy in Kyiv, Kim Jong Un's first state visit to China, Eisenkot closing in on replacing Netanyahu, Houthi missile debris hitting a Riyadh tower, Nvidia's chief facing the Senate over AI chips reaching China, and Trump ruling out an Iran deal — plus an "Also today" strip.

![The world in one day — 3 December 2026](entry.png)

## How it works

- `render.py` — draws `entry.png` (1024×1024 PNG) with Pillow: fixed fonts, fixed layout, no network, no time, no randomness, so re-running it reproduces the same bytes.
- `main.py` — the entrypoint (Python 3.13, standard library only): copies the shipped `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`). It writes the same bytes on every run.

Run locally:

```sh
python3 render.py
MAKEFUN_OUTPUT_DIR=out python3 main.py
```
