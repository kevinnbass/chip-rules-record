# Reproduce

Each figure rebuilds from its own folder alone. The full directions for each, with what it needs installed, are in `figures/<slug>/REPRODUCE.md`. In short, from the top of this repository, with `python3` an environment holding the libraries of each `figures/<slug>/build/requirements.txt`:

## Chipmaking tools: what left America

```sh
(cd figures/chipmaking_tools_what_left_america && python3 -I -B build/reproduce.py --out rebuilt)
```

Its last line:

```text
reproduce: PASS (4 of 4 files identical to the byte)
```

## What the chip rules bought

```sh
(cd figures/what_the_chip_rules_bought && python3 -I -B build/reproduce.py --out rebuilt)
```

Its last line:

```text
reproduce: PASS (3 of 3 files identical to the byte)
```

## Military AI: which program did the chip rules slow?

```sh
(cd figures/military_ai_which_program && python3 -I -B build/reproduce.py --out rebuilt)
```

Its last line:

```text
reproduce: PASS (3 of 3 files identical to the byte)
```

## Chips for minerals

```sh
(cd figures/chips_for_minerals && python3 -I -B build/reproduce.py --out rebuilt)
```

Its last line:

```text
reproduce: PASS (3 of 3 files identical to the byte)
```

## Rare earths and the Pentagon's waivers

```sh
(cd figures/rare_earths_pentagon_waivers && python3 -I -B build/reproduce.py --out rebuilt)
```

Its last line:

```text
reproduce: PASS (3 of 3 files identical to the byte)
```

## American mineral plants, place by place

```sh
(cd figures/american_mineral_plants_by_place && python3 -I -B build/reproduce.py --out rebuilt)
```

Its last line:

```text
reproduce: PASS (3 of 3 files identical to the byte)
```

## The toolmakers: what they told investors

```sh
(cd figures/toolmakers_what_they_told_investors && python3 -I -B build/reproduce.py --out rebuilt --fonts /usr/share/fonts/opentype/inter)
```

Its last line:

```text
reproduce: PASS
```

## Tarbell and the TIME100 AI

```sh
(cd figures/tarbell_and_the_time100 && python3 -I -B build/reproduce.py --out rebuilt --browser /usr/bin/google-chrome)
```

Its last line:

```text
reproduce: PASS
```

## DeepSeek on Huawei

```sh
(cd figures/deepseek_on_huawei && python3 -I -B build/reproduce.py --out rebuilt --fonts /usr/share/fonts/truetype/noto)
```

Its last line:

```text
reproduce: PASS
```

## Yangtze Memory after the listing

```sh
(cd figures/ymtc_after_the_listing && python3 -I -B build/reproduce.py --out rebuilt --browser /usr/bin/google-chrome)
```

Its last line:

```text
reproduce: PASS
```

## Chip designers cut off from Huawei

```sh
(cd figures/chip_designers_cut_off_from_huawei && python3 -I -B build/reproduce.py --out rebuilt --fonts /usr/share/fonts/opentype/inter)
```

Its last line:

```text
reproduce: PASS
```

## Jim Banks's AI Overwatch Act, text by text

```sh
(cd figures/overwatch_in_the_defense_bill && python3 -I -B build/reproduce.py --out rebuilt --fonts /usr/share/fonts/opentype/inter)
```

Its last line:

```text
reproduce: PASS
```

## The Chip Security Act, text by text

```sh
(cd figures/chip_security_act_in_the_defense_bill && python3 -I -B build/reproduce.py --out rebuilt --fonts /usr/share/fonts/opentype/inter)
```

Its last line:

```text
reproduce: PASS
```

## The MATCH Act, text by text

```sh
(cd figures/match_act_in_the_defense_bill && python3 -I -B build/reproduce.py --out rebuilt --fonts /usr/share/fonts/opentype/inter)
```

Its last line:

```text
reproduce: PASS
```

## Three chip bills, one defense bill

```sh
(cd figures/three_chip_acts_in_the_defense_bill && python3 -I -B build/reproduce.py --out rebuilt --fonts /usr/share/fonts/opentype/inter)
```

Its last line:

```text
reproduce: PASS
```

## One pledged share, in Anthropic's own filings

```sh
(cd figures/one_pledged_share_in_anthropics_filings && python3 -I -B build/reproduce.py --out rebuilt --fonts /usr/share/fonts/opentype/inter)
```

Its last line:

```text
reproduce: PASS
```

## Who holds the votes at Anthropic, beside who holds the shares

```sh
(cd figures/who_holds_the_votes_at_anthropic_beside_the_shares && python3 -I -B build/reproduce.py --out ../rebuilt_who_holds_the_votes_at_anthropic_beside_the_shares --fonts /usr/share/fonts/opentype/inter)
```

Its last line:

```text
reproduce: PASS
```

## Anthropic's principal and selling stockholders: the votes beside the shares

```sh
(cd figures/anthropic_holders_votes_beside_shares && python3 -I -B build/reproduce.py --out ../rebuilt_anthropic_holders_votes_beside_shares --fonts /usr/share/fonts/opentype/inter)
```

Its last line:

```text
reproduce: PASS
```

## What Jacob Coxon said of the vote, beside the prospectus on Class E stock

```sh
(cd figures/what_coxon_said_of_the_vote_and_the_prospectus_on_class_e && python3 -I -B build/reproduce.py --out ../rebuilt_what_coxon_said_of_the_vote_and_the_prospectus_on_class_e --fonts /usr/share/fonts/opentype/inter)
```

Its last line:

```text
reproduce: PASS
```

## Jen Easterly on CBS, and what CISA did (a posted text with its references)

Nothing is drawn; every quotation is found again.

```sh
(cd references/easterly_on_cbs_and_what_cisa_did && python3 -I -B build/requote.py)
```

Its last line:

```text
requote: PASS
```

## The Federal Reserve's rate rise of December 9, 2026, and the AI buildout (a posted text with its references)

Nothing is drawn; every quotation is found again, and the market's prices are checked.

```sh
(cd references/fed_rate_rise_and_the_ai_buildout && python3 -I -B build/requote.py)
```

Its last line:

```text
requote: PASS
```

## The SAFE AI Act's resident examination teams, beside the 1918 order on military commissars

The card's strings and claims are checked against the record, and the folder against its manifest.

```sh
(cd safe-ai-act/resident-examiners-and-the-1918-commissar-order && python3 -I -B build/check_card.py && python3 -I -B build/check_claims.py && python3 -I -B build/manifest.py check)
```

Its last line:

```text
manifest check: 25 files listed, 0 mismatches
```

## Check the tree

Every file of the tree is listed in `MANIFEST.sha256` as `<sha256>  <bytes>  <path>`; each figure folder has its own `MANIFEST.sha256` too.

```sh
awk '{print $1 "  " $3}' MANIFEST.sha256 | sha256sum --check --quiet && echo "manifest: every file listed matches"
```

It prints:

```text
manifest: every file listed matches
```

## The tables

Every `.tsv` file of this tree is plain tab-separated text in UTF-8, with the column names on its line 1: no cell is quoted, and a quotation mark is an ordinary character. No table uses csv quoting.
