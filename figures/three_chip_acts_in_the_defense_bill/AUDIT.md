# What was checked: Three chip bills, one defense bill

Every check here was made by script, or by an AI model reading what a script printed; no person checked the card or its tables.

## Checks you can repeat with the scripts in this folder

The commands are in REPRODUCE.md, in the same order. Each printed what follows when this folder was written.

1. `python3 -I -B build/check_claims.py`

   It printed:

   ```text
   claims: PASS (63 claims)
   ```

2. `python3 -I -B build/reproduce.py --out rebuilt --fonts /usr/share/fonts/opentype/inter`

   It printed:

   ```text
   draw: 58 elements, figure.png 3000 x 3000
   elements.tsv: same bytes
   figure.png: same bytes as the held figure
   cells: 18 (6 filled, 6 bill numbers, 3 section numbers, 3 quotations); elements: 58; strings: 40
   check_card: PASS
   claims: PASS (63 claims)
   reproduce: PASS
   ```

3. `python3 -I -B build/check_card.py`

   It printed:

   ```text
   cells: 18 (6 filled, 6 bill numbers, 3 section numbers, 3 quotations); elements: 58; strings: 40
   check_card: PASS
   ```

4. `python3 -I -B build/requote.py --sources downloads`

   It printed:

   ```text
   record/namings_three_acts.tsv: 43 rows, as in the published table
   amodei-essay: sha256 as recorded
   axios-iti: sha256 as recorded
   banks-x-20261208: sha256 as recorded
   baumgartner-x-20261208: sha256 as recorded
   crec-2026-07-13-sa6575: sha256 as recorded
   house-ndaa27-20261208: sha256 as recorded
   hr3447-ih: sha256 as recorded
   hr6875-ans-20260121: sha256 as recorded
   hr6875-ih: sha256 as recorded
   hr8170-ih: sha256 as recorded
   huizenga-x-20261209: sha256 as recorded
   ld2-anthropic-2026q2: sha256 as recorded
   ld2-anthropic-2026q3: sha256 as recorded
   ld2-aquia-2026q3: sha256 as recorded
   ld2-fierce-2026q3: sha256 as recorded
   mb1-namings: sha256 as recorded
   s1705-is: sha256 as recorded
   s4281-is: sha256 as recorded
   s4456-is: sha256 as recorded
   yahoo-axios-iti: sha256 as recorded
   record/cells.tsv: filled 6, numbers 6, quote 3, section 3 as recorded
   record/facts.tsv: absent 16, author 3, count 3, found 49, names 9, pages 1, post 2, post_absent 3 as recorded
   requote: PASS
   ```

5. `python3 -I -B build/selftest.py --out selftest --sources downloads`

   It printed:

   ```text
   plant 1 caught: a wrong mark in the record: R2-C filled -> hollow (R2-C: mark hollow)
   plant 2 caught: a wrong mark on the card: the element of R1-B filled -> hollow (R1-B: drawn as hollow, record says filled)
   plant 3 caught: a quotation with one word changed (urge -> order) in the sub-line (subline: drawn "Dario Amodei, November 2026: "I urge Congress to pass the bipartisan MATCH, AI OVERWATCH, and Chip Security acts as part of the National Defense Authorization Act, which would strengthen chip and semiconductor equipment controls."", strings.tsv has "Dario Amodei, November 2026: "I order Congress to pass the bipartisan MATCH, AI OVERWATCH, and Chip Security acts as part of the National Defense Authorization Act, which would strengthen chip and semiconductor equipment controls."" (subline))
   plant 4 caught: a section number changed: R5-A 10321 -> 10322 (R5-A: number 10322 is in none of its words)
   plant 5 caught: a quotation with one word changed (package -> parcel) in cell R6-B (R6-B: quotation not found in its words: "included in the export control parcel in the NDAA")
   plant 6 caught: a bill number changed: R3-B S. 1705 -> S. 1706 (R3-B: says S. 1706 (2026, Q2 and Q3), the table of namings gives {'S. 1705': 'Q2 and Q3'})
   plant 7 caught: two numbers under one run of quarters: R4-A without its quarters by number (R4-A: says H.R. 6875, S. 4456 (2026), the table of namings gives {'H.R. 6875': 'Q1 to Q3', 'S. 4456': 'Q2 and Q3'})
   plant 8 caught: a quarter too many: R3-C S. 4281 Q3 -> Q2 and Q3 (R3-C: says H.R. 8170: Q2 and Q3; S. 4281: Q2 and Q3 (2026), the table of namings gives {'H.R. 8170': 'Q2 and Q3', 'S. 4281': 'Q3'})
   plant 9 caught: dots put inside the quotation of cell R6-C (R6-C: dots inside the quotation "is in ... National Defense Authorization Act bill")
   plant 10 caught: a quotation with one word changed in the long post (bipartisan -> partisan) (L09: quotation not found in its rows: "I urge Congress to pass the partisan MATCH, AI OVERWATCH, an")
   plant 11 caught: a count changed: J-6875 5 -> 6 (record/facts.tsv J-6875: the words stand 5 times, not 6)
   plant 12 caught: a quotation altered in a cell: R1-B "urge" -> "beg" (record/cells.tsv R1-B: words not found in scope)
   plant 13 caught: a name said absent that the text holds: H-noname-A terms -> "Chip Security Act" (record/facts.tsv H-noname-A: term found in scope: Chip Security Act)
   clean copy: every check passes
   selftest: PASS (13 of 13 planted faults caught)
   ```

## What the cells rest on

- 18 cells: 6 filled, 6 bill numbers, 3 section numbers, 3 quotations. Each cell's words were found in its source at the place recorded; the bill numbers of rows R3 and R4 were counted, number by number and quarter by quarter, from the 43 rows of `record/namings_three_acts.tsv`, Anthropic's own reports apart from outside firms' (step 4 above).
- 86 facts, found, absent or read from the saved post the same way.
- A negative on the House text ("the name is not in it") counts only on its folded text (words broken across lines joined), and only with control words that run across a line break; `build/requote.py` refuses a control that does not.
- The sources were read in copies saved from the public addresses of `sources.tsv`; the sha256 of each copy is given there. The posts on X were read through the FxTwitter API.
- The table of lobbying reports (`mb1-namings`) was taken as published. Four of the filings it counts, the ones in `sources.tsv`, were also read here as filed.

## A second read of the card and its texts, with separate code

The card, the short claim and the long text were also read a second time with separate code, and what it printed was read by an AI model. No person checked the card. What was done, and what was found:
- The bill numbers of rows R3 and R4 were counted from the published table (`mb1-namings`), number by number and quarter by quarter. Four of the six cells came out as they were then drawn; in the other two, two numbers stood under one run of quarters that did not hold for both.
- The short titles and the sponsor lines of the six bills were read, and the names of the acts were searched for in the whole House text, words broken across lines joined: "overwatch" and "match act" 0 times, "chip security act" 4 times (control: "chip security" 49 times). Section 10321 was compared with each earlier text of the AI OVERWATCH Act; `LIMITS.md` gives the counts.
- After that the card was changed, and this card carries the changes: the headline says "A version of each", where it said that all three are in the text; cells R3-C and R4-A give each number its own quarters; the quotations of cells R6-B and R6-C are words that run together in each post; a line under the label of row R1 gives the bills the essay links.
- This card was then compared with the card before those changes. In `elements.tsv`, by id, 35 elements are equal in every field, 7 differ in their text and 15 in their box only, 1 is new and none is gone. Pixel by pixel, 450,389 of 9,000,000 differ, in nine bands, each at a changed place (control: a picture against itself, none). The six cells of rows R3 and R4 were counted again, and each is as drawn.
- The statements were compared with the texts: each of the 56 sentences of the short claim and the long text stands in a row of `claims.tsv`. The 24 files the manifest then listed matched it in sha256 and size.
- Two sentences of the long text were changed after that read, which covered them as they stood before: "And a version of each is in the House's text." (it said "in it") and "By then, Axios reported, all three were already in the Senate managers' package for the defense bill." (it named a draft of the bill; one line of `LIMITS.md` and the note of fact AX-package follow). Their new words were checked by the scripts of this folder.
- What that read did not cover, and what rests on the scripts of this folder alone: the essay's sentence and the three links it carries; the words of the three sponsors' posts (the two shorter quotations of row R6 were proposed from this folder's own table of the posts); the number of pages of the House text and the evening it was posted; that the defense bill stands on the same line of the outside firm's report as the three acts; that none of the three sponsors' posts names Anthropic. It took the table of lobbying reports as published, and read the later version of the Axios story, not the first.
- The scripts of that read are not in this folder; the counts above are as they were reported when it was made.

## What was not done

- No person checked the card, its tables, the short claim or the long text.

