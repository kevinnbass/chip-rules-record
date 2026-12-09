# Reproduce: The Chip Security Act, text by text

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

Every sentence of `claims.tsv` (the card's statements and the post texts of `record/texts/`) rests on cells, facts or rows held here; every number and quotation in it is found in them; the sentences of each text are its rows, in order, and each file has the sha256 named in `record/texts/texts.tsv`; each statement about a row of the card is the one the cells make. It prints:

```text
claims: PASS (134 claims)
```

## 3. Rebuild the card and compare

```sh
python3 -I -B build/reproduce.py --out rebuilt --fonts /usr/share/fonts/opentype/inter
```

It runs `build/draw.py` into `rebuilt/`, compares `rebuilt/elements.tsv` with `elements.tsv` and `rebuilt/figure.png` with `figure.png` byte for byte (the figure, if not, within the tolerance given in the script), then runs `build/check_card.py` on the rebuilt elements and `build/check_claims.py`. It prints:

```text
draw: 70 elements, figure.png 3000 x 3000
elements.tsv: same bytes
figure.png: same bytes as the held figure
cells: 28 (12 filled, 8 hollow, 8 numbers); elements: 70; strings: 40
check_card: PASS
claims: PASS (134 claims)
reproduce: PASS
```

## 4. Check the card against its record

```sh
python3 -I -B build/check_card.py
```

Every cell is drawn once, as its own mark or value; every string drawn is the one `record/strings.tsv` gives, and every number and quotation in it is in the words it rests on; each cell agrees with the comparison row it names; no string leaves the card or overlaps another; the words the card must not use are absent. It prints:

```text
cells: 28 (12 filled, 8 hollow, 8 numbers); elements: 70; strings: 40
check_card: PASS
```

## 5. Download the texts

Save each text of `sources.tsv` from its address into a folder `downloads/`, under the name its column `save_as` gives:

- `downloads/s1705-is.htm`: https://www.govinfo.gov/content/pkg/BILLS-119s1705is/html/BILLS-119s1705is.htm
- `downloads/hr3447-ih.htm`: https://www.govinfo.gov/content/pkg/BILLS-119hr3447ih/html/BILLS-119hr3447ih.htm
- `downloads/hr3447-ans-20260326.pdf`: https://docs.house.gov/meetings/FA/FA00/20260326/118999/BILLS-1193447ANSih-U2.pdf
- `downloads/hr3447-billstatus.xml`: https://www.govinfo.gov/bulkdata/BILLSTATUS/119/hr/BILLSTATUS-119hr3447.xml
- `downloads/house-ndaa27-20261208.pdf`: https://docs.house.gov/billsthisweek/20261207/NDAA27_HR_xml.pdf
- `downloads/huizenga-x-20261209.json`: https://x.com/RepHuizenga/status/2130771095678792080 (see `how_to_get` in sources.tsv: the copy read came through the FxTwitter API)
- `downloads/foster-x-20261208.json`: https://x.com/RepBillFoster/status/2130478842783350962 (see `how_to_get` in sources.tsv: the copy read came through the FxTwitter API)

A page fetched later may differ from the copy read here; the next step says so for each file and still looks for the words.

## 6. Find every cell's and fact's words again in the texts

```sh
python3 -I -B build/requote.py --sources downloads
```

Each HTML page is read with its tags removed; each PDF through `pdftotext -layout`; the House file is folded as `build/fold.py` says (only the numbered lines of the bill; Subtitle A from the heading of section 10301 to the heading of section 10311). For each filled or number cell the words are found at the place recorded; for each hollow cell none of its terms is found in that text and scope, and its control words are. It prints:

```text
foster-x-20261208: sha256 as recorded
house-ndaa27-20261208: sha256 as recorded
hr3447-ans-20260326: sha256 as recorded
hr3447-billstatus: sha256 as recorded
hr3447-ih: sha256 as recorded
huizenga-x-20261209: sha256 as recorded
s1705-is: sha256 as recorded
record/cells.tsv: filled 12, hollow 8, number 8 as recorded
record/facts.tsv: absent 17, found 63, post 3 as recorded
requote: PASS
```

## 7. Plant faults and check that they are caught

```sh
python3 -I -B build/selftest.py --out selftest --sources downloads
```

It copies this folder once for each planted fault of its own list, writes the fault into the copy and runs the check named; a fault counts as caught only when a PROBLEM line names what was planted. Then an unchanged copy must pass every check. Without `--sources` the two faults that need the texts are left out. It prints:

```text
plant 1 caught: a wrong mark in the record: R1-D hollow -> filled (R1-D: no place)
plant 2 caught: a wrong mark on the card: the element of R2-C filled -> hollow (R2-C: drawn as hollow, record says filled)
plant 3 caught: his quotation with one word changed (require -> allow) in string T03 (T03: quotation not found in its rows: "I am proud to see the Chip Security Act, my legislation to a")
plant 4 caught: a number changed in a claim (180 -> 190 days) (A02: number 190 is in none of its rows)
plant 5 caught: a value changed: R4-D 1 year -> 180 days (R4-D: value 180 days is not what its words give)
plant 6 caught: a value changed: R5-D may -> shall (R5-D: value shall is not what its words give)
plant 7 caught: a quotation altered in a cell: R6-D "any requirements" -> "all requirements" (record/cells.tsv R6-D: words not found in scope)
plant 8 caught: a hollow mark over words the text holds: R1-D terms "implement location verification" -> "reliable verification" (record/cells.tsv R1-D: term found in scope: reliable verification)
clean copy: every check passes
selftest: PASS (8 of 8 planted faults caught)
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
- `claims.tsv`: every statement of the card and of the post texts, each with the rows it rests on.
- `elements.tsv`: every string and mark drawn, with the strings and cells it rests on and its box.
- `figure.png`: the card.
- `record/FIELDS.md`: the columns of every table of record/.
- `record/cells.tsv`: one line per cell of the card: its mark, the words, the text and the place.
- `record/comparison_rows.tsv`: rows C01 to C12 and L1 of a comparison of Subtitle A with the earlier texts.
- `record/facts.tsv`: the other facts the card and the claims rest on.
- `record/section_rows.tsv`: rows S01 to S18: Subtitle A provision by provision.
- `record/strings.tsv`: every string printed on the card, with what it rests on.
- `record/texts/foster_claim.txt`: a short claim, to post as a quote of Rep. Foster's post of December 8, 2026.
- `record/texts/foster_medium.txt`: a medium text, to post as a quote of the same post; its first line is left to the writer.
- `record/texts/foster_medium__closing_question_to_readers.txt`: the same, with the closing question put to readers.
- `record/texts/huizenga_claim.txt`: a short claim, to post as a quote of Rep. Huizenga's post of December 9, 2026.
- `record/texts/huizenga_medium.txt`: a medium text, to post as a quote of the same post; its first line is left to the writer.
- `record/texts/huizenga_medium__closing_question_to_readers.txt`: the same, with the closing question put to readers.
- `record/texts/texts.tsv`: the sha256 of the post texts.
- `sources.tsv`: the texts, each with its public address, the date saved and the sha256 of the copy read.
