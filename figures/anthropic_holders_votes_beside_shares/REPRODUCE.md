# Reproduce the figure

**Corrected on Dec. 23, 2026: page numbers.** Every page of Anthropic's prospectus stood here one too high, on the card as well. The number is printed at the foot of a page, but in the file it stands before the page's words, and our reader had taken it for the end of the page. No amount, no share and no quotation changed. The names of two facts (`P-noaffect-312`, `P-114-date`) keep the old number.

The figure draws the table "Principal and Selling Stockholders" of Anthropic, PBC's prospectus (pages 297 to 300), one row a holder, ranked by the table's own voting power after the offering. Everything printed is in `record/strings.tsv`; every string rests on rows of `record/facts.tsv`, each found again in the saved prospectus.

## What you need
- Python 3 with Pillow (`build/requirements.txt`).
- The prospectus, saved from the address in `sources.tsv` under the name in its column `save_as` (`anthropicpbc-424b4.htm`), in a folder of its own (called SOURCES below). `build/requote.py` compares its sha256 with `sources.tsv`.
- The Inter typeface, the four `.otf` files `build/draw.py` names, each with its sha256, in a folder (called FONTS below).

## Commands (run from this folder; each prints its last line as shown)
1. `python3 -I -B build/requote.py --sources SOURCES` finds every fact's words again on its printed page and fails to find each one-word-changed control. Last line: `requote: PASS`.
2. `python3 -I -B build/reproduce.py --out OUT --fonts FONTS` redraws the card into the new folder OUT, compares it with `figure.png` and `elements.tsv`, and checks it. Last line: `reproduce: PASS`.
3. `python3 -I -B build/check_figure.py` checks the card against its record. Last line: `check_figure: PASS`.
4. `python3 -I -B build/check_claims.py` checks `claims.tsv`. Last line: `check_claims: PASS (28 claims)`.
5. `python3 -I -B build/selftest.py --tmp TMP` plants 23 faults one at a time in copies under the empty folder TMP and shows each refused. Last line: `selftest: PASS (23 of 23 planted faults caught)`.

## Files
- `figure.png`: the card, 3000 by 3000.
- `elements.tsv`: every string and bar drawn, with its box, lines and type size.
- `record/ownership_rows.tsv`: every row of the table with its 15 cells as printed, its page and its place in the page's text. `record/ownership_notes.tsv`: every note under the table, whole. `record/facts.tsv`: the rows, the notes on one page each and the passages quoted, each with an altered control. `record/strings.tsv`: the strings drawn.
- `claims.tsv`: each statement made about the table, with its facts.
- `LIMITS.md`: what the figure does not show, and the rule that chooses and ranks the rows.
- `sources.tsv`: the source, its address, the time saved and its sha256.
