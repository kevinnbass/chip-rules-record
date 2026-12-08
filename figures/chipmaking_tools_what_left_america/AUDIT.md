# What was checked: Chipmaking tools: what left America

Every check here was made by script; no person checked the figure or its tables.

## Checks you can repeat with the scripts in this folder

The commands are in REPRODUCE.md, in the same order. Each printed what follows when this folder was written.

1. `python3 -I -B build/reproduce.py --out rebuilt`

   It runs `build/draw.py` (draws `figure.png` and `figure.html` into `rebuilt/`), `build/elements.py` (reads every drawn string from `figure.html` and joins it to its record rows through `build/element_rows.tsv`) and `build/drawn_numbers.py` (every number drawn, with the row that holds it) and `build/derive.py` (totals and changes of `record/cells.tsv`, into `derived.tsv`), then compares each output with the file held in this folder and with `build/EXPECTED.tsv`. It printed:

   ```text
   elements.tsv: identical to the byte (8b331b676a25da15)
   numbers.tsv: identical to the byte (73cca1af9803fea6)
   figure.png: identical to the byte (602dbae3f801cf52)
   derived.tsv: identical to the byte (c903678a90225b0b)
   reproduce: PASS (4 of 4 files identical to the byte)
   ```

2. `python3 -I -B build/check.py`

   Every row an element or a claim names exists, and every row is named or listed in `build/unused_rows.tsv`; every number, month and quotation drawn is found in the rows its element names; every number, quotation and name of `claims.tsv` is found in the record or the drawn strings. Then it plants faults in copies of the tables (its own list, printed as it runs) and must catch each. It printed:

   ```text
   plant caught: a number changed in an element (C2 element E03 'fell 69% by value.': number 69 not in rows R01)
   plant caught: a quotation changed in an element (C2 element E12: quotation 'sales tripled after the rule' not in the words of rows R04)
   plant caught: a record value changed (row R01: $734 million -> $741 million) (C2 element E08 '$734M · Was $1.944B in 2025': number 734 not in rows R01)
   plant caught: a number the figure prints changed in claim C01 (62 -> 69) (C3 claim C01: number 69.2 not in the record or the elements)
   plant caught: a name the figure prints replaced in claim C01 (United -> Reykjavik) (C3 claim C01: name 'Reykjavik' not in the record or the elements)
   check: PASS (36 elements, 11 claims, 20 record rows; 0 faults in the tables; 5 of 5 planted faults caught)
   ```

   Its planted faults, from its own list as it printed them:

   - a number changed in an element (C2 element E03 'fell 69% by value.': number 69 not in rows R01)
   - a quotation changed in an element (C2 element E12: quotation 'sales tripled after the rule' not in the words of rows R04)
   - a record value changed (row R01: $734 million -> $741 million) (C2 element E08 '$734M · Was $1.944B in 2025': number 734 not in rows R01)
   - a number the figure prints changed in claim C01 (62 -> 69) (C3 claim C01: number 69.2 not in the record or the elements)
   - a name the figure prints replaced in claim C01 (United -> Reykjavik) (C3 claim C01: name 'Reykjavik' not in the record or the elements)

3. `python3 -I -B build/requote.py --saved saved --plant`

   Each piece of a row's `words` (pieces are separated by ` ¦ `) must be found in the source the row names, and a copy of each piece with one word changed must not be. A page served today may differ from the copy read when the record was made: the script prints each file's sha256 beside the one `sources.tsv` gives. Run against the text of the copies saved when the record was made, it printed:

   ```text
   requote: PASS (26 pieces found, 0 not found; 0 changed copies found (must be 0))
   ```

4. `awk '{print $1 "  " $3}' MANIFEST.sha256 | sha256sum --check --quiet && echo "manifest: every file listed matches"`

   `MANIFEST.sha256` lists every file of this folder as `<sha256>  <bytes>  <path>`. It printed:

   ```text
   manifest: every file listed matches
   ```

## Made before this folder was written, by a script that is not in it

- `figure.png` is the same file, by sha256 (`602dbae3f801cf525a75fb6465a4be87dbe6a0e27cb18df17c4d95a7b92f9039`), as the figure delivered for this record.

## Not checked

- No source was fetched again for this folder: a page served today may differ from the copy read.
- Where the drawn marks sit on the picture is checked only through the rebuilt figure's bytes, not mark by mark.
