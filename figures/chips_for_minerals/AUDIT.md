# What was checked: Chips for minerals

Every check here was made by script; no person checked the figure or its tables.

## Checks you can repeat with the scripts in this folder

The commands are in REPRODUCE.md, in the same order. Each printed what follows when this folder was written.

1. `python3 -I -B build/reproduce.py --out rebuilt`

   It runs `build/draw.py` (draws `figure.png` and `figure.html` into `rebuilt/`), `build/elements.py` (reads every drawn string from `figure.html` and joins it to its record rows through `build/element_rows.tsv`) and `build/drawn_numbers.py` (every number drawn, with the row that holds it), then compares each output with the file held in this folder and with `build/EXPECTED.tsv`. It printed:

   ```text
   elements.tsv: identical to the byte (63f89c89a9b62850)
   numbers.tsv: identical to the byte (1830e8a68c57bf8b)
   figure.png: identical to the byte (c04bc815757030ae)
   reproduce: PASS (3 of 3 files identical to the byte)
   ```

2. `python3 -I -B build/check.py`

   Every row an element or a claim names exists, and every row is named; every number, month and quotation drawn is found in the rows its element names; every number, quotation and name of `claims.tsv` is found in the record or the drawn strings. Then it plants faults in copies of the tables (its own list, printed as it runs) and must catch each. It printed:

   ```text
   plant caught: a number changed in an element (C2 element E01 "The day after Washington's December 2031 chip rules, Beijing said it would generally deny export permits to the United States for gallium, germanium and antimony.": number 2031 not in rows R01;R02)
   plant caught: a record value changed (row R04: 21,000 → 7,000 -> 21007 → 7,000) (C2 element E13 '21,000 → 7,000': number 21000 not in rows R04)
   plant caught: a number the figure prints changed in claim C04 (21,000 -> 21007) (C3 claim C04: number 21007 not in the record or the elements)
   plant caught: a name the figure prints replaced in claim C02 (China -> Reykjavik) (C3 claim C02: name 'Reykjavik' not in the record or the elements)
   check: PASS (47 elements, 10 claims, 9 record rows; 0 faults in the tables; 4 of 4 planted faults caught)
   ```

   Its planted faults, from its own list as it printed them:

   - a number changed in an element (C2 element E01 "The day after Washington's December 2031 chip rules, Beijing said it would generally deny export permits to the United States for gallium, germanium and antimony.": number 2031 not in rows R01;R02)
   - a record value changed (row R04: 21,000 → 7,000 -> 21007 → 7,000) (C2 element E13 '21,000 → 7,000': number 21000 not in rows R04)
   - a number the figure prints changed in claim C04 (21,000 -> 21007) (C3 claim C04: number 21007 not in the record or the elements)
   - a name the figure prints replaced in claim C02 (China -> Reykjavik) (C3 claim C02: name 'Reykjavik' not in the record or the elements)

3. `python3 -I -B build/requote.py --saved saved --plant`

   Each piece of a row's `words` (pieces are separated by ` ¦ `) must be found in the source the row names, and a copy of each piece with one word changed must not be. A page served today may differ from the copy read when the record was made: the script prints each file's sha256 beside the one `sources.tsv` gives. Run against the text of the copies saved when the record was made, it printed:

   ```text
   requote: PASS (21 pieces found, 0 not found; 0 changed copies found (must be 0))
   ```

4. `awk '{print $1 "  " $3}' MANIFEST.sha256 | sha256sum --check --quiet && echo "manifest: every file listed matches"`

   `MANIFEST.sha256` lists every file of this folder as `<sha256>  <bytes>  <path>`. It printed:

   ```text
   manifest: every file listed matches
   ```

## Made before this folder was written, by a script that is not in it

- `figure.png` is the same file, by sha256 (`c04bc815757030ae9592b8cd1f1eb106d85c5160133753222a1cc05f34e32449`), as the figure delivered for this record.

## Not checked

- No source was fetched again for this folder: a page served today may differ from the copy read.
- Where the drawn marks sit on the picture is checked only through the rebuilt figure's bytes, not mark by mark.
