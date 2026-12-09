# The tables of record/

Every `.tsv` here is plain tab-separated text in UTF-8, column names on line 1, no cell quoted.

## cells.tsv: one line per cell of the card

The card has four columns of text and eight rows of provision.

- `cell_id`: row and column, as `R1-A`.
- `row`: R1 lists all deep ultraviolet immersion machines by name; R2 the volume test, as a percent of demand; R3 lists cryogenic etch and cobalt deposition tools in what the covered equipment includes; R4 names tools only for the review to consider; R5 lists hybrid and thermocompression bonding equipment in what the covered equipment includes; R6 days until the rules on U.S.-made equipment; R7 U.S. controls on the equipment of an ally that does not match; R8 ends after five years.
- `column`: A H.R. 8170 as introduced (April 2, 2026); B S. 4281 as introduced (April 13, 2026); C the substitute to H.R. 8170 offered by Mr. Baumgartner (pages stamped April 20, 2026); D section 10323 of the defense bill text posted in the House (stamped December 8, 2026).
- `mark`: `filled` (the provision's words are in that text), `hollow` (they are not), `number` (the number the text gives: percent in R2, days in R6).
- `value`: for a number cell, the number, read from the cell's own words.
- `words`: for a filled or number cell, the provision's words in that text, 25 at most; fragments in order are joined by ` ... `. For a hollow cell, the terms looked for and not found, joined by ` | `.
- `source_id`: the text (`sources.tsv`).
- `scope`: `whole` (the whole text); `sec10323` (section 10323 of the House file, from its heading to the heading of section 10324); `sec10323_list` (inside section 10323, the list of what key chokepoint equipment includes, from "(ii) includes" to the heading "(3) CONSIDERATION").
- `place`: where the words begin: `line N` of the text (an HTML page after its tags are removed, or the text layer of a PDF) or `pPAGE:LINE` (the PDF page of the House file and the bill's printed line number).
- `control_words`, `control_place`: for a hollow cell, words that are found in the same text and scope, and where: they show that the search could find words there. In the House file they run across a line break.
- `comparison_row`: the row of `comparison_rows.tsv` the cell agrees with, where there is one (the comparison was made against S. 4281 only).

How the words are matched: `build/fold.py` (letters and digits only, lower case; so spacing, line breaks, hyphens at line ends and punctuation do not matter).

## facts.tsv: the other facts the card and the claims rest on

Columns as in cells.tsv, with `fact_id`, `kind` (`found`, `absent`, `post` or `author`) and `note`. A `post` or `author` fact gives in `value` the post's id and its time in Unix seconds (`id@seconds`); its date in Central time is that time less six hours (December). Scope `raw` is the whole text layer of a PDF, page stamps included.

## strings.tsv: every string printed on the card

`string_id`, `kind`, `text`, `rests_on` (cells, facts and rows). `build/draw.py` prints these and nothing else.

## comparison_rows.tsv and section_rows.tsv

Rows C44 to C55 of a comparison of the defense bill's chip sections with earlier texts (for this section, S. 4281), and rows S48 to S58 of a table of section 10323 provision by provision, as they were made, with their own columns:

- comparison_rows.tsv: `row`, `bill`, `standalone_source` (s4281: S. 4281 as introduced), `standalone_text_as_saved`, `provision`, `standalone_words`, `defense_section`, `defense_words`, `defense_page_line`, `absent_terms_in_that_section`, `status` (IN THE DEFENSE TEXT AS WRITTEN, IN IT IN OTHER WORDS, NOT IN IT, NEW IN IT), `note`.
- section_rows.tsv: `row`, `section`, `part`, `kind`, `who_must_act`, `what_in_its_own_words`, `by_when`, `products_and_countries`, `licenses_already_granted`, `what_congress_gets`, `sunset_or_waiver`, `first_place_in_its_section_of_each_quotation_page_line`.

## texts/

`claim.txt`, `medium.txt` and `medium__closing_question_to_readers.txt`: a short claim and a medium text about the card's subject, word for word; `texts.tsv` gives each file's sha256. `claims.tsv` (one level up) ties every sentence of each to the rows it rests on.
