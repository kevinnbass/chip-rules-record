# AGENTS.md

Layout, commands and rules of this repository. The builds use no network. Finding quoted words again in their sources needs the sources themselves, which are not here (each is given as address, date saved and sha256).

## Layout

Each `figures/<slug>/` holds `figure.png`, `elements.tsv` (every string drawn, with the rows or facts it rests on), `claims.tsv`, `record/`, `sources.tsv`, `build/`, `REPRODUCE.md`, `AUDIT.md`, `LIMITS.md` and `MANIFEST.sha256`. Its REPRODUCE.md lists every file and what it is for. Two kinds of folder:

- `chipmaking_tools_what_left_america`, `what_the_chip_rules_bought`, `military_ai_which_program`, `chips_for_minerals`, `rare_earths_pentagon_waivers`, `american_mineral_plants_by_place`: the record is `record/rows.tsv` (one row per fact, with the source's own words); `build/check.py` checks the drawn strings and the claims against it; `build/requote.py` finds the words again in downloaded sources.
- `toolmakers_what_they_told_investors`, `tarbell_and_the_time100`, `deepseek_on_huawei`, `ymtc_after_the_listing`, `chip_designers_cut_off_from_huawei`: the record is `record/facts.tsv` and the tables draw.py reads; `build/check_record.py`, `build/check_claims.py` and `build/selftest.py` check them.

`claims_checked/<nn_slug>/` holds README.md (the claim, verdict, record's words and sources), claims.tsv (every sentence and what it rests on) and sources.tsv. No build: each quotation is found again in the saved source named in sources.tsv.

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
