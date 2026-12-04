[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/mokoooo/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/mokoooo/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# The World in One Day — Friday 4 December 2026

This repository holds a single image: a one-page newspaper front page that sums up the world news of Friday 4 December 2026. Four stories share the page — a homecoming in Caracas, a missile interception over Riyadh, a sweeping law signed in Washington, and a boycott that clears the way for a student-backed candidate in Serbia.

## The four stories

- **Venezuela — the exile comes home.** Opposition leader Edmundo González, 77, returns after two years in Spanish exile. Crowds chant "elections now" as María Corina Machado greets him at Caracas airport.
- **The Gulf — a second night of interception.** A Houthi cruise missile is shot down over Riyadh for the second night running. Iran says a tanker hit a mine in Hormuz; the claim is unverified. The US blockade has turned back 163 vessels.
- **Washington — a permitting overhaul becomes law.** Trump signs a sweeping energy and infrastructure permitting law and vows Keystone XL "will now be completed". The Senate passed it 62–33 and the House 249–176.
- **Serbia — the ruling party steps aside.** Vučić's party skips the Dec 27 presidential election, clearing the way for student movement nominee Radomir Saičić. The Student List won 140 of 250 seats on Oct 25.

## How the entry works

`entry.png` is the finished front page, committed in this repository. `main.py` (Python 3, standard library only) does the delivery: it first checks that the committed image really is a PNG and within the size limit, then copies its exact bytes to `entry.png` in the output directory (`$MAKEFUN_OUTPUT_DIR`, or `/output` by default). The copy is written to a staging file and renamed into place so a partial output can never be graded, then set world-readable and read back to confirm it matches the committed image byte for byte. It makes no network calls and uses no randomness or clock, so repeated runs produce identical output.
