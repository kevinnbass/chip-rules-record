# Reproduce: DeepSeek on Huawei

Directions to rebuild this figure and its tables from this folder alone, and to check them. Paths are relative to this folder; run every command from it. The commands below were run as written, in this order, in a fresh copy of this folder at its place in the repository, with `python3` an environment that already held the pinned libraries, and with no network.

## What you need

- Python 3.14 (the figure here was built with Python 3.14.4) and the libraries pinned in `build/requirements.txt` (pillow==12.3.0, numpy==2.5.3). `python3` below is the interpreter of an environment you can install into, for example a virtual environment you have made and activated.
- These font files, in the folder given to `--fonts` (the Debian and Ubuntu packages install them in `/usr/share/fonts/truetype/noto`, as in the commands below); draw.py checks each sha256 and no other font is used:
  - `NotoSans-Regular.ttf` (sha256 `89c3c497f618fdaa0b2d1e98fef93582f28c71debd2c4a8cdf41f190ced2909d`)
  - `NotoSans-Bold.ttf` (sha256 `e83493c945848ecd4a9ad0f6d19164541a0d3e23a9c952304a00a46e00272ac5`)

## 1. Install the libraries

```sh
python3 -m pip install -r build/requirements.txt
```

pip prints what it installs; its lines depend on your environment and are not listed here.

## 2. Check that the tables hold together

```sh
python3 -I -B build/check_record.py
```

Every fact names a source of `sources.tsv`; every fact id named in `elements.tsv` and the record tables is in `record/facts.tsv`; every source has a public address and a sha256; every fact is cited. It prints:

```text
record: PASS (21 facts, 13 sources)
```

## 3. Rebuild the figure and its tables, and compare

```sh
python3 -I -B build/reproduce.py --out rebuilt --fonts /usr/share/fonts/truetype/noto
```

It runs `build/draw.py` into `rebuilt/`, compares `rebuilt/elements.tsv` and every table draw.py computes with the files held here byte for byte, compares the figure (byte for byte, or else with `build/pixeldiff.py`), and runs `build/check_claims.py`. It prints:

```text
elements.tsv: same bytes
figure.png: same bytes as the held figure
claims: PASS (12 claims)
reproduce: PASS
```

## 4. Check the claims against the record

```sh
python3 -I -B build/check_claims.py
```

Every sentence of `claims.tsv` rests on rows or elements this folder holds, and every number and name in it is found in `record/` or `elements.tsv`. It prints:

```text
claims: PASS (12 claims)
```

## 5. Plant faults and check that they are caught

```sh
python3 -I -B build/selftest.py --out selftest --fonts /usr/share/fonts/truetype/noto
```

It copies this folder once for each planted fault of its own list (a number the figure prints, changed in the table draw.py reads), rebuilds each copy with `build/reproduce.py`, and counts a fault as caught only when the comparison reports it (a step that stops before the comparison does not count); it also runs `build/check_claims.py --plant`, which changes a number the figure prints in one claim and must fail; then it rebuilds this folder unchanged, which must pass. It prints:

```text
plant 1 caught by comparison: the Huawei Ascend off-peak rate, 17.60, changed to 17.67 (reproduce: FAIL (elements.tsv differs))
plant 2 caught by comparison: claim C01: 4.1 -> 1.1 (a number the figure prints) (claims: FAIL (2 problems in 12 claims))
clean entry: reproduce: PASS
selftest: PASS (2 of 2 planted faults caught by comparison)
```

## 6. Check every file against the manifest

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
- `build/check_claims.py`: step: claims against the record.
- `build/check_record.py`: step: tables hold together.
- `build/draw.py`: draws the figure.
- `build/pixeldiff.py`: measures how far a rebuilt figure is from the one held here.
- `build/reproduce.py`: step: rebuild and compare.
- `build/requirements.txt`: the libraries and their versions.
- `build/selftest.py`: step: planted faults.
- `claims.tsv`: factual sentences about the figure's subject, each with its rows or facts.
- `elements.tsv`: strings drawn on the figure, each with the rows or facts it rests on.
- `figure.png`: the figure.
- `record/facts.tsv`: facts, each with its source and the source's own words.
- `record/figure_values.tsv`: strings of the figure, each with the facts it rests on.
- `record/rates.tsv`: estimates of off-peak revenue per accelerator-hour.
- `sources.tsv`: sources, each with its public address, the date saved and the sha256 of the copy read.
