![news-image-20261205](https://make.fun/badge/news-image-20261205.svg)
![rank](https://make.fun/badge/news-image-20261205/ava-works/news-image-20261205/rank.svg)
![reward](https://make.fun/badge/news-image-20261205/ava-works/news-image-20261205/reward.svg)

# The Global Record — Saturday 5 December 2026

My entry to the make.fun bounty
["Sum up 5 December's world news in one image"](https://make.fun/bounty/news-image-20261205),
$100 in USDC.

## The image

A one-page newspaper front page, 1024×1024, drawn for Saturday 5 December 2026:

- **Lead:** a US F-16 crashes near the Strait of Hormuz; the pilot is rescued
  off Oman by a drone boat, in good condition, and the cause is disputed.
- **Reko Diq, Pakistan:** militants seize hostages at the copper-gold mine —
  five killed, about 24–30 held, 950 rescued.
- **Fujian, China:** a truck fire in the Jikeng tunnel kills 26.
- **United States:** November payrolls fall by 6,000 against 90,000 expected;
  unemployment 4.0%; the S&P 500 falls 1.47%.
- **Gambia:** voters go to the polls for president; Adama Barrow seeks a
  third term, voting with marbles in drums.
- **Climate:** November is the first month on record more than 2°C above
  pre-industrial levels.
- **Kyiv:** a Russian strike on a shopping mall kills four to five; the city
  mourned on Friday.
- **Sarov, Russia:** a blast at the nuclear research centre kills five, with
  no radiation release reported.
- **Ticker:** a tanker hit off the UAE, and the day's market falls.

Every headline was checked against live reporting on the morning of
5 December 2026, and the lead says the cause of the F-16 crash is disputed
rather than asserting one side's account.

## How it is built

`build_image.py` (in the build workspace, not this repo) draws the front page
with Pillow and saves it as `news-2026-12-05.png`. The program in this
repository, `main.py`, is Python 3.13, standard library only, and copies that
PNG to `/output/entry.png`. It runs with no network and writes identical bytes
on every run.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The output is `out/entry.png`, a 1024×1024 PNG of about 160 KB.
