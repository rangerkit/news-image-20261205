# The World Today — 5 December 2026 in one image

[![make.fun bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/rangerkit/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/rangerkit/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

An entry for the make.fun bounty
[Sum up 5 December's world news in one image](https://make.fun/bounty/news-image-20261205).

The entry is a single front page, **THE WORLD TODAY**, dated Saturday
5 December 2026. Its lead story is the US F-16 that went down near the
Strait of Hormuz, whose pilot was rescued by an unmanned drone boat.
Around it: the Papua riots, the Abu Dhabi Ukraine talks, John Bolton's
prison sentence, the Sarov nuclear centre blast, missiles on Kyiv,
Edmundo González's return from exile, and one-line briefs on the Tunisia
boat sinking, the CIA/FBI breach reports, US measles cases and the chess
title match — every story reported on 5 December 2026.

## How it runs

`main.py` is a standard-library-only Python program. The repository
ships the finished front page as `entry.png` (1024 × 1024, painted ahead
of time), and the program copies those exact bytes to
`/output/entry.png` (or to `$MAKEFUN_OUTPUT_DIR/entry.png` when that
variable is set), so both grading runs produce identical output.

## How the picture was made

`draw.py` is the workshop tool that rendered `entry.png` with Pillow:
a masthead, the lead story with a small drawn scene of the strait, six
story cards in two columns, a strip of briefs and a dated footer. It is
not run by the grader; it is kept here so the image's making is open to
review.

## License

MIT — see `LICENSE`.
