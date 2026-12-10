# Reproduce: The Federal Reserve's rate rise of December 9, 2026, and the AI buildout

This entry is a posted text with its references; it has nothing to draw. To reproduce it is to find every reference again.

## The command

From this folder, with Python 3 (made with 3.14; no library is needed):

```sh
python3 -I -B build/requote.py
python3 -I -B build/selftest.py
```

The first prints:

```text
POST.txt: 30 sentences, 30 rows in references.tsv
  quotation found in statement-dec.txt: Inflation remains elevated.
  quotation found in minutes-oct-risk.txt: Many participants viewed the AI buildout as a material sourc
  quotation found in bowman-fourth.txt: AI-related price pressures
  quotation found in cook-dissent.txt: The current stance of policy does not appear to be curtailin
passages/: 4 quotations of the post and 60 runs of page words looked for in 34 passages
market: hike ahead of hold at the end of 2026-09-10 and of each of the 89 days after it; not at the end of 2026-09-09
market: the hike at the end of 2026-12-05: 96 bid, 97 asked; the post says near 96
market: the hike at the end of 2026-12-06: 96 bid, 97 asked; the post says near 96
requote: PASS
```

It checks that POST.txt is the text whose sha256 POST.meta.tsv records, that every sentence of it has exactly one row in references.tsv, and that every quotation of the post, every run of page words in references.tsv and every quotation in LIMITS.md stands in `passages/` (or, for the market's prices, in `tables/kalshi_daily.tsv`), and that the post's two sentences on the market agree with that table. Exit code 0: all found. 1: something was not found, or a table is out of step with the post. 2: a wrong command. 3: nothing was not found, but a source file is absent (only with `--sources`).

The second plants faults in a copy held in memory and must catch each one (exit code 0). It prints:

```text
untouched entry: clean
fault 1 caught: one word of one quotation changed in the post and in its row
fault 2 caught: one word of the post changed
fault 3 caught: a sentence added to the post
fault 4 caught: a row taken out of references.tsv
fault 5 caught: one word of a row's page words changed
fault 6 caught: one word of a passage changed
fault 7 caught: a word of a quotation in LIMITS.md changed
fault 8 caught: a fact left without a reference
fault 9 caught: one day's hike price in the market's table set below the hold's
fault 10 caught: the weekend's price in the market's table changed
fault 11 caught: the post's date for the market changed
selftest: PASS
```

## How to check every reference

**By eye.** Open README.md. Each sentence of the post stands there with the address of the page it rests on, the place on the page and the page's own words. Open the address, go to the place, and compare. `passages/` gives the words with those around them.

**By script, against your own copies** (a person or an agent):

1. Make a folder `downloads` here and save each source in it under the name in this table (the table is sources.tsv's columns `save_as`, `what` and `address`).

| Save as | What | Address |
|---|---|---|
| `fomc-statement-20261209.html` | Federal Open Market Committee, statement of December 9, 2026 | https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm |
| `fomc-projections-20261209.html` | Federal Open Market Committee, Summary of Economic Projections, December 9, 2026 | https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm |
| `chair-opening-20261209.pdf` | Federal Reserve, the Chairman's press conference of December 9, 2026: opening statement, preliminary transcript | https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20261209.pdf |
| `fomc-minutes-20261028.html` | Federal Open Market Committee, minutes of the meeting of October 27-28, 2026 (released November 18, 2026) | https://www.federalreserve.gov/monetarypolicy/fomcminutes20261028.htm |
| `fomc-statement-20261028.html` | Federal Open Market Committee, statement of October 28, 2026 | https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm |
| `fomc-minutes-20260916.html` | Federal Open Market Committee, minutes of the meeting of September 15-16, 2026 | https://www.federalreserve.gov/monetarypolicy/fomcminutes20260916.htm |
| `bowman-speech-20261110.html` | Federal Reserve, speech by Vice Chair for Supervision Michelle W. Bowman, November 10, 2026 | https://www.federalreserve.gov/newsevents/speech/bowman20261110a.htm |
| `jefferson-speech-20261119.html` | Federal Reserve, speech by Vice Chair Philip N. Jefferson, November 19, 2026 | https://www.federalreserve.gov/newsevents/speech/jefferson20261119a.htm |
| `cook-speech-20261120.html` | Federal Reserve, speech by Governor Lisa D. Cook, November 20, 2026 | https://www.federalreserve.gov/newsevents/speech/cook20261120a.htm |
| `bea-gdp.html` | Bureau of Economic Analysis, gross domestic product, release of November 25, 2026 | https://www.bea.gov/data/gdp/gross-domestic-product |
| `cnbc-20261208.html` | CNBC, "Trump aide Natalie Harp emailed Fed board members to demand interest rate cuts", December 8, 2026, as updated December 9 | https://www.cnbc.com/2026/12/08/trump-natalie-harp-fed-interest-rates.html |
| `abc-20261209.html` | ABC News, "Trump pressed Federal Reserve to cut interest rates in email to Board of Governors, sources say", December 9, 2026 | https://abcnews.com/Politics/trump-tells-federal-reserve-cut-interest-rates-email/story?id=138783258 |
| `kalshi-hike-daily.json` | Kalshi, the contract "Hike 25bps" of its market on the Fed's December 2026 decision (KXFEDDECISION-26DEC-H25): daily prices | https://api.elections.kalshi.com/trade-api/v2/series/KXFEDDECISION/markets/KXFEDDECISION-26DEC-H25/candlesticks?start_ts=1772323200&end_ts=1796842800&period_interval=1440 |
| `kalshi-hold-daily.json` | Kalshi, the contract "Fed maintains rate" of the same market (KXFEDDECISION-26DEC-H0): daily prices | https://api.elections.kalshi.com/trade-api/v2/series/KXFEDDECISION/markets/KXFEDDECISION-26DEC-H0/candlesticks?start_ts=1772323200&end_ts=1796842800&period_interval=1440 |
| `kalshi-event.json` | Kalshi, the market on the Fed's December 2026 decision (KXFEDDECISION-26DEC): its contracts and their rules | https://api.elections.kalshi.com/trade-api/v2/events/KXFEDDECISION-26DEC?with_nested_markets=true |
| `fomc-statement-20260729.html` | Federal Open Market Committee, statement of July 29, 2026 | https://www.federalreserve.gov/newsevents/pressreleases/monetary20260729a.htm |
| `fomc-statement-20260916.html` | Federal Open Market Committee, statement of September 16, 2026 | https://www.federalreserve.gov/newsevents/pressreleases/monetary20260916a.htm |
| `bea-pce.html` | Bureau of Economic Analysis, personal consumption expenditures price index, release of November 25, 2026 | https://www.bea.gov/data/personal-consumption-expenditures-price-index |
| `bea-pce-core.html` | Bureau of Economic Analysis, the same index without food and energy, release of November 25, 2026 | https://www.bea.gov/data/personal-consumption-expenditures-price-index-excluding-food-and-energy |
| `bls-cpi-october-2026.html` | Bureau of Labor Statistics, Consumer Price Index, October 2026, release of November 10, 2026 | https://www.bls.gov/news.release/cpi.nr0.htm |

   - HTML pages: save the page's source (in a browser, "Save page as, HTML only"). Some of these sites refuse automated fetches.
   - `kalshi-*.json`: open the address and save what it returns, as it is.
   - `bls-cpi-october-2026.html`: the Bureau's address shows its newest month. Save the page from the Internet Archive's address in sources.tsv's note.
   - The Bureau of Economic Analysis's pages show the newest release; after December 23, 2026 the words may be gone from them.
   - PDFs are read through the program `pdftotext` (poppler) if it is installed. If it is not, put its output, `<name>.txt`, beside each `<name>.pdf`.

2. Run:

```sh
python3 -I -B build/requote.py --sources downloads
python3 -I -B build/selftest.py --sources downloads
```

With the copies that were saved, the first prints:

```text
POST.txt: 30 sentences, 30 rows in references.tsv
  quotation found in statement-dec.txt: Inflation remains elevated.
  quotation found in minutes-oct-risk.txt: Many participants viewed the AI buildout as a material sourc
  quotation found in bowman-fourth.txt: AI-related price pressures
  quotation found in cook-dissent.txt: The current stance of policy does not appear to be curtailin
passages/: 4 quotations of the post and 60 runs of page words looked for in 34 passages
market: hike ahead of hold at the end of 2026-09-10 and of each of the 89 days after it; not at the end of 2026-09-09
market: the hike at the end of 2026-12-05: 96 bid, 97 asked; the post says near 96
market: the hike at the end of 2026-12-06: 96 bid, 97 asked; the post says near 96
  fomc-statement-20261209: found (8 of 8); sha256 as recorded
  fomc-projections-20261209: found (7 of 7); sha256 as recorded
  chair-opening-20261209: found (6 of 6); sha256 as recorded
  fomc-minutes-20261028: found (13 of 13); sha256 as recorded
  fomc-statement-20261028: found (6 of 6); sha256 as recorded
  fomc-minutes-20260916: found (3 of 3); sha256 as recorded
  bowman-speech-20261110: found (14 of 14); sha256 as recorded
  jefferson-speech-20261119: found (4 of 4); sha256 as recorded
  cook-speech-20261120: found (15 of 15); sha256 as recorded
  bea-gdp: found (3 of 3); sha256 as recorded
  cnbc-20261208: found (14 of 14); sha256 as recorded
  abc-20261209: found (3 of 3); sha256 as recorded
  kalshi-hike-daily: found (103 of 103); sha256 as recorded
  kalshi-hold-daily: found (103 of 103); sha256 as recorded
  kalshi-event: found (6 of 6); sha256 as recorded
  fomc-statement-20260729: found (3 of 3); sha256 as recorded
  fomc-statement-20260916: found (2 of 2); sha256 as recorded
  bea-pce: found (2 of 2); sha256 as recorded
  bea-pce-core: found (2 of 2); sha256 as recorded
  bls-cpi-october-2026: found (2 of 2); sha256 as recorded
sources: 20 listed, 0 absent
requote: PASS
```

and the second:

```text
untouched entry: clean
fault 1 caught: one word of one quotation changed in the post and in its row
fault 2 caught: one word of the post changed
fault 3 caught: a sentence added to the post
fault 4 caught: a row taken out of references.tsv
fault 5 caught: one word of a row's page words changed
fault 6 caught: one word of a passage changed
fault 7 caught: a word of a quotation in LIMITS.md changed
fault 8 caught: a fact left without a reference
fault 9 caught: one day's hike price in the market's table set below the hold's
fault 10 caught: the weekend's price in the market's table changed
fault 11 caught: the post's date for the market changed
fault 12 caught: one word changed in a downloaded source
selftest: PASS
```

What each line means: `found (n of n)`, all the words that rest on that source are in your copy; `NOT FOUND`, some are not, and a PROBLEM line gives them; `file absent`, you have not saved that source; `sha256 as recorded`, your copy is byte for byte the one that was read; `sha256 differs: the page has changed since it was saved`, it is not, which is usual for a live web page, and the words are looked for all the same.

How texts are compared: curly quotation marks count as straight ones, dashes as hyphens; a hyphen and the space after it are dropped (a PDF's text layer breaks words at line ends); line breaks and runs of spaces count as one space; tags are removed. In the market's files, the prices at each day's end are put in cents and compared with `tables/kalshi_daily.tsv`. Nothing else is loosened. `build/pagetext.py` is the code.

## The files

- `POST.txt`, `POST.meta.tsv`: the text, with its sha256, its count of characters, its address and time, and the post it quotes.
- `README.md`: the references, for reading. `references.tsv`: the same, one row per sentence. Where a sentence rests on more than one page, its cells hold one entry per page, joined by " | "; " ... " joins two runs of words from one passage.
- A sentence ends at a full stop, question mark or exclamation mark, with its closing quotation mark, or with its paragraph (the full stop in "Nov. 20" does not end one); a quotation and the sentence that brings it in are one row.
- `sources.tsv`: each source, its public address, the date saved, the sha256 and size of the copy read.
- `passages/`: the words around each reference. A line that is only a bracket is not the page's: it marks a PDF page or words left out.
- `tables/kalshi_daily.tsv`: the market's prices at the end of each day, from the two files of daily prices (README.md says what each column is).
- `build/requote.py`, `build/selftest.py`, `build/pagetext.py`: the checks.
- `LIMITS.md`: what is not shown. `AUDIT.md`: how each page was read. `MANIFEST.sha256`: sha256 and size of every file here.

The tables are plain tab-separated text; no cell is quoted.
