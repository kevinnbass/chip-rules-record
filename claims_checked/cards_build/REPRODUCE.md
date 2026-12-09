# Reproduce: the seven claim cards

Each folder `claims_checked/<nn_slug>/` holds `card.png`, one square card (3000 x 3000) for the claim of that folder: Chris McGuire's words in the upper block, the record's words in the lower block on a grey ground, each with who wrote them and the date, at most one plain line under the blocks, and the sources in the foot. `card_elements.tsv` beside it lists every string drawn and every highlight, with what it rests on and its box. This folder, `cards_build/`, draws all seven from one table. Run every command below from `claims_checked/`, in this order. No command uses the network.

## The files of this folder

- `card_strings.tsv`: every string printed on the seven cards, one row each: `page`, `block` (`head_his`, `his_quote`, `his_attr`, `head_rec`, `rec_quote`, `rec_attr`, `plain`, `foot`), `text`, `source` (a `source_id` of the page's `sources.tsv`), `date` (the date the name line prints: for a post on X, its time converted to US Central; for a document, the date it prints), `where_found` (where the words or the date were read in the saved copy whose sha256 is in `sources.tsv`), `rests_on` (the row of the page's `claims.tsv` and the source), `mark` (the words highlighted, the same colour on both blocks).
- `draw_cards.py`: draws the seven cards from `card_strings.tsv`. Nothing printed is typed in the script.
- `check_cards.py`: checks the cards against the table and, in this repository, against each page's `claims.tsv`.
- `reproduce.py`: draws the seven again into a new folder and compares them with the cards held.
- `requirements.txt`: the one library (pillow==12.3.0). The cards here were built with Python 3.14.4.
- `FONTS.md`: the four font files, their licence and sha256.
- `MANIFEST.sha256`: sha256, bytes and path of the seven cards.

## 1. Install the library

```sh
python3 -m pip install -r cards_build/requirements.txt
```

## 2. Check the cards

```sh
python3 -I -B cards_build/check_cards.py
```

Each page has its two heads, two quotations (at most 40 words each), two name lines with their dates, at most one plain line and a foot that prints both dates; straight quotation marks only; no verdict word, arrow, tick or cross outside the quotations; the plain line's arithmetic is recomputed; every string of the table is drawn once as the table gives it, and no string leaves the card or overlaps another; each quotation and the passage of the `claims.tsv` row it names hold each other, and the plain line is the sentence of its row. It prints:

```text
cards: 7; strings: 51; elements: 84; claims rows: checked
check_cards: PASS
```

## 3. Plant faults and check that they are caught

```sh
python3 -I -B cards_build/check_cards.py --selftest
```

It plants eight faults one at a time in copies held in memory and passes only if each is caught for its own reason, then checks the unchanged copy. It prints:

```text
plant 1 caught: a drawn quotation with one word changed (testing -> tests) (...)
plant 2 caught: a quotation with one word changed in the table and on the card (single -> dual) (...)
plant 3 caught: a name line without its date (...)
plant 4 caught: a date moved (November 17 -> 18) (...)
plant 5 caught: a verdict word in the plain line (...)
plant 6 caught: a curly quotation mark (...)
plant 7 caught: the plain line's result changed (2.0% -> 1.3%) (...)
plant 8 caught: the foot left off a card (...)
clean copy: every check passes
check_cards selftest: PASS (8 of 8 planted faults caught)
```

(the text in brackets is the problem the check reported).

## 4. Draw the cards again and compare

```sh
python3 -I -B cards_build/reproduce.py --out rebuilt_cards --fonts /usr/share/fonts/opentype/inter
```

`rebuilt_cards/` must not hold the cards yet. It prints one line per card drawn, one line per card compared, then:

```text
check_cards on the rebuilt cards: PASS
reproduce: PASS (7 of 7 cards identical to the byte)
```

The tables must match byte for byte on any machine. With another font rasteriser a card may differ in pixels: `reproduce.py` then accepts it only within its tolerance (a mean difference of at most 3.0 per channel and at most 4% of pixels changed by more than 48) and says so instead of calling it identical. That tolerance was not tried on another machine.

## 5. Check the cards against the manifest

```sh
awk '{print $1 "  " $3}' cards_build/MANIFEST.sha256 | sha256sum --check --quiet && echo "manifest: every card listed matches"
```

It prints:

```text
manifest: every card listed matches
```

## Finding the quotations again

Each quotation was found word for word (curly quotation marks straightened, line breaks read as spaces) in the saved copy named by its `source`; `where_found` gives the line of that copy, or for a post on X the place of the post in the saved timeline page. The saved copies are not in this repository; each page's `sources.tsv` gives the public address, the time saved and the sha256 of the copy read. In card 08 the Federal Register prints the term as `` `total DRAM bandwidth' `` (an opening backtick); the card prints it with straight marks.

## The tables

Every `.tsv` file here is plain tab-separated text in UTF-8, with the column names on its line 1: no cell is quoted, a quotation mark is an ordinary character, and no cell holds a tab or a line break.
