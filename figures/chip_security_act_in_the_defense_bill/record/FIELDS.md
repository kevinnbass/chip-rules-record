# The tables of record/

Every `.tsv` here is plain tab-separated text in UTF-8, column names on line 1, no cell quoted.

## cells.tsv: one line per cell of the card

The card has four columns of text and seven rows of provision.

- `cell_id`: row and column, as `R1-A`.
- `row`: R1 requires location verification; R2 lists location verification as one of four kinds of chip security mechanism; R3 a rule of construction against a mandate for hardware changes to verify location; R4 the deadline for the primary requirement; R5 whether more mechanisms, if found appropriate, shall or may be required; R6 the requirements can be waived; R7 allows a record of each covered product's location and current end-user.
- `column`: A S. 1705 as introduced (May 8, 2025); B H.R. 3447 as introduced (May 15, 2025); C the substitute for H.R. 3447 (House Foreign Affairs markup of March 26, 2026); D Title CIII, Subtitle A of the defense bill text posted in the House (stamped December 8, 2026).
- `mark`: `filled` (the provision's words are in that text), `hollow` (they are not), `number` (the text's own days, year or verb).
- `value`: for a `number` cell, what is drawn (`180 days`, `1 year`, `shall`, `may`), read from the cell's own words.
- `words`: for a filled or number cell, the provision's words in that text, 25 at most. For a hollow cell, the terms looked for and not found, joined by ` | `.
- `source_id`: the text (`sources.tsv`).
- `scope`: `whole` (the whole text) or `subA` (Subtitle A of Title CIII of the House file, from the heading of section 10301 to the heading of section 10311).
- `place`: where the words begin: `line N` of the text (an HTML page after its tags are removed; the substitute's text layer) or `pPAGE:LINE` (the PDF page of the House file and the bill's printed line number).
- `control_words`, `control_place`: for a hollow cell, words that are found in the same text and scope, and where: they run over a line break in every one of the four texts, so they show that the search finds words there.
- `comparison_row`: the row of `comparison_rows.tsv` the cell agrees with, where there is one.

How the words are matched: `build/fold.py` (letters and digits only, lower case; so spacing, line breaks, hyphens at line ends and punctuation do not matter).

## facts.tsv: the other facts the card and the claims rest on

Columns as in cells.tsv, with `fact_id`, `kind` (`found`, `absent` or `post`) and `note`. A `post` fact gives in `value` the post's id and its time in Unix seconds (`id@seconds`); its date in Central time is that time less six hours (December). Scope `raw` is the whole text layer of the House file, page stamps included.

## strings.tsv: every string printed on the card

`string_id`, `kind`, `text`, `rests_on` (cells and facts). `build/draw.py` prints these and nothing else.

## comparison_rows.tsv and section_rows.tsv

Rows C01 to C12 and L1 of a comparison of Subtitle A with the earlier texts, and rows S01 to S18 of a table of Subtitle A provision by provision, as they were made, with their own columns:

- comparison_rows.tsv: `row`, `bill`, `standalone_source` (s1705 S. 1705; hr3447ans the substitute), `standalone_text_as_saved`, `provision`, `standalone_words`, `defense_section`, `defense_words`, `defense_page_line`, `absent_terms_in_that_section`, `status` (IN THE DEFENSE TEXT AS WRITTEN, IN IT IN OTHER WORDS, NOT IN IT, NEW IN IT, SUMMARY), `note`.
- section_rows.tsv: `row`, `section`, `part`, `kind`, `who_must_act`, `what_in_its_own_words`, `by_when`, `products_and_countries`, `licenses_already_granted`, `what_congress_gets`, `sunset_or_waiver`, `first_place_in_its_section_of_each_quotation_page_line`.

NEW IN IT and "S. 1705 has no ..." in these rows compare the posted text with S. 1705: some of it stands in the substitute of March 2026 already, as column C of the card shows.

## texts/

Short claims and medium texts about the card's subject, word for word; `texts.tsv` gives each file's sha256. `claims.tsv` (one level up) ties every sentence of each to the rows it rests on.
