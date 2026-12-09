# What was checked: The MATCH Act, text by text

Every check here was made by script; no person checked the card or its tables.

## Checks you can repeat with the scripts in this folder

The commands are in REPRODUCE.md, in the same order. Each printed what follows when this folder was written.

1. `python3 -I -B build/check_claims.py`

   It printed:

   ```text
   claims: PASS (65 claims)
   ```

2. `python3 -I -B build/reproduce.py --out rebuilt --fonts /usr/share/fonts/opentype/inter`

   It printed:

   ```text
   draw: 83 elements, figure.png 3000 x 3000
   elements.tsv: same bytes
   figure.png: same bytes as the held figure
   cells: 32 (14 filled, 11 hollow, 6 numbers, 1 word); elements: 83; strings: 45
   check_card: PASS
   claims: PASS (65 claims)
   reproduce: PASS
   ```

3. `python3 -I -B build/check_card.py`

   It printed:

   ```text
   cells: 32 (14 filled, 11 hollow, 6 numbers, 1 word); elements: 83; strings: 45
   check_card: PASS
   ```

4. `python3 -I -B build/requote.py --sources downloads`

   It printed:

   ```text
   baumgartner-x-20261208: sha256 as recorded
   house-ndaa27-20261208: sha256 as recorded
   hr8170-ans-20260420: sha256 as recorded
   hr8170-billstatus: sha256 as recorded
   hr8170-ih: sha256 as recorded
   s4281-is: sha256 as recorded
   record/cells.tsv: filled 14, hollow 11, number 6, word 1 as recorded
   record/facts.tsv: absent 13, author 1, found 43, post 3 as recorded
   requote: PASS
   ```

5. `python3 -I -B build/selftest.py --out selftest --sources downloads`

   It printed:

   ```text
   plant 1 caught: a wrong mark in the record: R3-C hollow -> filled (R3-C: no place)
   plant 2 caught: a wrong mark on the card: the element of R5-D filled -> hollow (R5-D: drawn as hollow, record says filled)
   plant 3 caught: his quotation with one word changed (advanced -> modern) in string T03 (T03: quotation not found in its rows: "Very pleased that my MATCH act bill - to keep the world's mo")
   plant 4 caught: a number changed in claim M24 (240 -> 250 days) (M24: number 250 is in none of its rows)
   plant 5 caught: a number cell changed: R6-C 240 -> 150 (R6-C: value 150 is not the number its words give)
   plant 6 caught: a word cell changed: R1-C "by number" -> "by name" (R1-C: word "by name" is not a word its own words give)
   plant 7 caught: a quotation altered in a cell: R2-D "75 percent" -> "70 percent" (record/cells.tsv R2-D: words not found in scope)
   plant 8 caught: a hollow mark over words the text holds: R3-C terms -> "deep ultraviolet" (record/cells.tsv R3-C: term found in scope: deep ultraviolet)
   plant 9 caught: the number of a word cell altered: R1-C 3B993.f.1.b.2 -> 3B993.f.1.b.3 (record/cells.tsv R1-C: words not found in scope)
   clean copy: every check passes
   selftest: PASS (9 of 9 planted faults caught)
   ```

## What the cells rest on

- 32 cells: 14 filled, 11 hollow, 6 numbers, 1 word. Every filled, number or word cell's words were found in its text at the place recorded; every hollow cell's terms were not found in its text and scope, and its control words were (step 4 above).
- 60 facts, found, absent or read from the saved post the same way.
- The cells of H.R. 8170 as introduced (column A) and of the substitute (column C) were established here from their own texts; the comparison rows were made against S. 4281 only.
- A negative on the House text counts only on its folded text (words broken across lines joined), and only with control words that run across a line break; `build/requote.py` refuses a control that does not.
- The texts were read in copies saved from the public addresses of `sources.tsv`; the sha256 of each copy is given there.

## Checks made with the comparison, outside this folder

- The comparison of the chip sections of the defense bill with earlier texts (`record/comparison_rows.tsv` holds its rows C44 to C55, about this section) was checked when it was made by its own script, which printed "VERIFY: PASS".
- All 55 rows C01 to C55 of that comparison were then read a second time with separate code, not the comparison's: each quotation of an earlier text was looked for in the saved text the row names, each quotation of the defense text inside the section the row names, and each absence and each "as written" was tested. Of 163 tests, 156 matched by script; the other 7 were read one by one by an AI model, and all 7 are as the table has them (one of them is C55, the absence of the MATCH Act's name across the title). Controls: a planted quotation was not found, and words of another bill were not found.
- The scripts of this second read are not in this folder; the counts above are as they were reported when it was made.

## A second read of the card, with separate code

The card was then read whole a second time (its picture, `record/cells.tsv`, the post texts of `record/texts/` and their claims) with separate code, and the hits its searches printed were read by an AI model. No person checked the card. What was done, and what was found:
- The four saved texts were read as follows: H.R. 8170 and S. 4281 from their HTML pages; the substitute with its printed line numbers off; section 10323 cut from the last of the three places where "sec. 10323." stands in the joined House text (19,950 characters). Each of the 32 cells was tested with its own pattern, separate from the patterns of this folder: 0 differ from the card as it then stood.
- Each row of a listed tool was tested inside each text's own "includes" list only. For every cell drawn hollow, each hit of a wider family of words was printed and read by an AI model.
- Counts in the whole joined House text: "match act" 0 times and the long title 0 times (control: "chip security" 49); "cryogenic etch" 1, "cobalt deposition" 1, "thermocompression" 2, "deep ultraviolet immersion" 1, "75 percent of current" 1. "Extreme" stands in none of the four texts.
- The post was read at its saved page: one post of that id; by Congressman Michael Baumgartner (@RepBaumgartner); not a reply and not a repost; no media; it quotes a post by a reporter; created Dec. 8, 2026, 6:51 PM Central (7:51 PM Eastern). Five quoted passages of the short claim and the medium text were each found in the post or in section 10323.
- Read at the source besides: the sponsor lines of H.R. 8170 and S. 4281 and the opening of the substitute ("offered by Mr. Baumgartner of Washington"); the bill status of H.R. 8170 for 2026-04-22; the one saved amendment to the substitute that has a text layer, read whole.
- Controls: words all four texts share were found in all four; a planted clause was found in none; a planted quotation was not found in the post.
- That read found that the substitute lists, by export control number and without the name, the class section 10323 defines its immersion machines by. So the substitute's cell of row R1, drawn hollow before, now prints "by number" with the small line "3B993.f.1, no name" (cell R1-C; facts F-excl-C, F-def-D, F-noname-C), and its sub-label says so. Row R5's label now says "advanced", as the list does; the substitute is dated by the committee's markup, April 22, 2026 (facts H-C3, H-C4), and LIMITS.md gives both dates. One sentence of the short claim and four of each medium text changed the same way, and in each medium text the sentence on the name and the one on the mechanism changed places, the same facts in the other order (`record/texts/texts.tsv`). No other cell, mark or number changed.
- The scripts of this second read are not in this folder; the counts above are as they were reported when it was made. The words of the new cell and facts are found again by this folder's own step 4.

