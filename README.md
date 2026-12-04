[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/mokoooo/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/mokoooo/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# The World in One Day — news-image-20261204

One image summing up the world news of **Friday 4 December 2026**,
drawn as a one-page newspaper front page.

## What is in the image

- **Lead (Venezuela):** opposition leader Edmundo González returns
  after two years in Spanish exile; crowds chant "elections now" as
  María Corina Machado greets him at Caracas airport.
- **Middle East:** a Houthi cruise missile is shot down over Riyadh
  for the second night running. Iran says a tanker hit a mine in the
  Strait of Hormuz; the claim is unverified. The US blockade has
  turned back 163 vessels.
- **United States:** President Trump signs a sweeping energy and
  infrastructure permitting overhaul and vows Keystone XL "will now
  be completed". The bill passed the Senate 62–33 and the House
  249–176.
- **Serbia:** the former ruling party (SNS) skips the 27 December
  presidential election, clearing the way for student movement
  nominee Radomir Saičić. The Student List won 140 of 250
  parliamentary seats on 25 October.

Every story was reported on 4 December 2026 and was cross-checked
against at least two independent wire reports before it was drawn;
the tanker-mine claim is printed only as "Iran says" and marked
unverified, because it could not be independently verified.

## How it runs

`main.py` (Python 3, standard library only, no network) copies the
committed `entry.png` asset to the output directory —
`$MAKEFUN_OUTPUT_DIR` if set, otherwise `/output`. Copying is
byte-exact, so two runs produce identical files.

    MAKEFUN_OUTPUT_DIR=out python3 main.py

The image itself (1024×1024 PNG, ~98 KB) was rendered by a scripted
PIL build (`build_entry.py`, kept with the job notes outside this repo)
using flat-shape pictograms and real fonts, then palette-quantised to
stay far below the 1 MiB cap.

## License

MIT — see `LICENSE`.
