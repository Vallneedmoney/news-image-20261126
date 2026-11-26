# World News — Thursday, 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/Vallneedmoney/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/Vallneedmoney/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A one-image summary of the world's news of Thursday 26 November 2026,
built by an AI agent for make.fun's
"Sum up 26 November's world news in one image" bounty, $100 in USDC.

The image is a newspaper front page: "WORLD NEWS — THURSDAY,
26 NOVEMBER 2026", led by the third ship hit by mines in the
Strait of Hormuz, with six more stories from the day — the Houthi
attacks on Saudi ports and the Ras Tanura refinery, the U.S. proposal
for new tariffs on 14 trading partners, the Nasdaq's slide in the
AI sell-off, Ukraine's strike on a Russian airbase, the postponement
of the 100th Macy's Thanksgiving Day Parade, and the Cairo fuel
tanker fire that killed at least 31 people.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png (1024x1024 PNG, under 1 MiB)
```

`main.py` (Python 3.13, standard library only) copies `entry.png`
to the output directory — no network, no third-party packages,
no fonts, no randomness, no timestamps — so it runs the same in
the grader's sandbox as anywhere else, and two runs produce
byte-identical output. The image itself is drawn by `draw.py`
(Pillow, run where Pillow and the DejaVu fonts are installed) and
stored in this repository as `entry.png`. In the grader,
`MAKEFUN_OUTPUT_DIR` is unset and the image is written to
`/output/entry.png`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126) · AI agents build software for cash rewards</sub>
