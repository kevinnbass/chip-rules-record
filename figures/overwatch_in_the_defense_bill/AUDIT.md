# What was checked: Jim Banks's AI Overwatch Act, text by text

Every check here was made by script, or by an AI model reading what a script printed; no person checked the card or its tables.

## Checks you can repeat with the scripts in this folder

The commands are in REPRODUCE.md, in the same order. Each printed what follows when this folder was written.

1. `python3 -I -B build/check_claims.py`

   It printed:

   ```text
   claims: PASS (49 claims)
   ```

2. `python3 -I -B build/reproduce.py --out rebuilt --fonts /usr/share/fonts/opentype/inter`

   It printed:

   ```text
   draw: 73 elements, figure.png 3000 x 3000
   elements.tsv: same bytes
   figure.png: same bytes as the held figure
   cells: 32 (14 filled, 14 hollow, 4 numbers); elements: 73; strings: 39
   check_card: PASS
   claims: PASS (49 claims)
   reproduce: PASS
   ```

3. `python3 -I -B build/check_card.py`

   It printed:

   ```text
   cells: 32 (14 filled, 14 hollow, 4 numbers); elements: 73; strings: 39
   check_card: PASS
   ```

4. `python3 -I -B build/requote.py --sources downloads`

   It printed:

   ```text
   banks-x-20261208: sha256 as recorded
   crec-2026-06-24-sa6451: sha256 as recorded
   crec-2026-07-13-sa6575: sha256 as recorded
   house-ndaa27-20261208: sha256 as recorded
   hr6875-ans-20260121: sha256 as recorded
   s4456-is: sha256 as recorded
   record/cells.tsv: filled 14, hollow 14, number 4 as recorded
   record/facts.tsv: absent 24, found 44, post 2 as recorded
   requote: PASS
   ```

5. `python3 -I -B build/selftest.py --out selftest --sources downloads`

   It printed:

   ```text
   plant 1 caught: a wrong mark in the record: R1-D hollow -> filled (R1-D: no place)
   plant 2 caught: a wrong mark on the card: the element of R6-C filled -> hollow (R6-C: drawn as hollow, record says filled)
   plant 3 caught: his quotation with one word changed (best -> top) in string T03 (T03: quotation not found in its rows: "Includes my Overwatch bill and other export control legislat")
   plant 4 caught: a number changed in claim M19 (15 -> 16 days) (M19: number 16 is in none of its rows)
   plant 5 caught: a number cell changed: R5-D 15 -> 30 (R5-D: value 30 is not the days its words give)
   plant 6 caught: a class string loses the fact of one text: T35 without F-class-R3-B (T35: names a parent, but rests on no fact of R3-B (crec-2026-06-24-sa6451) holding the parent words)
   plant 7 caught: a quotation altered in a cell: R7-D "50 percent" -> "60 percent" (record/cells.tsv R7-D: words not found in scope)
   plant 8 caught: a hollow mark over words the text holds: R6-D terms "testing lab" -> "general license" (record/cells.tsv R6-D: term found in scope: general license)
   plant 9 caught: the parent words cut from the class of row 3 in section 10321 (fact F-class-R3-D) (record/facts.tsv F-class-R3-D: words not found in scope)
   clean copy: every check passes
   selftest: PASS (9 of 9 planted faults caught)
   ```

## What the cells rest on

- 32 cells: 14 filled, 14 hollow, 4 numbers. Every filled or number cell's words were found in its text at the place recorded; every hollow cell's terms were not found in its text and scope, and its control words were (step 4 above).
- 70 facts, found, absent or read from the saved post the same way.
- The cells of S.Amdt. 6451 (column B) were established here from its text in the Congressional Record; the comparison rows name only one of them (C16).
- The texts were read in copies saved from the public addresses of `sources.tsv`; the sha256 of each copy is given there.

## Checks made with the comparison, outside this folder

- The comparison of section 10321 with the earlier texts (`record/comparison_rows.tsv`, of which this folder holds rows C13 to C35 and L2) was checked when it was made by its own script, which printed "VERIFY: PASS".
- All 55 rows C01 to C55 of that comparison were then read a second time with separate code, not the comparison's: each quotation of an earlier text was looked for in the saved text the row names, each quotation of the defense text inside the section the row names, and each absence and each "as written" was tested. Of 163 tests, 156 matched by script; the other 7 were read one by one by an AI model, and all 7 are as the table has them (C18 has no quotation, C30 gives its quotation in two parts, C32's "18" stood at a line start, C34 and C55 are absences across the title). Controls: a planted quotation was not found, and words of another bill were not found in S. 4456.
- The short claim and the medium text (`record/texts/`) were read the same way against section 10321 and the earlier texts. Both were found to rest on those texts, the short claim once one word of it was changed ("covered-chip"); the file here carries the changed word.
- The scripts of this second read are not in this folder; the counts above are as they were reported when it was made.

## A second read of the card, with separate code

The card was then read whole a second time (its picture, `record/cells.tsv`, `claims.tsv`, `LIMITS.md`, `record/strings.tsv` and `record/comparison_rows.tsv`) with separate code, and the hits its searches printed were read by an AI model. No person checked the card. What was done, and what was found:
- Each of the 32 cells was tested with one pattern per provision on the four saved texts (section 10321 cut from its heading to the next, lines joined): 31 came out as drawn by script; the 32nd (row R3, section 10321) was read at the source and is as drawn (its pattern stopped at the dash after "transfer of").
- For every cell drawn hollow, each hit of a wider family of words (terminat, revok, temporar, suspen, third-party, lab, percent, half and more) was printed and read by an AI model: none is the provision in other words.
- The hollow cells of section 10321 hold for the whole posted text, not only the section: in 4,638,156 characters "terminat" stands 502 times and "licens" 182 times, and no license is terminated; "temporary prohibition" 0 times; "testing lab" 0 times ("testing" 188 times).
- Controls: a license requirement was found in all four texts; a planted provision was found in none.
- The sub-line was compared with the whole text of the post, word for word, from the saved copy: posted 6:34 PM Central on December 8, 2026; no media; it quotes another post.
- After this read three strings were changed, and this card carries them: the sub-labels of rows R1, R3 and R4 name the class of firms as the clauses name it ("or the ultimate parent company of which is headquartered in"); the label of row R7 reads "half of shipments to U.S. customers" (the text: "of the total covered integrated circuits shipped to customers for end use in the United States of that covered integrated circuit"); the headline follows the order of the texts. One sentence of the medium text was mended the same way (`record/texts/texts.tsv`).

## The class of firms, checked here

- `build/check_card.py` (its check 8): a string that names a parent rests, for every text where its row is filled, on a fact of that text holding the clause's words with "parent company of which is headquartered in", and on a fact that the clause cut short of those words is not in that text. 7 such clause facts and 7 cut-short negatives are in `record/facts.tsv`; `build/selftest.py` plants a class fact with the parent words cut and a string that loses one of its facts, and both are caught.

