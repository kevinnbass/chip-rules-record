# What was checked: Rare earths and the Pentagon's waivers

Every check here was made by script; no person checked the figure or its tables.

## Checks you can repeat with the scripts in this folder

The commands are in REPRODUCE.md, in the same order. Each printed what follows when this folder was written.

1. `python3 -I -B build/reproduce.py --out rebuilt`

   It runs `build/draw.py` (draws `figure.png` and `figure.html` into `rebuilt/`), `build/elements.py` (reads every drawn string from `figure.html` and joins it to its record rows through `build/element_rows.tsv`) and `build/drawn_numbers.py` (every number drawn, with the row that holds it), then compares each output with the file held in this folder and with `build/EXPECTED.tsv`. It printed:

   ```text
   elements.tsv: identical to the byte (a2f0519632931995)
   numbers.tsv: identical to the byte (5fff1fd947c13cf5)
   figure.png: identical to the byte (f7baf3da8a0b39ed)
   reproduce: PASS (3 of 3 files identical to the byte)
   ```

2. `python3 -I -B build/check.py`

   Every row an element or a claim names exists, and every row is named or listed in `build/unused_rows.tsv`; every number, month and quotation drawn is found in the rows its element names; every number, quotation and name of `claims.tsv` is found in the record or the drawn strings. Then it plants faults in copies of the tables (its own list, printed as it runs) and must catch each. It printed:

   ```text
   plant caught: a number changed in an element (C2 element E06 '2025 to': number 2025 not in rows R01)
   plant caught: a quotation changed in an element (C2 element E11: quotation 'sales tripled after the rule' not in the words of rows R02)
   plant caught: a record value changed (row R15: 130 -> 137) (C2 element E40 "eVAC's magnet plant employed 130 people": number 130 not in rows R15)
   plant caught: a number the figure prints changed in claim C08 (10 -> 17) (C3 claim C08: number 17 not in the record or the elements)
   plant caught: a name the figure prints replaced in claim C01 (Pentagon -> Reykjavik) (C3 claim C01: name 'Reykjavik' not in the record or the elements)
   check: PASS (63 elements, 14 claims, 21 record rows; 0 faults in the tables; 5 of 5 planted faults caught)
   ```

   Its planted faults, from its own list as it printed them:

   - a number changed in an element (C2 element E06 '2025 to': number 2025 not in rows R01)
   - a quotation changed in an element (C2 element E11: quotation 'sales tripled after the rule' not in the words of rows R02)
   - a record value changed (row R15: 130 -> 137) (C2 element E40 "eVAC's magnet plant employed 130 people": number 130 not in rows R15)
   - a number the figure prints changed in claim C08 (10 -> 17) (C3 claim C08: number 17 not in the record or the elements)
   - a name the figure prints replaced in claim C01 (Pentagon -> Reykjavik) (C3 claim C01: name 'Reykjavik' not in the record or the elements)

3. `python3 -I -B build/requote.py --saved saved --plant`

   Each piece of a row's `words` (pieces are separated by ` ¦ `) must be found in the source the row names, and a copy of each piece with one word changed must not be. A page served today may differ from the copy read when the record was made: the script prints each file's sha256 beside the one `sources.tsv` gives. Run against the text of the copies saved when the record was made, it printed:

   ```text
   requote: PASS (56 pieces found, 0 not found; 0 changed copies found (must be 0))
   ```

4. `awk '{print $1 "  " $3}' MANIFEST.sha256 | sha256sum --check --quiet && echo "manifest: every file listed matches"`

   `MANIFEST.sha256` lists every file of this folder as `<sha256>  <bytes>  <path>`. It printed:

   ```text
   manifest: every file listed matches
   ```

## Made before this folder was written, by a script that is not in it

- `figure.png` is the same file, by sha256 (`f7baf3da8a0b39eda683c2840a6dfab8dbd8206a5a1bf977e5f16bf7f99c232d`), as the figure delivered for this record.

## Not checked

- No source was fetched again for this folder: a page served today may differ from the copy read.
- Where the drawn marks sit on the picture is checked only through the rebuilt figure's bytes, not mark by mark.
