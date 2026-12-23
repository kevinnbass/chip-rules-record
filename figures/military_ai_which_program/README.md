# No documented delay in a Chinese military AI program caused by the U.S. chip rules was found in the Pentagon report, Commerce's rules or Georgetown's procurement studies

![Five rows of public records from 2025 and what each one shows: the Pentagon on scarce chips, a lab of the PLA that asks for 16 Nvidia H100 chips, the PLA General Hospital that runs DeepSeek R1 on Huawei chips, the Financial Times on a delay of DeepSeek's R2, a civilian model, and Georgetown's study of 2,857 award notices. The last row asks which military AI program the rules slowed: not found](figure.png)

The chip rules are meant to slow the AI of China's military, the PLA. The figure looks for a military program that they slowed in public records of 2025. "Not found" means not found in these records.

## What the record shows

- The Pentagon's 2025 report says that in 2024 "China's AI sector remained constrained by its limited access to high-performance AI accelerators." ([Defense Department, Military and Security Developments Involving the People's Republic of China 2025](https://media.defense.gov/2025/Dec/23/2003849070/-1/-1/1/ANNUAL-REPORT-TO-CONGRESS-MILITARY-AND-SECURITY-DEVELOPMENTS-INVOLVING-THE-PEOPLES-REPUBLIC-OF-CHINA-2025.PDF))
- Georgetown researchers found that in May 2025 a research lab of the PLA requested 16 Nvidia H100 chips, "which are export controlled". ([Cole McFaul and Sam Bresnick](https://eto.tech/blog/pla-procurement-case-for-limiting-china-advanced-compute/))
- In March 2025 the PLA General Hospital was reported to be running DeepSeek R1 on Huawei Ascend hardware. ([Chinese Hospital Information Management Association](https://www.chima.org.cn/Html/News/Articles/17254.html))
- In August 2025 the Financial Times reported, citing unnamed sources, that DeepSeek delayed R2 "after failing to train it using Huawei's chips". ([Financial Times, Aug. 13, 2025: DeepSeek's next AI model delayed by attempt to use Chinese chips](https://www.ft.com/content/eb984646-6320-4bfe-a78d-a1da2274b092))
- Another source cited delays in labeling data. ([Financial Times, Aug. 13, 2025: DeepSeek's next AI model delayed by attempt to use Chinese chips](https://www.ft.com/content/eb984646-6320-4bfe-a78d-a1da2274b092))
- In September 2025 Georgetown's Center for Security and Emerging Technology reported studying 2,857 AI-related award notices that the PLA published between January 2023 and December 2024. ([Georgetown CSET, Pulling Back the Curtain on China's Military-Civil Fusion](https://cset.georgetown.edu/wp-content/uploads/CSET-Pulling-Back-the-Curtain-on-Chinas-Military-Civil-Fusion.pdf))

## What it does not show

- Whether any PLA program was in fact delayed: only that none of the records checked documents one.
- Whether the PLA lab obtained the chips it asked for.

All of it, and what cuts against the figure: [LIMITS.md](LIMITS.md).

## The tables and the sources

- [claims.tsv](claims.tsv): every statement with the rows it rests on
- [elements.tsv](elements.tsv): every string on the figure with its rows
- [record/numbers.tsv](record/numbers.tsv)
- [record/rows.tsv](record/rows.tsv)
- [sources.tsv](sources.tsv): all 6 sources with address, the day each was saved and SHA-256

## Check it

In this folder:

```sh
python3 -I -B build/check.py
```

It ends in a line with `PASS`. How to draw the figure again and to find the words in the sources: [REPRODUCE.md](REPRODUCE.md). What was checked before it was published: [AUDIT.md](AUDIT.md).
