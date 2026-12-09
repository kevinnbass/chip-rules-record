# Reproduce: Jim Banks's AI Overwatch Act, text by text

Directions to rebuild this card and check it from this folder alone. Paths are relative to this folder; run every command from it. The commands below were run as written, in this order, in a fresh copy of this folder, with `python3` an environment that already held the pinned library, and with no network: the texts of step 5 were copies saved earlier from the addresses given.

## What you need

- Python 3.14 (the card here was built with Python 3.14.4) and the library pinned in `build/requirements.txt` (pillow==12.3.0).
- These font files, in the folder given to `--fonts` (the Debian and Ubuntu package fonts-inter installs them in `/usr/share/fonts/opentype/inter`); draw.py checks each sha256 and no other font is used:
  - `Inter-Regular.otf` (sha256 `d4f2b9e148059a15f014cb0f0b8fea8cd11bfa447dd483bedf1b0adc0e2ba799`)
  - `Inter-SemiBold.otf` (sha256 `0a4d30778fa2dc239368d90fd854b88b27e7ede737450da72686a90eca66f02c`)
  - `Inter-Bold.otf` (sha256 `9fc6261e817d0b1b2bf1953d8799bb1c837d11aeebbf83ae352e7b4d6de6425d`)
  - `Inter-ExtraBold.otf` (sha256 `db2643a54b9c2492e99cd70f73702906d1677aedde969f63bffd4cbc3789ad6d`)
- For steps 6 and 7 only: `pdftotext` of poppler (the House file's text layer here was made with pdftotext 26.01.0, `pdftotext -layout`, no OCR), and the texts of step 5.

## 1. Install the library

```sh
python3 -m pip install -r build/requirements.txt
```

pip prints what it installs; its lines depend on your environment and are not listed here.

## 2. Check the claims

```sh
python3 -I -B build/check_claims.py
```

Every sentence of `claims.tsv` (the card's statements, the short claim and the medium text) rests on cells, facts or rows held here; every number and quotation in it is found in them; the sentences of `record/texts/claim.txt` and `record/texts/medium.txt` are its rows, in order, and the two files have the sha256 named in `record/texts/texts.tsv`; each statement about a row of the card is the one the cells make. It prints:

```text
claims: PASS (49 claims)
```

## 3. Rebuild the card and compare

```sh
python3 -I -B build/reproduce.py --out rebuilt --fonts /usr/share/fonts/opentype/inter
```

It runs `build/draw.py` into `rebuilt/`, compares `rebuilt/elements.tsv` with `elements.tsv` and `rebuilt/figure.png` with `figure.png` byte for byte (the figure, if not, within the tolerance given in the script), then runs `build/check_card.py` on the rebuilt elements and `build/check_claims.py`. It prints:

```text
draw: 73 elements, figure.png 3000 x 3000
elements.tsv: same bytes
figure.png: same bytes as the held figure
cells: 32 (14 filled, 14 hollow, 4 numbers); elements: 73; strings: 39
check_card: PASS
claims: PASS (49 claims)
reproduce: PASS
```

## 4. Check the card against its record

```sh
python3 -I -B build/check_card.py
```

Every cell is drawn once, as its own mark or number; every string drawn is the one `record/strings.tsv` gives, and every number and quotation in it is in the words it rests on; each cell agrees with the comparison row it names; no string leaves the card or overlaps another; the words the card must not use are absent. It prints:

```text
cells: 32 (14 filled, 14 hollow, 4 numbers); elements: 73; strings: 39
check_card: PASS
```

## 5. Download the texts

Save each text of `sources.tsv` from its address into a folder `downloads/`, under the name its column `save_as` gives:

- `downloads/s4456-is.htm`: https://www.govinfo.gov/content/pkg/BILLS-119s4456is/html/BILLS-119s4456is.htm
- `downloads/crec-2026-06-24-sa6451.htm`: https://www.govinfo.gov/content/pkg/CREC-2026-06-24/html/CREC-2026-06-24-pt1-PgS3576-3.htm
- `downloads/crec-2026-07-13-sa6575.htm`: https://www.govinfo.gov/content/pkg/CREC-2026-07-13/html/CREC-2026-07-13-pt1-PgS3772.htm
- `downloads/house-ndaa27-20261208.pdf`: https://docs.house.gov/billsthisweek/20261207/NDAA27_HR_xml.pdf
- `downloads/hr6875-ans-20260121.pdf`: https://docs.house.gov/meetings/FA/FA00/20260121/118876/BILLS-119-6875-M001199-Amdt-106-U5.pdf
- `downloads/banks-x-20261208.json`: https://x.com/Jim_Banks/status/2130461099447173433 (see `how_to_get` in sources.tsv: the copy read came through the FxTwitter API)

A page fetched later may differ from the copy read here; the next step says so for each file and still looks for the words.

## 6. Find every cell's and fact's words again in the texts

```sh
python3 -I -B build/requote.py --sources downloads
```

Each HTML page is read with its tags removed; each PDF through `pdftotext -layout`; the House file is folded as `build/fold.py` says (only the numbered lines of the bill; section 10321 from its heading to the heading of section 10322). For each filled or number cell the words are found at the place recorded; for each hollow cell none of its terms is found in that text and scope, and its control words are. It prints:

```text
banks-x-20261208: sha256 as recorded
crec-2026-06-24-sa6451: sha256 as recorded
crec-2026-07-13-sa6575: sha256 as recorded
house-ndaa27-20261208: sha256 as recorded
hr6875-ans-20260121: sha256 as recorded
s4456-is: sha256 as recorded
record/cells.tsv: filled 14, hollow 14, number 4 as recorded
record/facts.tsv: absent 24, found 44, post 2 as recorded
requote: PASS
```

## 7. Plant faults and check that they are caught

```sh
python3 -I -B build/selftest.py --out selftest --sources downloads
```

It copies this folder once for each planted fault of its own list, writes the fault into the copy and runs the check named; a fault counts as caught only when a PROBLEM line names what was planted. Then an unchanged copy must pass every check. Without `--sources` the two faults that need the texts are left out. It prints:

```text
plant 1 caught: a wrong mark in the record: R1-D hollow -> filled (R1-D: no place)
plant 2 caught: a wrong mark on the card: the element of R6-C filled -> hollow (R6-C: drawn as hollow, record says filled)
plant 3 caught: his quotation with one word changed (best -> top) in string T03 (T03: quotation not found in its rows: "Includes my Overwatch bill and other export control legislat")
plant 4 caught: a number changed in claim M19 (15 -> 16 days) (M19: number 16 is in none of its rows)
plant 5 caught: a number cell changed: R5-D 15 -> 30 (R5-D: value 30 is not the days its words give)
plant 6 caught: a class string loses the fact of one text: T35 without F-class-R3-B (T35: names a parent, but rests on no fact of R3-B (crec-2026-06-24-sa6451) holding the parent words)
plant 7 caught: a quotation altered in a cell: R7-D "50 percent" -> "60 percent" (record/cells.tsv R7-D: words not found in scope)
plant 8 caught: a hollow mark over words the text holds: R6-D terms "testing lab" -> "general license" (record/cells.tsv R6-D: term found in scope: general license)
plant 9 caught: the parent words cut from the class of row 3 in section 10321 (fact F-class-R3-D) (record/facts.tsv F-class-R3-D: words not found in scope)
clean copy: every check passes
selftest: PASS (9 of 9 planted faults caught)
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
- `LIMITS.md`: what the card shows and what it does not show.
- `MANIFEST.sha256`: sha256 and bytes of every file of this folder.
- `REPRODUCE.md`: these directions.
- `build/check_card.py`: step: the card against its record.
- `build/check_claims.py`: step: the claims.
- `build/common.py`: readers shared by the checks.
- `build/draw.py`: draws the card.
- `build/fold.py`: folds a text for matching, and names places in it.
- `build/reproduce.py`: step: rebuild and compare.
- `build/requirements.txt`: the library and its version.
- `build/requote.py`: step: the words found again in the downloaded texts.
- `build/selftest.py`: step: planted faults.
- `claims.tsv`: every statement of the card, the short claim and the medium text, each with the rows it rests on.
- `elements.tsv`: every string and mark drawn, with the strings and cells it rests on and its box.
- `figure.png`: the card.
- `record/FIELDS.md`: the columns of every table of record/.
- `record/cells.tsv`: one line per cell of the card: its mark, the words, the text and the place.
- `record/comparison_rows.tsv`: rows C13 to C35 and L2 of the comparison of section 10321 with the earlier texts.
- `record/facts.tsv`: the other facts the card and the claims rest on.
- `record/section_rows.tsv`: rows S23 to S40: section 10321 provision by provision.
- `record/strings.tsv`: every string printed on the card, with what it rests on.
- `record/texts/claim.txt`: the short claim, word for word.
- `record/texts/medium.txt`: the medium text, word for word.
- `record/texts/texts.tsv`: the sha256 of the two texts.
- `sources.tsv`: the texts, each with its public address, the date saved and the sha256 of the copy read.
