# AGENTS.md

Layout, commands and rules of this repository. The builds use no network. Finding quoted words again in their sources needs the sources themselves, which are not here (each is given as address, date saved and sha256).

## Layout

Each `figures/<slug>/` holds `README.md` (the finding, the figure, what the record shows and what it does not show), `figure.png`, `elements.tsv` (every string drawn, with the rows or facts it rests on), `claims.tsv`, `record/`, `sources.tsv`, `build/`, `REPRODUCE.md`, `AUDIT.md`, `LIMITS.md` and `MANIFEST.sha256`. Its REPRODUCE.md lists every file and what it is for. Two kinds of folder:

- `chipmaking_tools_what_left_america`, `what_the_chip_rules_bought`, `military_ai_which_program`, `chips_for_minerals`, `rare_earths_pentagon_waivers`, `american_mineral_plants_by_place`: the record is `record/rows.tsv` (one row per fact, with the source's own words); `build/check.py` checks the drawn strings and the claims against it; `build/requote.py` finds the words again in downloaded sources.
- `toolmakers_what_they_told_investors`, `tarbell_and_the_time100`, `deepseek_on_huawei`, `ymtc_after_the_listing`, `chip_designers_cut_off_from_huawei`: the record is `record/facts.tsv` and the tables draw.py reads; `build/check_record.py`, `build/check_claims.py` and `build/selftest.py` check them.
- `overwatch_in_the_defense_bill`: the record is `record/cells.tsv` (one line per cell of the card, with the words, the text and the place) and `record/facts.tsv`; `build/check_card.py` and `build/check_claims.py` check them; `build/requote.py` finds every cell's words again in the downloaded texts; `build/selftest.py` plants faults; `build/check_card.py` also checks that a string naming a parent company rests on the clause's own words in every text its row is filled for.
- `chip_security_act_in_the_defense_bill`: the record is `record/cells.tsv` (one line per cell of the card, with the words, the text and the place) and `record/facts.tsv`; `build/check_card.py` and `build/check_claims.py` check them; `build/requote.py` finds every cell's words again in the downloaded texts; `build/selftest.py` plants faults.
- `match_act_in_the_defense_bill`: the record is `record/cells.tsv` (one line per cell of the card, with the words, the text and the place) and `record/facts.tsv`; `build/check_card.py` and `build/check_claims.py` check them; `build/requote.py` finds every cell's words again in the downloaded texts; `build/selftest.py` plants faults.
- `three_chip_acts_in_the_defense_bill`: the record is `record/cells.tsv` (one line per cell of the card), `record/facts.tsv` and `record/namings_three_acts.tsv` (the lobbying reports); `build/check_card.py` and `build/check_claims.py` check them; `build/requote.py` finds every cell's words again in the downloaded sources; `build/selftest.py` plants faults.
- `one_pledged_share_in_anthropics_filings`: the record is `record/cells.tsv` (one line per station cell and per number of the card) and `record/facts.tsv`; `passages/` holds each quoted passage with the lines around it; `build/check_card.py` and `build/check_claims.py` check them; `build/requote.py` finds every cell's and fact's words again in the downloaded sources; `build/selftest.py` plants faults.
- `who_holds_the_votes_at_anthropic_beside_the_shares`, `anthropic_holders_votes_beside_shares`, `what_coxon_said_of_the_vote_and_the_prospectus_on_class_e`: the record is `record/facts.tsv` and `record/strings.tsv` (the first also `record/blocks.tsv`, the second `record/ownership_rows.tsv` and `record/ownership_notes.tsv`); `build/check_figure.py` and `build/check_claims.py` check them; `build/requote.py` finds the quoted words again in the downloaded sources; `build/selftest.py` plants faults. These three folders have no AUDIT.md; the first holds a second view of the same figure, `figure_b.png`, with `elements_b.tsv`.

`claims_checked/<nn_slug>/` holds README.md (the claim, verdict, record's words and sources), claims.tsv (every sentence and what it rests on), sources.tsv, card.png and card_elements.tsv (every string drawn on the card, with the claims.tsv row or source it rests on). `claims_checked/cards_build/` draws the seven cards from one table and checks them (`cards_build/REPRODUCE.md`). Each quotation is found again in the saved source named in sources.tsv. 11_explicitly_states also holds its card, card_elements.tsv and build/, which draws the card from the court document's own page.

`references/<slug>/` holds a posted text that has no figure: POST.txt (the text) and POST.meta.tsv; references.tsv (one row per sentence: its kind, the page it rests on, the place and the page's words); sources.tsv; `passages/` (the words around each reference); `build/requote.py` finds every quotation again, in `passages/` or in downloaded sources; `build/selftest.py` plants faults; LIMITS.md says first what cuts against the text. Where a sentence rests on figures, `tables/` holds them and `build/requote.py` checks the sentence against them.

`safe-ai-act/<slug>/` holds a card that sets a bill's text beside another document: `card.png`, `record/quotations.tsv` (every quotation, date and name, one row each), `elements.tsv` (every string drawn, with its record row), `claims.tsv`, `sources.tsv`, `build/` (`check_card.py`, `check_claims.py`, `find_in_page.py`, `reproduce.py`, `manifest.py`), REPRODUCE.md, AUDIT.md, LIMITS.md and MANIFEST.sha256.

## The commands

Each figure's REPRODUCE.md gives its commands in order, with what each prints; the top REPRODUCE.md gives the rebuild of every figure.

## Trace one number end to end: the $734M of the chipmaking tools figure

1. `figures/chipmaking_tools_what_left_america/elements.tsv` element `E08` draws "$734M · Was $1.944B in 2025" and names row `R01`.
2. `record/rows.tsv` row `R01`: value "$734 million", source `census-exdb-202609`.
3. `record/cells.tsv`: the 232 cells of series `census_exports_8486_china`, each keyed by the line of the Census file it was read from; `record/derived.tsv` gives for that series: series=census_exports_8486_china unit=USD total_2025=1944454497 total_2026=734036964 change_percent=-62.2. `build/derive.py` recomputes them and fails if a row states another change.
4. `sources.tsv` row `census-exdb-202609`: https://www.census.gov/trade/downloads/2026/Merch/ex_m/EXDB2609.ZIP, saved 2026-12-04 23:34:58 UTC.

## Never

- Type a number into a figure, a table or a document: every number drawn rests on a record row or fact, and the checks find it there.
- Change a record row by hand without rebuilding: the rebuild compares every table with the one held and fails on any change.
- Loosen a check, take out a planted fault, or raise the pixel tolerance to make a build pass. A check that fails is a finding.
- State a cause the record's own words do not give, or add job figures of different labels together.
