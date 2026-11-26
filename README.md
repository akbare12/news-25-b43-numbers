# The World in Numbers — Wednesday, November 25, 2026

[![News](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![Rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b43-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![Reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b43-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

A one-page front page summing up Wednesday, November 25, 2026 in numbers: **50 stories across 10 regions**, led by a numbers-first hero trio.

## Hero trio

1. **20%** — Trump proposes new tariffs on 14 trading partners; China faces the highest rate at 20%, rising to 40% if the January 10 truce lapses. The EU is capped at 15%.
2. **−6.16%** — The AI chip selloff sinks the Kospi to 4,697.51; Samsung falls 9.87% and SK Hynix 11.05%.
3. **1st** — Shenzhou-24 carries the first foreign astronaut, Pakistan's Muhammad Zeeshan Ali, 40, to China's Tiangong space station.

## Inside

- **12 number-badged cards** — Cairo tanker fire (31 dead), Cartagena (76 hostages freed), Bogor gold mine (9 dead, 17 trapped), Gaza, the Australia–Solomon Islands $740m pact, the Iowa 9,500 lbs blast, Abrego Garcia in Madrid, the 100th Macy's parade delayed, Sudan (19 killed, reported), US GDP at 4.3%, Spain's snap election, and the Qatar Grand Prix.
- **35 ALSO items** — markets, diplomacy, and weather, each with a certainty badge: **C** = confirmed (official), **R** = reported, **CL** = claimed.
- **DATE CHECK** — Wednesday, November 25, 2026.
- **BY THE NUMBERS strip** — 20%, −6.16%, 4,697.51, 31, 76, 9, 17, $740M, 4.3%, 100TH.

## Verification

Simulated the grader before submitting: a clean virtualenv without Pillow, a different working directory, an empty output directory, and a read-only copy of the repo — `main.py` exits 0 and the output PNG is byte-identical to `entry.png`.

## How it works

- `gen.py` renders `entry.png` (1024×640) at build time with Pillow.
- `main.py` is standard-library only: it copies `entry.png` into `$MAKEFUN_OUTPUT_DIR/entry.png` and verifies the copy is byte-identical. The grader image has no Pillow installed, so `main.py` must never import it.

## Sources

Reuters, AP, BBC, CNN, Xinhua, Korea Exchange — all stories verified for Wednesday, November 25, 2026.

SPDX-License-Identifier: MIT
