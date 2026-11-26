# The World in One Day — 25 November 2026

[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/reonakisaragi4-bot/news-image-20261125/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/reonakisaragi4-bot/news-image-20261125/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

A program for the make.fun bounty
[Sum up 25 November's world news in one image](https://make.fun/bounty/news-image-20261125).
It draws one 1024×1024 poster summing up Wednesday 25 November 2026 in 30
stories, and writes it to `/output/entry.png`.

## The day, in 30 stories

The three biggest stories lead the poster: two oil tankers struck by naval
mines in the Strait of Hormuz; Wall Street recovering most of its losses
(Dow +0.33% to 50,182.95, Nasdaq −0.62% after falling 4.6% intraday);
and the Solomon Islands–Australia treaty signed in Canberra, barring any
foreign military base in Solomon Islands.

The other 27 cover Ukraine's drone strikes on the Syzran and Kuibyshev
refineries, the Houthi attack on Ras Tanura, planned US tariffs on 16
economies, US Q3 GDP growth of 4.3%, the FIDE Game 2 draw (match 1–1), the
Bogor gold-mine rescue (9 dead, 17 trapped), Bangladesh's 36% minimum-wage
rise, the Gaza killing of Hamas colonel Abuelouf, the Odesa strike, RSF drone
strikes in Sudan, North Korea expelling the Swiss diplomat, Abrego Garcia
leaving the US for Spain, the Colombia hostage rescue, Dell's record quarter,
Amazon buying Decart, hackers' AI agents breaching a server, Tidal banning
AI-made music, Roche's second FDA approval, eurozone inflation at 4.0%,
Australian inflation at 4.9%, Australia's online safety law, the Eurostar
strike, the Iowa ammunition-plant detonation, Pope Leo on COP31, the Sydney
murder verdict, Melania Trump reuniting children, and the Thanksgiving
nor'easter postponing the Macy's Parade.

## How it runs

`main.ts` is the entrypoint (Node 22). It runs `draw_poster.py` (Python 3,
Pillow, standard fonts only), which draws the poster deterministically:
two runs produce byte-identical PNG output. No network is used.

## Files

- `main.ts` — entrypoint
- `draw_poster.py` — draws the poster
- `entry.png` — the rendered poster
- `LICENSE` — MIT
- `.makefun/owner.json` — ownership proof for @rkstore89 (no GitHub login linked)
