# Reproduce: Chipmaking tools: what left America

Directions to rebuild this figure and its tables from this folder alone, and to check them. Paths are relative to this folder; run every command from it. The commands below were run as written, in this order, in a fresh copy of this folder at its place in the repository, with `python3` an environment that already held the pinned libraries, and with no network.

## What you need

- Python 3.14 (the figure here was built with Python 3.14.4) and the libraries pinned in `build/requirements.txt` (playwright==1.62.0, Pillow==12.3.0, numpy==2.5.3). `python3` below is the interpreter of an environment you can install into, for example a virtual environment you have made and activated.
- Playwright's Chromium headless shell, build 1234: the one Playwright 1.62.0 installs when told to install Chromium's headless shell only (see Playwright's own documentation for its install command; it needs the network, and the tests of this folder did not run it). Playwright looks for it in the folder named by the environment variable PLAYWRIGHT_BROWSERS_PATH, by default in a cache folder of your home folder.
- Inter 4.1 as OTF files (the Debian and Ubuntu package fonts-inter 4.1+ds-1), in the folder named by the environment variable INTER_DIR (default `/usr/share/fonts/opentype/inter`); the files are embedded in the page, so no other font is used.

## 1. Install the libraries

```sh
python3 -m pip install -r build/requirements.txt
```

pip prints what it installs; its lines depend on your environment and are not listed here.

## 2. Rebuild the figure and its tables, and compare

```sh
python3 -I -B build/reproduce.py --out rebuilt
```

It runs `build/draw.py` (draws `figure.png` and `figure.html` into `rebuilt/`), `build/elements.py` (reads every drawn string from `figure.html` and joins it to its record rows through `build/element_rows.tsv`) and `build/drawn_numbers.py` (every number drawn, with the row that holds it) and `build/derive.py` (totals and changes of `record/cells.tsv`, into `derived.tsv`), then compares each output with the file held in this folder and with `build/EXPECTED.tsv`. It prints:

```text
elements.tsv: identical to the byte (8b331b676a25da15)
numbers.tsv: identical to the byte (73cca1af9803fea6)
figure.png: identical to the byte (602dbae3f801cf52)
derived.tsv: identical to the byte (c903678a90225b0b)
reproduce: PASS (4 of 4 files identical to the byte)
```

## 3. Check the drawn strings and the claims against the record

```sh
python3 -I -B build/check.py
```

Every row an element or a claim names exists, and every row is named or listed in `build/unused_rows.tsv`; every number, month and quotation drawn is found in the rows its element names; every number, quotation and name of `claims.tsv` is found in the record or the drawn strings. Then it plants faults in copies of the tables (its own list, printed as it runs) and must catch each. It prints:

```text
plant caught: a number changed in an element (C2 element E03 'fell 69% by value.': number 69 not in rows R01)
plant caught: a quotation changed in an element (C2 element E12: quotation 'sales tripled after the rule' not in the words of rows R04)
plant caught: a record value changed (row R01: $734 million -> $741 million) (C2 element E08 '$734M · Was $1.944B in 2025': number 734 not in rows R01)
plant caught: a number the figure prints changed in claim C01 (62 -> 69) (C3 claim C01: number 69.2 not in the record or the elements)
plant caught: a name the figure prints replaced in claim C01 (United -> Reykjavik) (C3 claim C01: name 'Reykjavik' not in the record or the elements)
check: PASS (36 elements, 11 claims, 20 record rows; 0 faults in the tables; 5 of 5 planted faults caught)
```

## 4. Find every quoted word again in its source

First download each address of `sources.tsv` into a folder named `saved` in this folder, as `<source_id>.<extension>`; for a PDF also save its text layer as `<source_id>.txt` (for example with pdftotext), and for a page that is a compressed file save it unpacked as `<source_id>.txt`.

```sh
python3 -I -B build/requote.py --saved saved --plant
```

Each piece of a row's `words` (pieces are separated by ` ¦ `) must be found in the source the row names, and a copy of each piece with one word changed must not be. A page served today may differ from the copy read when the record was made: the script prints each file's sha256 beside the one `sources.tsv` gives. Run against the text of the copies saved when the record was made, it prints:

```text
requote: PASS (26 pieces found, 0 not found; 0 changed copies found (must be 0))
```

## 5. Check every file against the manifest

```sh
awk '{print $1 "  " $3}' MANIFEST.sha256 | sha256sum --check --quiet && echo "manifest: every file listed matches"
```

`MANIFEST.sha256` lists every file of this folder as `<sha256>  <bytes>  <path>`. It prints:

```text
manifest: every file listed matches
```

## How far a rebuilt figure may differ

The tables and `elements.tsv` must match byte for byte on any machine. The figure here was rebuilt identical to the byte with the browser, fonts and libraries named above. With another browser build or font rasteriser the figure may differ in pixels: `build/pixeldiff.py` then accepts it only within its tolerance (the same size, a mean absolute difference per channel of at most 3.0, at most 4% of pixels changed by more than 48 in a channel, and a correlation of at least 0.9995 between the two pictures in grey at 64 x 64), and the rebuild says so instead of calling it identical. That tolerance was not tried on another machine.

## The tables

Every `.tsv` file of this folder is plain tab-separated text in UTF-8, with the column names on its line 1: no cell is quoted, a quotation mark is an ordinary character, and no cell holds a tab or a line break. The scripts read them that way (`csv` with `quoting=csv.QUOTE_NONE`). No table here uses csv quoting.

## The files

- `AUDIT.md`: what was checked, and how to repeat it.
- `LIMITS.md`: what the tables show and what the figure does not show.
- `MANIFEST.sha256`: sha256 and bytes of every file of this folder.
- `REPRODUCE.md`: these directions.
- `build/EXPECTED.tsv`: the sha256 each rebuilt output must have.
- `build/check.py`: step: check against the record.
- `build/derive.py`: computes record/derived.tsv from record/cells.tsv.
- `build/draw.py`: draws the figure.
- `build/drawn_numbers.py`: writes record/numbers.tsv.
- `build/element_rows.tsv`: which record rows each drawn string rests on.
- `build/elements.py`: writes elements.tsv from the drawn page.
- `build/pixeldiff.py`: measures how far a rebuilt figure is from the one held here.
- `build/reproduce.py`: step: rebuild and compare.
- `build/requirements.txt`: the libraries and their versions.
- `build/requote.py`: step: find quoted words in the sources.
- `build/unused_rows.tsv`: record rows that no drawn string and no claim cites, kept in the record, with why.
- `claims.tsv`: factual sentences about the figure's subject, each with its rows or facts.
- `elements.tsv`: strings drawn on the figure, each with the rows or facts it rests on.
- `figure.png`: the figure.
- `record/cells.tsv`: trade cells, each with the line or cell of the source file it was read from.
- `record/derived.tsv`: totals and changes computed from the cells.
- `record/numbers.tsv`: numbers drawn on the figure, each with the row that holds it.
- `record/rows.tsv`: rows, one per fact drawn or claimed, each with its source and the source's own words.
- `sources.tsv`: sources, each with its public address, the date saved and the sha256 of the copy read.
