# The tables of record/

Every `.tsv` here is plain tab-separated text in UTF-8, column names on line 1, no cell quoted.

## cells.tsv: one line per cell of the card

The card has four columns of text and eight rows of provision (R5n is the note under the days of row R5).

- `cell_id`: row and column, as `R1-A`.
- `row`: R1 ends licenses already granted; R2 bars new licenses for a time; R3 denies all licenses for restricted chips; R4 denies every covered chip to firms abroad headquartered in a country of concern; R5 days of notice to Congress before a license; R5n the 60 days of the summer months; R6 a testing lab reviews every shipment; R7 shipments to China capped at half of U.S. shipments.
- `column`: A S. 4456 as introduced (April 30, 2026); B S.Amdt. 6451 (Congressional Record, June 24, 2026); C S.Amdt. 6575 (Congressional Record, July 13, 2026); D section 10321 of the defense bill text posted in the House (stamped December 8, 2026).
- `mark`: `filled` (the provision's words are in that text), `hollow` (they are not), `number` (the days the text gives).
- `value`: for a number cell, the days, read from the cell's own words.
- `words`: for a filled or number cell, the provision's words in that text, 25 at most; fragments in order are joined by ` ... `. For a hollow cell, the terms looked for and not found, joined by ` | `.
- `source_id`: the text (`sources.tsv`).
- `scope`: `whole` (the whole text) or `sec10321` (section 10321 of the House file, from its heading to the heading of section 10322).
- `place`: where the words begin: `line N` of the text (an HTML page after its tags are removed) or `pPAGE:LINE` (the PDF page of the House file and the bill's printed line number).
- `control_words`, `control_place`: for a hollow cell, words that are found in the same text and scope, and where: they show that the search could find words there.
- `comparison_row`: the row of `comparison_rows.tsv` the cell agrees with, where there is one.

How the words are matched: `build/fold.py` (letters and digits only, lower case; so spacing, line breaks, hyphens at line ends and punctuation do not matter).

## facts.tsv: the other facts the card and the claims rest on

Columns as in cells.tsv, with `fact_id`, `kind` (`found`, `absent` or `post`) and `note`. A `post` fact gives in `value` the post's id and its time in Unix seconds (`id@seconds`); its date in Central time is that time less six hours (December). Scope `raw` is the whole text layer of the House file, page stamps included.

## strings.tsv: every string printed on the card

`string_id`, `kind`, `text`, `rests_on` (cells and facts). `build/draw.py` prints these and nothing else.

## comparison_rows.tsv and section_rows.tsv

Rows C13 to C35 and L2 of a comparison of section 10321 with each earlier text of the bill, and rows S23 to S40 of a table of section 10321 provision by provision, as they were made, with their own columns:

- comparison_rows.tsv: `row`, `bill`, `standalone_source` (s4456 S. 4456; sa6451 S.Amdt. 6451; sa6575 S.Amdt. 6575; hr6875ans the House committee's substitute of January 21, 2026), `standalone_text_as_saved`, `provision`, `standalone_words`, `defense_section`, `defense_words`, `defense_page_line`, `absent_terms_in_that_section`, `status` (IN THE DEFENSE TEXT AS WRITTEN, IN IT IN OTHER WORDS, NOT IN IT, NEW IN IT, SUMMARY), `note`.
- section_rows.tsv: `row`, `section`, `part`, `kind`, `who_must_act`, `what_in_its_own_words`, `by_when`, `products_and_countries`, `licenses_already_granted`, `what_congress_gets`, `sunset_or_waiver`, `first_place_in_its_section_of_each_quotation_page_line`.

Two notes (C18, S40) name `verify.py`: the check that was run with the comparison, which is not in this folder; this folder's own checks are in `build/`.

## texts/

`claim.txt` and `medium.txt`: a short claim and a medium text about the card's subject, word for word as checked; `texts.tsv` gives each file's sha256. `claims.tsv` (one level up) ties every sentence of both to the rows it rests on.
