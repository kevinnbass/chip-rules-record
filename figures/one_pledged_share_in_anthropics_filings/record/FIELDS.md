# The tables of record/

Every `.tsv` here is plain tab-separated text in UTF-8, column names on line 1, no cell quoted: a quotation mark is an
ordinary character, and no cell holds a tab or a line break.

## cells.tsv: one line per station cell and per number of the card

The card follows one pledged share through six numbered stations; station 3 and station 6 have two halves (A and B).
Under the stations is a strip of three numbers.

- `cell_id`: `S1` to `S6B` for the stations, `N1` to `N3` for the numbers.
- `station`: the station's number, or `numbers` for the strip.
- `mark`: `filled` (a filing says it), `hollow` (not public: no filing names it), `number` (a number of the strip).
- `value`: for a number, what is printed.
- `words`: the filing's own words, 25 at most, printed on the card in quotation marks (for a number, the sentence it
  stands in). Empty for the hollow cell, which rests on the facts named in `also` and on `record/strings.tsv`.
- `source_id`: the source (`sources.tsv`).
- `scope`: `whole` (the whole page), or `from A to B` (from the words A, which stand once in the page, to the words B
  after them): the words must be found there.
- `place`: where the words begin: `line N` of the page with its tags removed, as `build/fold.py` reads it.
- `section`: the document and section printed under the words.
- `also`: other facts the cell rests on.

How words are matched: `build/fold.py` (lower case, letters and digits only; curly quotation marks count as straight
ones; spacing, line breaks and punctuation do not matter). Words in pieces are joined by ` ... `, found in order.

## facts.tsv: every fact the card and the texts rest on

- `fact_id`; `kind`: `found` (the words are on the page), `absent` (none of the terms, joined by ` | `, is on the
  page), `nameset` (the names the page prints that end in Fund, Foundation, Trust, Charitable, Charity, Institute,
  Center, Centre, Philanthropy, Giving, Society or Initiative are exactly those of `value`, joined by ` | `).
- `words`, `value`, `source_id`, `scope`, `place` as in cells.tsv.
- `control_words`, `control_place`: for an absence, words found on the same page, and where: they show that the search
  could find words there. For a set of names, `control_words` is a name that must be among those found.
- `note`: what the fact is.

## strings.tsv: every string printed on the card

`string_id`, `kind`, `text`, `rests_on` (cells, facts and other strings). `build/draw.py` prints these and nothing
else; `build/check_card.py` finds every number and quotation of each in the words of the rows it rests on.

## texts/

`claim.txt` and `long_post.txt`, word for word, with `texts.tsv` (the sha256 and bytes of each). The first line of
the long text is left to the writer (`[YOUR FIRST LINE]`).
