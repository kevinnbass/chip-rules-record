# Reproduce: Three chip bills, one defense bill

Directions to rebuild this card and check it from this folder alone. Paths are relative to this folder; run every command from it. The commands below were run as written, in this order, in a fresh copy of this folder, with `python3` an environment that already held the pinned library, and with no network: the sources of step 5 were copies saved earlier from the addresses given.

## What you need

- Python 3.14 (the card here was built with Python 3.14.4) and the library pinned in `build/requirements.txt` (pillow==12.3.0).
- These font files, in the folder given to `--fonts` (the Debian and Ubuntu package fonts-inter installs them in `/usr/share/fonts/opentype/inter`); draw.py checks each sha256 and no other font is used:
  - `Inter-Regular.otf` (sha256 `d4f2b9e148059a15f014cb0f0b8fea8cd11bfa447dd483bedf1b0adc0e2ba799`)
  - `Inter-SemiBold.otf` (sha256 `0a4d30778fa2dc239368d90fd854b88b27e7ede737450da72686a90eca66f02c`)
  - `Inter-Bold.otf` (sha256 `9fc6261e817d0b1b2bf1953d8799bb1c837d11aeebbf83ae352e7b4d6de6425d`)
  - `Inter-ExtraBold.otf` (sha256 `db2643a54b9c2492e99cd70f73702906d1677aedde969f63bffd4cbc3789ad6d`)
- For steps 6 and 7 only: `pdftotext` of poppler (the House file's text layer here was made with pdftotext 26.01.0, `pdftotext -layout`, no OCR), and the sources of step 5.

## 1. Install the library

```sh
python3 -m pip install -r build/requirements.txt
```

pip prints what it installs; its lines depend on your environment and are not listed here.

## 2. Check the claims

```sh
python3 -I -B build/check_claims.py
```

Every sentence of `claims.tsv` (the card's statements, the short claim and the long text) rests on cells, facts or strings held here, or holds no number and no quotation; every number and quotation in it is found in them; the sentences of each file of `record/texts/` are its rows, in order, and each file has the sha256 named in `record/texts/texts.tsv`; each statement about a row of the card is the one the cells make. It prints:

```text
claims: PASS (63 claims)
```

## 3. Rebuild the card and compare

```sh
python3 -I -B build/reproduce.py --out rebuilt --fonts /usr/share/fonts/opentype/inter
```

It runs `build/draw.py` into `rebuilt/`, compares `rebuilt/elements.tsv` with `elements.tsv` and `rebuilt/figure.png` with `figure.png` byte for byte (the figure, if not, within the tolerance given in the script), then runs `build/check_card.py` on the rebuilt elements and `build/check_claims.py`. It prints:

```text
draw: 58 elements, figure.png 3000 x 3000
elements.tsv: same bytes
figure.png: same bytes as the held figure
cells: 18 (6 filled, 6 bill numbers, 3 section numbers, 3 quotations); elements: 58; strings: 40
check_card: PASS
claims: PASS (63 claims)
reproduce: PASS
```

## 4. Check the card against its record

```sh
python3 -I -B build/check_card.py
```

Every cell is drawn once, as its own mark, numbers, sections or quotation; the bill numbers, and the quarters of each, are those `record/namings_three_acts.tsv` gives; no quotation in a cell is cut; every string drawn is the one `record/strings.tsv` gives, and every number and quotation in it is in the words it rests on; no string leaves the card or overlaps another; the words the card must not use are absent. It prints:

```text
cells: 18 (6 filled, 6 bill numbers, 3 section numbers, 3 quotations); elements: 58; strings: 40
check_card: PASS
```

## 5. Download the sources

Save each source of `sources.tsv` from its address into a folder `downloads/`, under the name its column `save_as` gives (the column `how_to_get` says how each copy was read):

- `downloads/amodei-essay.html`: https://darioamodei.com/post/we-must-pace-the-frontier-part-2
- `downloads/axios-iti.html`: https://www.axios.com/2026/09/08/anthropic-breaks-tech-group-chips
- `downloads/yahoo-axios-iti.html`: https://finance.yahoo.com/technology/ai/articles/anthropic-breaks-major-tech-group-183505062.html
- `downloads/ld2-anthropic-2026q3.html`: https://lda.gov/filings/public/filing/d0b9f104-2212-4fcc-8304-5c978c366768/print/
- `downloads/ld2-anthropic-2026q2.html`: https://lda.gov/filings/public/filing/812e5787-90df-48ef-a801-500468d63047/print/
- `downloads/ld2-fierce-2026q3.html`: https://lda.gov/filings/public/filing/2cc797fa-e091-4272-96a3-bc0f11dc1c3e/print/
- `downloads/ld2-aquia-2026q3.html`: https://lda.gov/filings/public/filing/7c921e66-2c9a-4838-afc6-82fc4633c673/print/
- `downloads/mb1-namings.tsv`: https://github.com/kevinnbass/congress-nvidia-posts-anthropic-gifts/blob/aa56e60/figures/MB1-chip-export-bills-map/record/namings.tsv
- `downloads/house-ndaa27-20261208.pdf`: https://docs.house.gov/billsthisweek/20261207/NDAA27_HR_xml.pdf
- `downloads/s4456-is.htm`: https://www.govinfo.gov/content/pkg/BILLS-119s4456is/html/BILLS-119s4456is.htm
- `downloads/hr6875-ih.htm`: https://www.govinfo.gov/content/pkg/BILLS-119hr6875ih/html/BILLS-119hr6875ih.htm
- `downloads/hr3447-ih.htm`: https://www.govinfo.gov/content/pkg/BILLS-119hr3447ih/html/BILLS-119hr3447ih.htm
- `downloads/s1705-is.htm`: https://www.govinfo.gov/content/pkg/BILLS-119s1705is/html/BILLS-119s1705is.htm
- `downloads/hr8170-ih.htm`: https://www.govinfo.gov/content/pkg/BILLS-119hr8170ih/html/BILLS-119hr8170ih.htm
- `downloads/s4281-is.htm`: https://www.govinfo.gov/content/pkg/BILLS-119s4281is/html/BILLS-119s4281is.htm
- `downloads/banks-x-20261208.json`: https://x.com/Jim_Banks/status/2130461099447173433
- `downloads/huizenga-x-20261209.json`: https://x.com/RepHuizenga/status/2130771095678792080
- `downloads/baumgartner-x-20261208.json`: https://x.com/RepBaumgartner/status/2130465216060371266
- `downloads/crec-2026-07-13-sa6575.htm`: https://www.govinfo.gov/content/pkg/CREC-2026-07-13/html/CREC-2026-07-13-pt1-PgS3772.htm
- `downloads/hr6875-ans-20260121.pdf`: https://docs.house.gov/meetings/FA/FA00/20260121/118876/BILLS-119-6875-M001199-Amdt-106-U5.pdf

A page fetched later may differ from the copy read here; the next step says so for each file and still looks for the words.

## 6. Find every cell's and fact's words again in the sources

```sh
python3 -I -B build/requote.py --sources downloads
```

Each page is read with its tags removed; the House file through `pdftotext -layout`, folded as `build/fold.py` says (only the numbered lines of the bill). For each cell and fact the words are found at the place recorded; for each absence none of its terms is found in that text and scope, and its control words are; in the House file those control words run across a line break, which shows that words broken across lines are found. The bill numbers of rows R3 and R4 are recounted from the published table of reports. It prints:

```text
record/namings_three_acts.tsv: 43 rows, as in the published table
amodei-essay: sha256 as recorded
axios-iti: sha256 as recorded
banks-x-20261208: sha256 as recorded
baumgartner-x-20261208: sha256 as recorded
crec-2026-07-13-sa6575: sha256 as recorded
house-ndaa27-20261208: sha256 as recorded
hr3447-ih: sha256 as recorded
hr6875-ans-20260121: sha256 as recorded
hr6875-ih: sha256 as recorded
hr8170-ih: sha256 as recorded
huizenga-x-20261209: sha256 as recorded
ld2-anthropic-2026q2: sha256 as recorded
ld2-anthropic-2026q3: sha256 as recorded
ld2-aquia-2026q3: sha256 as recorded
ld2-fierce-2026q3: sha256 as recorded
mb1-namings: sha256 as recorded
s1705-is: sha256 as recorded
s4281-is: sha256 as recorded
s4456-is: sha256 as recorded
yahoo-axios-iti: sha256 as recorded
record/cells.tsv: filled 6, numbers 6, quote 3, section 3 as recorded
record/facts.tsv: absent 16, author 3, count 3, found 49, names 9, pages 1, post 2, post_absent 3 as recorded
requote: PASS
```

## 7. Plant faults and check that they are caught

```sh
python3 -I -B build/selftest.py --out selftest --sources downloads
```

It copies this folder once for each planted fault of its own list, writes the fault into the copy and runs the check named; a fault counts as caught only when a PROBLEM line names what was planted. Then an unchanged copy must come through every check. Without `--sources` the three faults that need the sources are left out. It prints:

```text
plant 1 caught: a wrong mark in the record: R2-C filled -> hollow (R2-C: mark hollow)
plant 2 caught: a wrong mark on the card: the element of R1-B filled -> hollow (R1-B: drawn as hollow, record says filled)
plant 3 caught: a quotation with one word changed (urge -> order) in the sub-line (subline: drawn "Dario Amodei, November 2026: "I urge Congress to pass the bipartisan MATCH, AI OVERWATCH, and Chip Security acts as part of the National Defense Authorization Act, which would strengthen chip and semiconductor equipment controls."", strings.tsv has "Dario Amodei, November 2026: "I order Congress to pass the bipartisan MATCH, AI OVERWATCH, and Chip Security acts as part of the National Defense Authorization Act, which would strengthen chip and semiconductor equipment controls."" (subline))
plant 4 caught: a section number changed: R5-A 10321 -> 10322 (R5-A: number 10322 is in none of its words)
plant 5 caught: a quotation with one word changed (package -> parcel) in cell R6-B (R6-B: quotation not found in its words: "included in the export control parcel in the NDAA")
plant 6 caught: a bill number changed: R3-B S. 1705 -> S. 1706 (R3-B: says S. 1706 (2026, Q2 and Q3), the table of namings gives {'S. 1705': 'Q2 and Q3'})
plant 7 caught: two numbers under one run of quarters: R4-A without its quarters by number (R4-A: says H.R. 6875, S. 4456 (2026), the table of namings gives {'H.R. 6875': 'Q1 to Q3', 'S. 4456': 'Q2 and Q3'})
plant 8 caught: a quarter too many: R3-C S. 4281 Q3 -> Q2 and Q3 (R3-C: says H.R. 8170: Q2 and Q3; S. 4281: Q2 and Q3 (2026), the table of namings gives {'H.R. 8170': 'Q2 and Q3', 'S. 4281': 'Q3'})
plant 9 caught: dots put inside the quotation of cell R6-C (R6-C: dots inside the quotation "is in ... National Defense Authorization Act bill")
plant 10 caught: a quotation with one word changed in the long post (bipartisan -> partisan) (L09: quotation not found in its rows: "I urge Congress to pass the partisan MATCH, AI OVERWATCH, an")
plant 11 caught: a count changed: J-6875 5 -> 6 (record/facts.tsv J-6875: the words stand 5 times, not 6)
plant 12 caught: a quotation altered in a cell: R1-B "urge" -> "beg" (record/cells.tsv R1-B: words not found in scope)
plant 13 caught: a name said absent that the text holds: H-noname-A terms -> "Chip Security Act" (record/facts.tsv H-noname-A: term found in scope: Chip Security Act)
clean copy: every check passes
selftest: PASS (13 of 13 planted faults caught)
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
- `build/requote.py`: step: the words found again in the downloaded sources.
- `build/selftest.py`: step: planted faults.
- `claims.tsv`: every statement of the card, the short claim and the long text, each with the rows it rests on.
- `elements.tsv`: every string and mark drawn, with the strings and cells it rests on and its box.
- `figure.png`: the card.
- `record/FIELDS.md`: the columns of every table of record/.
- `record/cells.tsv`: one line per cell of the card: its mark, the words, the source and the place.
- `record/facts.tsv`: the other facts the card and the texts rest on.
- `record/namings_three_acts.tsv`: the lobbying reports that name the six bills: filing id, registrant, quarter and the words as filed.
- `record/strings.tsv`: every string printed on the card, with what it rests on.
- `record/texts/claim.txt`: the short claim, word for word.
- `record/texts/long_post.txt`: the long text, word for word (its first line is left to the writer).
- `record/texts/texts.tsv`: the sha256 of the two texts.
- `sources.tsv`: the sources, each with its public address, the date saved and the sha256 of the copy read.
