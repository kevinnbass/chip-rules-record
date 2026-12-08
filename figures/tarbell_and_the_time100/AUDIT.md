# What was checked: Tarbell and the TIME100 AI

Every check here was made by script; no person checked the figure or its tables.

## Checks you can repeat with the scripts in this folder

The commands are in REPRODUCE.md, in the same order. Each printed what follows when this folder was written.

1. `python3 -I -B build/check_record.py`

   Every fact names a source of `sources.tsv`; every fact id named in `elements.tsv` and the record tables is in `record/facts.tsv`; every source has a public address and a sha256; every fact is cited, or listed in `build/unused_facts.tsv`. It printed:

   ```text
   record: PASS (18 facts, 41 sources)
   ```

2. `python3 -I -B build/reproduce.py --out rebuilt --browser /usr/bin/google-chrome`

   It runs `build/draw.py` into `rebuilt/`, compares `rebuilt/elements.tsv` and every table draw.py computes with the files held here byte for byte, compares the figure (byte for byte, or else with `build/pixeldiff.py`), and runs `build/check_claims.py`. It printed:

   ```text
   elements.tsv: same bytes
   figure.png: same bytes as the held figure
   claims: PASS (17 claims)
   reproduce: PASS
   ```

3. `python3 -I -B build/check_claims.py`

   Every sentence of `claims.tsv` rests on rows or elements this folder holds, and every number and name in it is found in `record/` or `elements.tsv`. It printed:

   ```text
   claims: PASS (17 claims)
   ```

4. `python3 -I -B build/selftest.py --out selftest --browser /usr/bin/google-chrome`

   It copies this folder once for each planted fault of its own list (a number the figure prints, changed in the table draw.py reads), rebuilds each copy with `build/reproduce.py`, and counts a fault as caught only when the comparison reports it (a step that stops before the comparison does not count); it also runs `build/check_claims.py --plant`, which changes a number the figure prints in one claim and must fail; then it rebuilds this folder unchanged, which must pass. It printed:

   ```text
   plant 1 caught by comparison: the Survival and Flourishing Fund's Tarbell amount, 520000, changed to 520007 (reproduce: FAIL (elements.tsv differs))
   plant 2 caught by comparison: claim C05: 520,000 -> 520,007 (a number the figure prints) (claims: FAIL (1 problems in 17 claims))
   clean entry: reproduce: PASS
   selftest: PASS (2 of 2 planted faults caught by comparison)
   ```

   Its planted faults, from its own list as it printed them:

   - the Survival and Flourishing Fund's Tarbell amount, 520000, changed to 520007 (reproduce: FAIL (elements.tsv differs))
   - claim C05: 520,000 -> 520,007 (a number the figure prints) (claims: FAIL (1 problems in 17 claims))

5. `awk '{print $1 "  " $3}' MANIFEST.sha256 | sha256sum --check --quiet && echo "manifest: every file listed matches"`

   `MANIFEST.sha256` lists every file of this folder as `<sha256>  <bytes>  <path>`. It printed:

   ```text
   manifest: every file listed matches
   ```

## Made before this folder was written, by a script that is not in it

- `figure.png` is the same file, by sha256 (`f5ec35accff366da05b3c642008347140967907eb64718bf15aee253ae803b93`), as the figure delivered for this record.
- The record against the saved copies of its sources: each saved copy was hashed again and compared with `sources.tsv`, and the words of each fact were looked for again in the saved copy. Result: 58 confirmed, 0 not confirmed, 1 computed (sources whose sha256 matched plus facts whose words were found; a computed fact has no words to find and is explained in its own note). Control: the same search, given one planted passage per entry that no saved page holds, reported it not found (58 confirmed, 1 not confirmed, 1 computed).

## Not checked

- No source was fetched again for this folder: a page served today may differ from the copy read.
- Where the drawn marks sit on the picture is checked only through the rebuilt figure's bytes, not mark by mark.
