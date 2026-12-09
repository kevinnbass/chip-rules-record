# What was checked: The Chip Security Act, text by text

Every check here was made by script; no person checked the card or its tables.

## Checks you can repeat with the scripts in this folder

The commands are in REPRODUCE.md, in the same order. Each printed what follows when this folder was written.

1. `python3 -I -B build/check_claims.py`

   It printed:

   ```text
   claims: PASS (134 claims)
   ```

2. `python3 -I -B build/reproduce.py --out rebuilt --fonts /usr/share/fonts/opentype/inter`

   It printed:

   ```text
   draw: 70 elements, figure.png 3000 x 3000
   elements.tsv: same bytes
   figure.png: same bytes as the held figure
   cells: 28 (12 filled, 8 hollow, 8 numbers); elements: 70; strings: 40
   check_card: PASS
   claims: PASS (134 claims)
   reproduce: PASS
   ```

3. `python3 -I -B build/check_card.py`

   It printed:

   ```text
   cells: 28 (12 filled, 8 hollow, 8 numbers); elements: 70; strings: 40
   check_card: PASS
   ```

4. `python3 -I -B build/requote.py --sources downloads`

   It printed:

   ```text
   foster-x-20261208: sha256 as recorded
   house-ndaa27-20261208: sha256 as recorded
   hr3447-ans-20260326: sha256 as recorded
   hr3447-billstatus: sha256 as recorded
   hr3447-ih: sha256 as recorded
   huizenga-x-20261209: sha256 as recorded
   s1705-is: sha256 as recorded
   record/cells.tsv: filled 12, hollow 8, number 8 as recorded
   record/facts.tsv: absent 17, found 63, post 3 as recorded
   requote: PASS
   ```

5. `python3 -I -B build/selftest.py --out selftest --sources downloads`

   It printed:

   ```text
   plant 1 caught: a wrong mark in the record: R1-D hollow -> filled (R1-D: no place)
   plant 2 caught: a wrong mark on the card: the element of R2-C filled -> hollow (R2-C: drawn as hollow, record says filled)
   plant 3 caught: his quotation with one word changed (require -> allow) in string T03 (T03: quotation not found in its rows: "I am proud to see the Chip Security Act, my legislation to a")
   plant 4 caught: a number changed in a claim (180 -> 190 days) (A02: number 190 is in none of its rows)
   plant 5 caught: a value changed: R4-D 1 year -> 180 days (R4-D: value 180 days is not what its words give)
   plant 6 caught: a value changed: R5-D may -> shall (R5-D: value shall is not what its words give)
   plant 7 caught: a quotation altered in a cell: R6-D "any requirements" -> "all requirements" (record/cells.tsv R6-D: words not found in scope)
   plant 8 caught: a hollow mark over words the text holds: R1-D terms "implement location verification" -> "reliable verification" (record/cells.tsv R1-D: term found in scope: reliable verification)
   clean copy: every check passes
   selftest: PASS (8 of 8 planted faults caught)
   ```

## What the cells rest on

- 28 cells: 12 filled, 8 hollow, 8 values. Every filled or number cell's words were found in its text at the place recorded; every hollow cell's terms were not found in its text and scope, and its control words were (step 4 above).
- 83 facts, found, absent or read from the saved post the same way.
- The cells of H.R. 3447 and of the substitute (columns B and C) were established here from their texts; the comparison rows name only one of them (C12).
- The control of every hollow cell runs over a line break in its text, so a search that missed words broken across lines would miss it too and the check would fail.
- The substitute is a PDF: the file names, dates and page numbers at the head and foot of its pages are dropped before the search, so that words running from one page to the next are found.
- The texts were read in copies saved from the public addresses of `sources.tsv`; the sha256 of each copy is given there.

## Checks made with the comparison, outside this folder

- The comparison of the posted text with the earlier bills (of which `record/comparison_rows.tsv` holds rows C01 to C12 and L1) was checked when it was made by its own script, which printed "VERIFY: PASS".
- All 55 rows C01 to C55 of that comparison were then read a second time with separate code, not the comparison's: of 163 tests, 156 matched by script; the other 7 were read one by one by an AI model, and all 7 are as the table has them.
- The scripts of this second read are not in this folder; the counts above are as they were reported when it was made.

## A second read of the card, with separate code

The card was then read whole a second time (its picture, `record/cells.tsv`, the post texts of `record/texts/` and their claims) with separate code, and the hits its searches printed were read by an AI model. No person checked the card. What was done, and what was found:
- The four saved texts were read as follows: the substitute with its printed line numbers off; Subtitle A cut from the last heading of section 10301. Each of the 28 cells was tested with its own pattern, separate from the patterns of this folder: 0 differ from the card.
- For every cell drawn hollow, each hit of a wider family of words (location verification, outfitted, ping, audit, attestation, hardware, construed, waiv, exempt) was printed and read by an AI model: none is the provision in other words.
- Counts: "location verification" stands 2 times in each of the four texts, and 2 times in the whole posted bill; "implement location verification" 1, 1, 0 and 0 times (S. 1705, H.R. 3447, the substitute, Subtitle A), and 0 times in the whole posted bill; "waive" 0, 0, 4 and 4 times.
- Controls: the opening words of the requirement were found in all four texts; a planted clause was found in none.
- Read at the source besides: the sponsor line of H.R. 3447 ("Mr. Huizenga (for himself, Mr. Foster, Mr. Moolenaar, Mr. Krishnamoorthi, Mr. Crawford, Mr. Lieu, Mr. LaHood, and Mr. Gottheimer)"); the opening of the substitute ("offered by Mr. Huizenga of Michigan"); the bill status line of H.R. 3447, "Ordered to be Reported in the Nature of a Substitute by the Yeas and Nays: 42 - 0." (2026-03-26); the section numbers the post texts name (the list of kinds in section 10303; the requirement, the "may" and the waiver in section 10306).
- After this read the card took one addition and two strings, and this card carries them: under the two hollow marks of row R1, a note of what those two texts require in that place ("instead: a mechanism to verify it was not diverted"; facts F-req-C, F-req-D, F-outfit-C, F-outfit-D); the headline names the substitute ("His 2026 substitute did not. The defense bill follows the substitute."); the foot says what the House file's first page reads. One post text was changed the same way (`record/texts/texts.tsv`).
- The same counts are made again by this folder's scripts where its facts name them: "geolocation" is in none of the four texts (facts F-geoword-A to -D); "to be secured by a chip security mechanism" is in neither 2025 text (F-req-A, F-req-B) and "outfitted with chip security mechanisms" in neither later text (F-outfit-C, F-outfit-D), each with a control found in the same text.

