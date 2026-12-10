# What was checked: One pledged share, in Anthropic's own filings

Every check here was made by script, or by an AI model reading what a script printed; no person checked the card or its tables.

## How each read was made

- Each source is a copy saved from the public address in `sources.tsv` (all on sec.gov), whose sha256 is given there. The pages were read as served, as HTML: script and style dropped, tags removed, entities decoded (`build/fold.py`). No page was read through OCR, a summary or another site's copy.
- A quotation was taken from the page itself and is found again there by `build/requote.py`, at the line recorded, inside the section recorded as its scope (for example from "(s) Eligible Non-Profit Organization means" to "(t)" of the Donation Matching Plan).
- Who holds each decision was read from the definitions of the documents themselves: the plan's section 2(a) for "Administrator" and 2(h) for "Committee"; the proxy agreements' own definition of "Proxyholder"; the plan's sections 2(s), 7(a), 7(c), 9 and 2(dd) for who approves, who directs and who selects.
- That the plan sets no proxy condition rests on a search of its whole text for the words "proxy", "proxyholder" and "irrevocable", none found, with control words found on the same page (fact L-noproxy).
- That no filing names a recipient beyond the two funds rests on a search of each of the four documents for names that end in Fund, Foundation, Trust, Charitable, Charity, Institute, Center, Centre, Philanthropy, Giving, Society or Initiative (facts Z-prospectus, Z-plan, Z-daffy, Z-dechomai): the plan names none, each proxy agreement only its own fund, and among the names the prospectus prints the only funds named as receiving donations of shares are Daffy Charitable Fund and Dechomai Asset Trust. The search finds names in that form only; a recipient named otherwise would not be found by it.
- The three numbers were read from the prospectus with the sentence each stands in, and are found again in those sentences. The number of shares under the voting proxies was read from the prospectus's table of beneficial owners (its row "Shares subject to voting proxies", its note (2) and its mark for less than 1%), each part found again on the page.
- The four draft registration statements were read the same way, each whole: the date on its cover, its sentence on who may receive, and a search for "501(c)(4)" (none found; control: that sentence, found on the same page). The same search was made in the prospectus.

## Checks you can repeat with the scripts in this folder

The commands are in REPRODUCE.md, in the same order. Each printed what follows when this folder was written.

1. `python3 -I -B build/check_claims.py`

   It printed:

   ```text
   claims: PASS (88 claims)
   ```

2. `python3 -I -B build/reproduce.py --out rebuilt --fonts /usr/share/fonts/opentype/inter`

   It printed:

   ```text
   draw: 67 elements, figure.png 3000 x 3000; stations and numbers 76% of the height; foot ends at 2948
   elements.tsv: same bytes
   figure.png: same bytes as the held figure
   cells: 11 (7 filled, 1 hollow, 3 numbers); elements: 67; strings: 32; stacked pairs with a clear row: 46
   check_card: PASS
   claims: PASS (88 claims)
   reproduce: PASS
   ```

3. `python3 -I -B build/check_card.py`

   It printed:

   ```text
   cells: 11 (7 filled, 1 hollow, 3 numbers); elements: 67; strings: 32; stacked pairs with a clear row: 46
   check_card: PASS
   ```

4. `python3 -I -B build/requote.py --sources downloads`

   It printed:

   ```text
   drs-20260601: sha256 as recorded
   drsa-20260710: sha256 as recorded
   drsa-20260810: sha256 as recorded
   drsa-20260903: sha256 as recorded
   plan-ex107: sha256 as recorded
   prospectus: sha256 as recorded
   proxy-daffy: sha256 as recorded
   proxy-dechomai: sha256 as recorded
   s1-index: sha256 as recorded
   record/cells.tsv: filled 7, hollow 1, number 3 as recorded
   record/facts.tsv: absent 6, found 98, nameset 4 as recorded
   requote: PASS
   ```

5. `python3 -I -B build/selftest.py --out selftest --sources downloads`

   It printed:

   ```text
   plant 1 caught: a mark changed in the record: S3A filled -> hollow (S3A: drawn as filled, record says hollow)
   plant 2 caught: a wrong word drawn on the card: S2-what "may receive" -> "must receive" (S2-what: drawn "which funds and nonprofits must receive a donated share", strings.tsv has "which funds and nonprofits may receive a donated share")
   plant 3 caught: a quotation altered in the record: S4 "sole right" -> "full right" (S4: quotation drawn "the Proxyholder shall have the sole right to vote the Shares", cells.tsv has "the Proxyholder shall have the full right to vote the Shares")
   plant 4 caught: a station out of order: station 2 drawn below station 4 (stations out of order top to bottom: 1 3 4 5 6 2)
   plant 5 caught: a number the card prints changed: N2 553,441,297 -> 553,441,298 (N2: number drawn 553,441,297, cells.tsv has 553,441,298)
   plant 6 caught: a refused word in a string: S4-who "THE CEO holds the vote" -> "THE CEO controls the vote" (S4-who: drawn "THE CEO holds the vote", strings.tsv has "THE CEO controls the vote")
   plant 7 caught: a section changed: S5 sec. 2(gg) -> sec. 2(ff) (S5: section drawn Donation Matching Plan, sec. 2(gg), cells.tsv has Donation Matching Plan, sec. 2(ff))
   plant 8 caught: a quotation altered in the long text: L24 "sole right" -> "full right" (L24: quotation not found in its rows: "the Proxyholder shall have the full right to vote the Shares")
   plant 9 caught: a number changed in the long text: L47 553,441,297 -> 553,441,298 (L47: number 553441298 is in none of its rows)
   plant 10 caught: a quotation set too small to read: S3A-quote 39 px -> 34 px (S3A-quote: a line of 40.8 px, under 46 px)
   plant 11 caught: a claim resting on a row that does not exist: C02 S4 -> S9 (C02: rests on S9, which is in no table)
   plant 12 caught: a quotation altered against its source: S2 "approved by the Administrator" -> "approved by the Company" (record/cells.tsv S2: words not found in scope)
   plant 13 caught: an absence that the source contradicts: L-noproxy term "irrevocable" -> "Matching Donation" (record/facts.tsv L-noproxy: term found: Matching Donation)
   plant 14 caught: a name added to a set of names: Z-daffy + "Example Foundation" (record/facts.tsv Z-daffy: names found differ from those recorded)
   plant 15 caught: a number changed against its source: N1 $2.1 billion -> $2.2 billion (record/cells.tsv N1: number $2.2 billion not in its words)
   clean copy: every check passes
   selftest: PASS (15 of 15 planted faults caught)
   ```

## What the cells rest on

- 11 cells: 7 filled, 1 hollow, 3 numbers. Each cell's words were found in its source at the place recorded (step 4 above).
- 108 facts: 98 found, 6 absent, 4 sets of names, read the same way.
- The hollow cell (S6B) has no words of its own: it rests on the four sets of names above.
- 39 facts are cited by no string of the card and no row of `claims.tsv`; they hold the rest of what the filings say on the same points (dates, signers, the terms of the proxies, the limits of the plan) and are cited by LIMITS.md or kept for a reader: D-115, D-280g, D-date, D-excluded, D-ipo, D-master, D-signer, D-term, H-115, H-c3, H-date, H-ipo, H-master, H-signer, H-term, L-10c, L-10c-cancel, L-11b, L-2m, L-2pp, L-7aii-cash, L-cofounders, L-common, L-effective, L-noproxy, P-accrued, P-adopted, P-amodei, P-classF, P-cofounders, P-cofounders-out, P-e-noconsid, P-e-redeem, P-e-six, P-may2024, P-noecon, P-pbf, P-tender, P-tender-total.

## What was not done

- No person checked the card, its tables, the short claim or the long text.
- No grant list, tax return or later filing of either fund was read for this card: whether any share reached any recipient is not shown here.

