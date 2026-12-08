# Reproduce: Yangtze Memory after the listing

Directions to rebuild this figure and its tables from this folder alone, and to check them. Paths are relative to this folder; run every command from it. The commands below were run as written, in this order, in a fresh copy of this folder at its place in the repository, with `python3` an environment that already held the pinned libraries, and with no network.

## What you need

- Python 3.14 (the figure here was built with Python 3.14.4) and the libraries pinned in `build/requirements.txt` (playwright==1.62.0, pillow==12.3.0, numpy==2.5.3). `python3` below is the interpreter of an environment you can install into, for example a virtual environment you have made and activated.
- Google Chrome, at `/usr/bin/google-chrome` as in the command below (give another path to `--browser` if yours is elsewhere); the figure here was drawn with Google Chrome 158.0.8127.88, driven through Playwright 1.62.0.
- The fonts Inter and Inter Display, installed so that fontconfig finds them by those names (the Debian and Ubuntu package fonts-inter 4.1+ds-1 installs them in `/usr/share/fonts/opentype/inter`). Its files, by sha256:
  - `Inter-Black.otf` (sha256 `da79284ab25b9630e62d967d84fe1c3a1766fa2d7eb39314849ceb3b0759c362`)
  - `Inter-BlackItalic.otf` (sha256 `54302c38cf020111ea06deaa137ba0c17b703d0f8acf0a5cd37f054c09f11c51`)
  - `Inter-Bold.otf` (sha256 `9fc6261e817d0b1b2bf1953d8799bb1c837d11aeebbf83ae352e7b4d6de6425d`)
  - `Inter-BoldItalic.otf` (sha256 `84e07cd77951a855c668f71e63af261f42d019dc80e963326b4c560b1fca8dcd`)
  - `Inter-ExtraBold.otf` (sha256 `db2643a54b9c2492e99cd70f73702906d1677aedde969f63bffd4cbc3789ad6d`)
  - `Inter-ExtraBoldItalic.otf` (sha256 `8ca47cd667caebb133732d7f4d50022385d9d27c23a272b9520afc841ae75c70`)
  - `Inter-ExtraLight.otf` (sha256 `09c80155d69174316313b9b81eabacea453aa76817f8fd4be9c3c263034b67f9`)
  - `Inter-ExtraLightItalic.otf` (sha256 `192a8080af58199aa5954ccf254ed44ffd8b09944807d8f2010b9b36f4343818`)
  - `Inter-Italic.otf` (sha256 `3bdf49f72ad2f2959a2619ceef700784504f6d17f502e2e2bc6edce5d43ca631`)
  - `Inter-Light.otf` (sha256 `0817fd071377740a8e1cba673baf2c726ef5e5c4e6e0962c6e5bdc096329586d`)
  - `Inter-LightItalic.otf` (sha256 `8a82ddbbea502c53257e021de334990f3db64b4d78b03abbb713e405603188d0`)
  - `Inter-Medium.otf` (sha256 `6c222ed2c3660524dd0c14fb745e00fee65c5361ab28f60fba6730bf4e648763`)
  - `Inter-MediumItalic.otf` (sha256 `e19606d43736c84eae63cd4934d9d877e36bc615a8e0bcfc98d87fb037b9826f`)
  - `Inter-Regular.otf` (sha256 `d4f2b9e148059a15f014cb0f0b8fea8cd11bfa447dd483bedf1b0adc0e2ba799`)
  - `Inter-SemiBold.otf` (sha256 `0a4d30778fa2dc239368d90fd854b88b27e7ede737450da72686a90eca66f02c`)
  - `Inter-SemiBoldItalic.otf` (sha256 `a350102650a86612efa66e0291315dba24be43e1f3716359c17d365376bea11e`)
  - `Inter-Thin.otf` (sha256 `cac20f7a0c98f45770b098f3eea4bbf5ca020f91602ae119342198dfca14107c`)
  - `Inter-ThinItalic.otf` (sha256 `d33dd9cdf84781e35accad58086a13b494cfac33f35d2eca697579a11a86b6f5`)
  - `InterDisplay-Black.otf` (sha256 `84ca5a51b3303c01b48cdd271637d3d20c263e09d00ec0ff2a945f122492a4d0`)
  - `InterDisplay-BlackItalic.otf` (sha256 `23567c0b610fc7a7687cadf0becd0826798fedfadfc9e1667917d62d19efbef4`)
  - `InterDisplay-Bold.otf` (sha256 `d7a7394984bbb3bc3c3e507a6618d34e006c94f27c7105d0ef4376667aeaf4ee`)
  - `InterDisplay-BoldItalic.otf` (sha256 `095f2bd9b95275826bd361f80ce40b3619b4cb586c7bc4f64d5210cedb29fd89`)
  - `InterDisplay-ExtraBold.otf` (sha256 `0c69ed0a858246e986f4205947fdb631cf0e0eda00bee13e3665e0745d47786b`)
  - `InterDisplay-ExtraBoldItalic.otf` (sha256 `fe8ecdf422116dbd380707fdde10377aa6c23883b5f6bf5b024ca8ddbf001598`)
  - `InterDisplay-ExtraLight.otf` (sha256 `ce77d43ea6954950cdf0b72525a06555a2570e24c030a7ce28142aaf360b6f0b`)
  - `InterDisplay-ExtraLightItalic.otf` (sha256 `95803132d2f383a629ec49f3b090f1520a8afec281936c4bd6f520271856c7ff`)
  - `InterDisplay-Italic.otf` (sha256 `1aebd4cf46aadb7c59eca4007f41c6725cafc082876833b4c92543f5444f2cdb`)
  - `InterDisplay-Light.otf` (sha256 `86038978bb5204bce49cd306586d88dd325010bac065099b8588f8bbe8a94391`)
  - `InterDisplay-LightItalic.otf` (sha256 `5a84fbda0aa0b5c77dcf98eae361c4af1791ee952d443195b8947e11b2fc2225`)
  - `InterDisplay-Medium.otf` (sha256 `9a17712bbd6da13b7ce9beb056d19fe15648799a11d5c35f8086a1270a0d13b2`)
  - `InterDisplay-MediumItalic.otf` (sha256 `50dc3f67a6b9c73e4174538c908d3970b6cff847258ab00deaffd75eaa67348d`)
  - `InterDisplay-Regular.otf` (sha256 `35c1f7437dd6d63f4e60a49144df4b4e4edc190e13ffc1e54b86083747fe3acf`)
  - `InterDisplay-SemiBold.otf` (sha256 `991234562ac06b47aefa2ca4d4ff74360a164a5653ec05357816fc4ffe3ca8a2`)
  - `InterDisplay-SemiBoldItalic.otf` (sha256 `fabf4d338bcd65d9d4d9b051ec40d787aa4b9bff526af954c0ab90189d4ee8d4`)
  - `InterDisplay-Thin.otf` (sha256 `19603bb14a8639d7ed6bbaaa93dc0769cacd37a0aa42be8683b8fc10fc71863c`)
  - `InterDisplay-ThinItalic.otf` (sha256 `8077baefe0ac4bd21391421eda7b592c46e0dde3b098dbec96f941f1142774a2`)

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
record: PASS (75 facts, 21 sources)
```

## 3. Rebuild the figure and its tables, and compare

```sh
python3 -I -B build/reproduce.py --out rebuilt --browser /usr/bin/google-chrome
```

It runs `build/draw.py` into `rebuilt/`, compares `rebuilt/elements.tsv` and every table draw.py computes with the files held here byte for byte, compares the figure (byte for byte, or else with `build/pixeldiff.py`), and runs `build/check_claims.py`. It prints:

```text
elements.tsv: same bytes
record/books_bn_yuan.tsv: same bytes
record/nand_sales_by_quarter_bn_yuan.tsv: same bytes
figure.png: same bytes as the held figure
claims: PASS (15 claims)
reproduce: PASS
```

## 4. Check the claims against the record

```sh
python3 -I -B build/check_claims.py
```

Every sentence of `claims.tsv` rests on rows or elements this folder holds, and every number and name in it is found in `record/` or `elements.tsv`. It prints:

```text
claims: PASS (15 claims)
```

## 5. Plant faults and check that they are caught

```sh
python3 -I -B build/selftest.py --out selftest --browser /usr/bin/google-chrome
```

It copies this folder once for each planted fault of its own list (a number the figure prints, changed in the table draw.py reads), rebuilds each copy with `build/reproduce.py`, and counts a fault as caught only when the comparison reports it (a step that stops before the comparison does not count); it also runs `build/check_claims.py --plant`, which changes a number the figure prints in one claim and must fail; then it rebuilds this folder unchanged, which must pass. It prints:

```text
plant 1 caught by comparison: Gartner's 2022 share for Yangtze Memory, 3.61, changed to 3.68 (the table and the string it rests on) (reproduce: FAIL (elements.tsv differs))
plant 2 caught by comparison: claim C04: 19.2 -> 16.2 (a number the figure prints) (claims: FAIL (1 problems in 15 claims))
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
- `record/books_bn_yuan.tsv`: years of the books in billion yuan, computed from the prospectus cells.
- `record/element_facts.tsv`: rules joining each drawn string to the facts it rests on.
- `record/facts.tsv`: facts, each with its source and the source's own words.
- `record/nand_sales_by_quarter_bn_yuan.tsv`: quarters of NAND sales in billion yuan, computed from the prospectus cells.
- `record/prospectus_cells.tsv`: cells of the draft prospectus, as printed (units of 10,000 yuan).
- `record/shares.tsv`: market shares, each with its tracker and period.
- `sources.tsv`: sources, each with its public address, the date saved and the sha256 of the copy read.
