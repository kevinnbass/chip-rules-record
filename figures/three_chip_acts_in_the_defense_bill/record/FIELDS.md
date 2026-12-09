# The tables of record/

Every `.tsv` here is plain tab-separated text in UTF-8, column names on line 1, no cell quoted.

## cells.tsv: one line per cell of the card

The card has three columns, one per act, and six rows.

- `cell_id`: row and column, as `R1-A`.
- `row`: R1 Dario Amodei urged Congress to pass it; R2 Axios reported that Anthropic supports it; R3 Anthropic's own lobbying reports name it; R4 outside firms' lobbying reports for Anthropic name it; R5 where it stands in the defense bill text; R6 its sponsor says it is in.
- `column`: A the AI OVERWATCH Act (S. 4456, H.R. 6875); B the Chip Security Act (H.R. 3447, S. 1705); C the MATCH Act (H.R. 8170, S. 4281).
- `mark`: `filled` (the source says it), `numbers` (the bill numbers the reports name), `section` (the sections of the defense bill text), `quote` (the sponsor's own words).
- `value`: for a numbers, section or quote cell, what is printed. A sponsor's words run together in the post, uncut. A numbers cell whose bills stand in different quarters prints each number with its own quarters.
- `words`: the source's words, 25 at most; fragments in order are joined by ` ... `.
- `source_id`: the source (`sources.tsv`).
- `scope`: `whole` (the whole text); for a numbers cell, whose reports: `in-house` (Anthropic's own) or `outside firm`.
- `place`: where the words begin: `line N` of a page after its tags are removed; `pPAGE:LINE` (the PDF page of the House file and the bill's printed line number); `post ID`; for a numbers cell, bill number by bill number (joined by ` | `), the quarter and the filing id of every report that names it.
- `post`: for a quote cell, the post's id and its time in Unix seconds (`id@seconds`).
- `also`: other facts the cell rests on.

How words are matched: `build/fold.py` (letters and digits only, lower case; so spacing, line breaks, hyphens at line ends and punctuation do not matter).

## facts.tsv: the other facts the card and the texts rest on

- `fact_id`; `kind`: `found` (the words are in that scope of the source), `absent` (none of the terms, joined by ` | `, is), `names` (each of the names or phrases, joined by ` | `, is on the page; the fact itself is in `note`), `pages` (the file's page count), `count` (the words stand in that scope `value` times), `post` or `author` (a saved post's words, or its author's name), `post_absent` (none of the terms is in that post).
- `words`, `value`, `source_id`, `scope`, `place` as in cells.tsv. Other scopes: `markup` (a page with its tags kept, for the address a link carries); `raw` (the House file's whole text layer, page stamps included); `sec10321`, `sec10323`, `subtitleA`, `titleCIII` (that part of the House file).
- `control_words`, `control_place`: for an absence, words found in the same text and scope, and where: they show that the search could find words there. In the House file they run across a line break.
- `note`: what the fact is.

A post's date in Central time is its Unix time less six hours (November and December).

## namings_three_acts.tsv: the lobbying reports

The rows of the published table (`mb1-namings` of sources.tsv) for the six bills of the three acts, unchanged, one line per naming: `bill`, `quarter`, `filer_as_filed` (the registrant), `side` (`in-house` or `outside firm`), `filing_uuid`, `activity`, `issue_code`, `how_named`, `words_as_filed`, `filing_page` (the filing's public address). The table runs through the third quarter of 2026.

## strings.tsv: every string printed on the card

`string_id`, `kind`, `text`, `rests_on` (cells, facts and strings). `build/draw.py` prints these and nothing else.

## texts/

`claim.txt` and `long_post.txt`, word for word, with `texts.tsv` (the sha256 and bytes of each).
