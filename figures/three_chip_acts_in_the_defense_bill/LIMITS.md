# Limits: Three chip bills, one defense bill

## First: what the card does not show

- A lobbying report names a bill; it states no position on it. The card says "names it; states no position", and nothing here says what any report was filed to argue.
- Support is not authorship. Mr. Amodei urged Congress to pass the three; Axios reported that Anthropic supports them. No source here shows that Anthropic wrote, shaped or obtained any of them, or why any member of Congress acted.
- Others support the same bills. Axios names Heritage Action and American Compass as supporters (fact AX-backers). The card counts no one else.
- Axios reported on September 8, 2026, before the essay, that the three were by then in the Senate managers' package for the defense bill, after technical help from the White House (fact AX-package).
- "A version of each": none of the three stands in the posted text as it was first introduced (facts V-10321, V-6875, V-4456; W-3447, W-1705, W-subA; H-tools, W-8170, W-4281). It is stricter in places and looser in others. Three entries of this repository set each act's texts side by side: `figures/overwatch_in_the_defense_bill/`, `figures/chip_security_act_in_the_defense_bill/` (the posted text has the form of the 2026 substitute) and `figures/match_act_in_the_defense_bill/` (the list and the test are changed).
- Column A, the AI OVERWATCH Act: what the posted text carries is the Senate license section in its July form (Senator Banks's amendment of July 13, 2026, S.Amdt. 6575). The bill the essay links, and the one Anthropic's own reports name, is the House bill, H.R. 6875, and its power for Congress to block a license is not in the posted text. In H.R. 6875 as introduced, and in the substitute Mr. Mast offered for it, a license may not be issued if Congress, within 30 days of the certification, "enacts a joint resolution prohibiting the proposed export, reexport, or in-country transfer" (facts J-6875-words, J-sub-words).
  - The words "joint resolution" stand 5 times in H.R. 6875 as introduced and 7 times in the substitute; 0 times in section 10321, in the whole of title CIII, in S. 4456 and in the July amendment (facts J-6875, J-sub, J-10321, J-CIII, J-4456, J-6575: counted by `build/requote.py`). The search finds the same words 5 times in other titles of the posted text (fact J-whole).
  - A second count, made with separate code, gives the same numbers, and 0 for Senator Banks's June amendment (S.Amdt. 6451). It also took section 10321's 1,745 runs of eight words and looked for each in the earlier texts: 58.2 percent stand in the July amendment, 44.4 in the June amendment, 42.2 in S. 4456, 42.2 in the House substitute and 29.5 in H.R. 6875 as introduced (control, another section, 10323: 2.8). The script of that count is not in this folder.
- The card shows one text, the House text as posted Dec. 8, 2026, a bill as introduced; it says nothing of what comes after.
- What the three would do to any company's business is not shown.

## Row by row

- R1: Mr. Amodei's sentence names "acts", not bill numbers. Its links go to three House bills: H.R. 6875, H.R. 3447 and H.R. 8170 (facts F-link-A, F-link-B, F-link-C). The essay is on his own site; its page prints "November 2026". Senator Banks's bill of the same name as H.R. 6875 is S. 4456.
- R2: this rests on Axios alone, which gives no source for the sentence. The story has a first version and a later one that adds the trade group's statement; both are in `sources.tsv`. The group is the Information Technology Industry Council; its spokesperson gave its members' position on the three bills as Anthropic's reason for leaving (fact Y-group).
- R3 and R4: the numbers are the bills named in lobbying reports filed for Anthropic, from a published table that runs through the third quarter of 2026. Anthropic's own reports and those of outside firms are two rows. Where the two numbers of a cell stand in different quarters, each is printed with its own: Anthropic's own reports name S. 4281 in the third quarter only, and outside firms' reports name S. 4456 in the second and third only. In that table Anthropic's own reports name H.R. 6875, not S. 4456; they name S. 1705, not H.R. 3447. Every filing id is in `record/namings_three_acts.tsv`.
- R5: the Chip Security Act's name is in the posted text (Subtitle A, sections 10301 to 10306). The names of the other two are not; section 10321 shares its words with S. 4456 and section 10323 with H.R. 8170 (facts H-same-A, B-same-A, H-same-C, B-same-C), and their sponsors say the bills are in (row R6).
- R6: each quotation is words that run together in the post; `record/cells.tsv` holds more of them. None of the three posts names Anthropic or Mr. Amodei (facts P-none-A to P-none-C); other posts of the three were not searched.

## What the tables show

Counted by script from the files of this folder when this file was written.

- `record/cells.tsv`: 18 cells (6 filled, 6 bill numbers, 3 section numbers, 3 quotations).
- `record/facts.tsv`: 86 facts.
- `record/namings_three_acts.tsv`: 43 rows, from 8 filings.
- `record/strings.tsv`: 40 strings printed on the card.
- `elements.tsv`: 58 strings and marks drawn.
- `claims.tsv`: 63 statements of the card, the short claim and the long text.
- `sources.tsv`: 20 sources.

## Printed on the card, word for word

- "The House text as posted Dec. 8, 2026: a bill as introduced."
- "Made by scripts and AI models; not checked by a person."
