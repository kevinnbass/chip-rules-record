# Reproduce: One pledged share, in Anthropic's own filings

Directions to rebuild this card and check it from this folder alone. Paths are relative to this folder; run every command from it. The commands below were run as written, in this order, in a fresh copy of this folder, with `python3` an environment that already held the pinned library, and with no network: the sources of step 5 were copies saved earlier from the addresses given.

## What you need

- Python 3.14 (the card here was built with Python 3.14.4) and the library pinned in `build/requirements.txt` (pillow==12.3.0).
- Rebuilt here to the same bytes (figure.png and elements.tsv) with each of: Python 3.14.4 with pillow 12.3.0; Python 3.14.4 with pillow 12.1.1.
- These font files, in the folder given to `--fonts` (the Debian and Ubuntu package fonts-inter installs them in `/usr/share/fonts/opentype/inter`); draw.py checks each sha256 and no other font is used:
  - `Inter-Regular.otf` (sha256 `d4f2b9e148059a15f014cb0f0b8fea8cd11bfa447dd483bedf1b0adc0e2ba799`)
  - `Inter-SemiBold.otf` (sha256 `0a4d30778fa2dc239368d90fd854b88b27e7ede737450da72686a90eca66f02c`)
  - `Inter-Bold.otf` (sha256 `9fc6261e817d0b1b2bf1953d8799bb1c837d11aeebbf83ae352e7b4d6de6425d`)
  - `Inter-ExtraBold.otf` (sha256 `db2643a54b9c2492e99cd70f73702906d1677aedde969f63bffd4cbc3789ad6d`)
- For steps 6 and 7 only: the sources of step 5.

## 1. Install the library

```sh
python3 -m pip install -r build/requirements.txt
```

pip prints what it installs; its lines depend on your environment and are not listed here.

## 2. Check the claims

```sh
python3 -I -B build/check_claims.py
```

Every row of `claims.tsv` (each string of the card, each sentence of the short claim and of the long text) rests on cells, facts or strings held here, or holds no number and no quotation; every number and quotation in it is found in the words of those rows; each card row is word for word its string of `record/strings.tsv`; the sentences of each file of `record/texts/` are its rows, in order, and each file has the sha256 named in `record/texts/texts.tsv`; no row uses a word of the list REFUSED in `build/check_card.py`. It prints:

```text
claims: PASS (88 claims)
```

## 3. Rebuild the card and compare

```sh
python3 -I -B build/reproduce.py --out rebuilt --fonts /usr/share/fonts/opentype/inter
```

It runs `build/draw.py` into `rebuilt/`, compares `rebuilt/elements.tsv` with `elements.tsv` and `rebuilt/figure.png` with `figure.png` byte for byte (the figure, if not, within the tolerance given in the script), then runs `build/check_card.py` on the rebuilt card and `build/check_claims.py`. It prints:

```text
draw: 67 elements, figure.png 3000 x 3000; stations and numbers 76% of the height; foot ends at 2948
elements.tsv: same bytes
figure.png: same bytes as the held figure
cells: 11 (7 filled, 1 hollow, 3 numbers); elements: 67; strings: 32; stacked pairs with a clear row: 46
check_card: PASS
claims: PASS (88 claims)
reproduce: PASS
```

## 4. Check the card against its record

```sh
python3 -I -B build/check_card.py
```

Every string of `record/strings.tsv` is drawn once, word for word, and nothing else is drawn as a string; every cell is drawn with its own mark (filled or hollow), its quotation word for word, its section and its number; no quotation runs over 25 words; every number and quotation in a string stands in the words of the rows it rests on; the stations stand in order, 1 to 6, top to bottom, and each cell's strings lie inside its station; no date, dollar amount, section or share class is broken across lines; the words of the list REFUSED are absent; the page is 3000 by 3000 pixels; the headline and the subline take at most three lines each and the foot at most four; the stations and the numbers take at least 60% of the height; between two strings set one above the other there is a clear row of pixels. It prints:

```text
cells: 11 (7 filled, 1 hollow, 3 numbers); elements: 67; strings: 32; stacked pairs with a clear row: 46
check_card: PASS
```

## 5. Download the sources

Save each source of `sources.tsv` from its address into a folder `downloads/`, under the name its column `save_as` gives:

- `downloads/plan-ex107.html`: https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/exhibit107-sx1.htm
- `downloads/proxy-daffy-ex1012.html`: https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/exhibit1012-sx1.htm
- `downloads/proxy-dechomai-ex1013.html`: https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/exhibit1013-sx1.htm
- `downloads/s1-index.html`: https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/0001628280-26-067168-index.htm
- `downloads/prospectus-424b4.html`: https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm
- `downloads/drs_20260601.html`: https://www.sec.gov/Archives/edgar/data/2130357/000213035726000005/filename1.htm
- `downloads/drsa_20260713.html`: https://www.sec.gov/Archives/edgar/data/2130357/000162827926000861/filename1.htm
- `downloads/drsa_20260810.html`: https://www.sec.gov/Archives/edgar/data/2130357/000162827926000993/filename1.htm
- `downloads/drsa_20260904.html`: https://www.sec.gov/Archives/edgar/data/2130357/000162827926001111/filename1.htm

A page fetched later may differ from the copy read here; the next step says so for each file and still looks for the words.

## 6. Find every cell's and fact's words again in the sources

```sh
python3 -I -B build/requote.py --sources downloads
```

Each page is read with its tags removed and folded as `build/fold.py` says. For each cell, its words are found in its scope at the place recorded, and its number stands in them. For each fact of kind `found`, the words are found at the place recorded; for the absence, none of its terms is on the page and its control words are, at the place recorded; for each set of names, the names the page prints that end in Fund, Foundation, Trust, Charitable, Charity, Institute, Center, Centre, Philanthropy, Giving, Society or Initiative are exactly those recorded, and the control name is among them. It prints:

```text
drs-20260601: sha256 as recorded
drsa-20260710: sha256 as recorded
drsa-20260810: sha256 as recorded
drsa-20260903: sha256 as recorded
plan-ex107: sha256 as recorded
prospectus: sha256 as recorded
proxy-daffy: sha256 as recorded
proxy-dechomai: sha256 as recorded
s1-index: sha256 as recorded
record/cells.tsv: filled 7, hollow 1, number 3 as recorded
record/facts.tsv: absent 6, found 98, nameset 4 as recorded
requote: PASS
```

## 7. Plant faults and check that they are caught

```sh
python3 -I -B build/selftest.py --out selftest --sources downloads
```

It copies this folder once for each planted fault of its own list, writes the fault into the copy and runs the check named; a fault counts as caught only when the check fails and a PROBLEM line names the row planted in. Then an unchanged copy must come through every check. Without `--sources` the faults that need the sources are left out. It prints:

```text
plant 1 caught: a mark changed in the record: S3A filled -> hollow (S3A: drawn as filled, record says hollow)
plant 2 caught: a wrong word drawn on the card: S2-what "may receive" -> "must receive" (S2-what: drawn "which funds and nonprofits must receive a donated share", strings.tsv has "which funds and nonprofits may receive a donated share")
plant 3 caught: a quotation altered in the record: S4 "sole right" -> "full right" (S4: quotation drawn "the Proxyholder shall have the sole right to vote the Shares", cells.tsv has "the Proxyholder shall have the full right to vote the Shares")
plant 4 caught: a station out of order: station 2 drawn below station 4 (stations out of order top to bottom: 1 3 4 5 6 2)
plant 5 caught: a number the card prints changed: N2 553,441,297 -> 553,441,298 (N2: number drawn 553,441,297, cells.tsv has 553,441,298)
plant 6 caught: a refused word in a string: S4-who "THE CEO holds the vote" -> "THE CEO controls the vote" (S4-who: drawn "THE CEO holds the vote", strings.tsv has "THE CEO controls the vote")
plant 7 caught: a section changed: S5 sec. 2(gg) -> sec. 2(ff) (S5: section drawn Donation Matching Plan, sec. 2(gg), cells.tsv has Donation Matching Plan, sec. 2(ff))
plant 8 caught: a quotation altered in the long text: L24 "sole right" -> "full right" (L24: quotation not found in its rows: "the Proxyholder shall have the full right to vote the Shares")
plant 9 caught: a number changed in the long text: L47 553,441,297 -> 553,441,298 (L47: number 553441298 is in none of its rows)
plant 10 caught: a quotation set too small to read: S3A-quote 39 px -> 34 px (S3A-quote: a line of 40.8 px, under 46 px)
plant 11 caught: a claim resting on a row that does not exist: C02 S4 -> S9 (C02: rests on S9, which is in no table)
plant 12 caught: a quotation altered against its source: S2 "approved by the Administrator" -> "approved by the Company" (record/cells.tsv S2: words not found in scope)
plant 13 caught: an absence that the source contradicts: L-noproxy term "irrevocable" -> "Matching Donation" (record/facts.tsv L-noproxy: term found: Matching Donation)
plant 14 caught: a name added to a set of names: Z-daffy + "Example Foundation" (record/facts.tsv Z-daffy: names found differ from those recorded)
plant 15 caught: a number changed against its source: N1 $2.1 billion -> $2.2 billion (record/cells.tsv N1: number $2.2 billion not in its words)
clean copy: every check passes
selftest: PASS (15 of 15 planted faults caught)
```

## 8. Check every file against the manifest

```sh
awk '{print $1 "  " $3}' MANIFEST.sha256 | sha256sum --check --quiet && echo "manifest: every file listed matches"
```

`MANIFEST.sha256` lists every file of this folder as `<sha256>  <bytes>  <path>`. It prints:

```text
manifest: every file listed matches
```

## How far a rebuilt card may differ

The tables and `elements.tsv` must match byte for byte on any machine. The card here was rebuilt identical to the byte with the fonts and library named above. With another font rasteriser it may differ in pixels: `build/reproduce.py` then accepts it only within its tolerance and says so instead of calling it identical. That tolerance was not tried on another machine.

## The tables

Every `.tsv` file of this folder is plain tab-separated text in UTF-8, with the column names on its line 1: no cell is quoted, a quotation mark is an ordinary character, and no cell holds a tab or a line break. The scripts read them that way (`csv` with `quoting=csv.QUOTE_NONE`).

## The files

- `AUDIT.md`: what was checked, and how to repeat it.
- `LIMITS.md`: what the card does not show, and what the tables show.
- `MANIFEST.sha256`: sha256 and bytes of every file of this folder.
- `REPRODUCE.md`: these directions.
- `build/check_card.py`: step: the card against its record.
- `build/check_claims.py`: step: the claims.
- `build/common.py`: readers shared by the checks.
- `build/draw.py`: draws the card.
- `build/fold.py`: folds a page for matching, and names places in it.
- `build/reproduce.py`: step: rebuild and compare.
- `build/requirements.txt`: the library and its version.
- `build/requote.py`: step: the words found again in the downloaded sources.
- `build/selftest.py`: step: planted faults.
- `claims.tsv`: every string of the card and every sentence of the short claim and the long text, each with the rows it rests on.
- `elements.tsv`: every string and mark drawn, with the strings, cells and facts it rests on, its box, its lines and its type size in pixels (a line is the size times 1.2).
- `figure.png`: the card.
- `passages/`: 108 files, one per cell and per fact found: the line of the saved page that holds its words, with the line before and the line after: each quotation can be read there in its section without the source.
- `record/FIELDS.md`: the columns of every table of record/.
- `record/cells.tsv`: one line per station cell and per number of the card: its mark, the words, the source and the place.
- `record/facts.tsv`: the other facts the card and the texts rest on.
- `record/strings.tsv`: every string printed on the card, with what it rests on.
- `record/texts/claim.txt`: the short claim, word for word.
- `record/texts/long_post.txt`: the long text, word for word (its first line is left to the writer).
- `record/texts/texts.tsv`: the sha256 of the two texts.
- `sources.tsv`: the sources, each with its public address, the date saved and the sha256 of the copy read.
