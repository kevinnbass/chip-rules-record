# Claims checked: Chris McGuire's words against the record

Each folder takes one sentence Chris McGuire published and sets it beside the public record.

| # | Claim | Verdict | His post |
|---|---|---|---|
| 01 | ["No publicly available report" of physical tests of Huawei's chips](01_no_physical_testing/README.md) | contradicted | https://x.com/ChrisRMcGuire/status/2128715022826078522 |
| 02 | ["Took no action to counter Megaspeed's smuggling until November 2026"](02_took_no_action/README.md) | contradicted | https://x.com/ChrisRMcGuire/status/2130353826028769559 |
| 05 | [800,000 Ascend chips, "double the highest public estimates"](05_double_the_highest_estimates/README.md) | contradicted | https://x.com/ChrisRMcGuire/status/2000597433093345632 |
| 06 | ["Three of Commerce, State, War, and Energy must agree"](06_three_of_four_agencies/README.md) | contradicted | https://x.com/ChrisRMcGuire/status/2123265652245082219 |
| 08 | [The H200 rule's thresholds: "or" in his review, "and" in the rule](08_or_not_and/README.md) | contradicted | https://x.com/ChrisRMcGuire/status/2011456086679712097 |
| 09 | [Huawei at "1.3%" and "0.83%" of Nvidia, on his own numbers](09_his_own_arithmetic/README.md) | contradicted | https://x.com/ChrisRMcGuire/status/2037634090522804571 |
| 04 | ["Nobody has torn down a Huawei Ascend AI chip"](04_nobody_torn_down/README.md) | contradicted | https://x.com/ChrisRMcGuire/status/2080317511027868003 |
| 11 | [The Megaspeed indictment "explicitly states" why the smuggling went on](11_explicitly_states/README.md) | contradicted | https://x.com/ChrisRMcGuire/status/2130353826028769559 |

![Card: 01_no_physical_testing/card.png](01_no_physical_testing/card.png)

![Card: 02_took_no_action/card.png](02_took_no_action/card.png)

![Card: 04_nobody_torn_down/card.png](04_nobody_torn_down/card.png)

![Card: 05_double_the_highest_estimates/card.png](05_double_the_highest_estimates/card.png)

![Card: 06_three_of_four_agencies/card.png](06_three_of_four_agencies/card.png)

![Card: 08_or_not_and/card.png](08_or_not_and/card.png)

![Card: 09_his_own_arithmetic/card.png](09_his_own_arithmetic/card.png)

![Card: 11_explicitly_states/card.png](11_explicitly_states/card.png)

Links: [INDEX.md](INDEX.md)

## Sources

Each claim folder lists its sources (public address, date saved, sha256) in its own `sources.tsv`, as [INDEX.md](INDEX.md) says, and links the post it checks.

## Limits

Each claim folder's own README gives his words, the verdict and the record's words; read the whole folder before quoting a verdict.

## How to check it

The seven cards drawn by one script are rebuilt and checked by the steps in [cards_build/REPRODUCE.md](cards_build/REPRODUCE.md).
Run in this folder:

```
python3 -I -B cards_build/check_cards.py
```
