# Exports of chipmaking equipment from the United States to mainland China fell 62.2% by value in January to September 2026

![On top: what left the United States for mainland China in January to September 2026, 62.2% down. In the middle: where China's own imports of the same machines were declared to come from in January to October 2026, Japan, Singapore, the Netherlands, South Korea and the United States, only Singapore up, by 19.7%. At the foot: $49.31 billion billed to buyers in China in 2025, $28.27 billion in 2022](figure.png)

Three sets of trade figures beside each other: what the Census Bureau counts as exports from the United States, what China's customs count as imports by the country they are declared to come from, and what the makers' associations billed to buyers in China. China's imports from the whole world hardly fell.

## What the record shows

- Chipmaking equipment that left the United States for mainland China in January to September 2026 was down 62.2% by value from the same months a year earlier. ([Census Bureau export database for September 2026](https://www.census.gov/trade/downloads/2026/Merch/ex_m/EXDB2609.ZIP))
- Worldwide U.S. shipments under the same heading rose. ([Census Bureau export database for September 2026: exports to all countries by Schedule B number](https://www.census.gov/trade/downloads/2026/Merch/ex_m/EXDB2609.ZIP))
- ChinaData's republication of China Customs shows $39.71 billion in imports under the heading "Machines for semiconductor manufacture" in January to October 2026, down 3.4% from the same months a year earlier. ([ChinaData republication of China Customs imports under HS 8486 from the world, monthly](https://chinadata.live/china-trade/hs/8486/?flow=import), [ChinaData methodology page](https://chinadata.live/china-trade/china-customs-data-sources/))
- China Customs lists where its imports were declared to come from. ([China General Administration of Customs, statistical methods page](https://www.stats.gov.cn/zs/tjws/zytjzbqs/zckze/202501/t20250121_1958385.html))
- Imports declared as from Singapore were up 19.7%. ([ChinaData republication of China Customs imports under HS 8486 from Singapore, monthly](https://chinadata.live/china-trade/hs/8486/singapore/?flow=import))
- Imports from every other origin on the figure were down, the United States among them. ([ChinaData republication of China Customs imports under HS 8486 from Japan, monthly](https://chinadata.live/china-trade/hs/8486/japan/?flow=import), [ChinaData republication of China Customs imports under HS 8486 from the Netherlands, monthly](https://chinadata.live/china-trade/hs/8486/netherlands/?flow=import), [ChinaData republication of China Customs imports under HS 8486 from South Korea, monthly](https://chinadata.live/china-trade/hs/8486/south-korea/?flow=import), [ChinaData republication of China Customs imports under HS 8486 from the United States, monthly](https://chinadata.live/china-trade/hs/8486/united-states/?flow=import))
- SEMI and SEAJ report $49.31 billion billed to buyers in China for new chipmaking equipment in 2025. ([SEMI and SEAJ table: semiconductor capital equipment billings by region, 2025 and 2024](https://www.seaj.or.jp/english/statistics/4777967556197.pdf), [SEMI news release on 2025 worldwide semiconductor equipment billings](https://web.archive.org/web/20261001144722id_/https://www.semi.org/en/SEMI-Reports-Global-Semiconductor-Equipment-Billings-Reached-135-Billion-in-2025))
- In 2022 it was $28.27 billion. ([SEMI and SEAJ table: semiconductor capital equipment market by region, 2023 and 2022](https://www.seaj.or.jp/english/statistics/0007901179110.pdf))
- Commerce restricted exports of certain machines used to make advanced chips in China in October 2022. ([Federal Register, Oct. 13, 2022, document 2022-21658](https://www.govinfo.gov/content/pkg/FR-2022-10-13/html/2022-21658.htm))
- Nikkei Asia reported U.S. chip equipment makers expanding manufacturing capacity in Southeast Asia. ([Nikkei Asia report on China's imports of chipmaking equipment from Malaysia and Singapore](https://kr-asia.com/china-snaps-up-us-chip-tools-via-southeast-asia-amid-supply-chain-shift))

## What it does not show

- How many of the most advanced, controlled machines China went without: heading 8486 pools controlled and uncontrolled equipment.
- Who made or sold the machines: China's statistics give the declared country of origin.
- The effect of any one rule: the series show timing only.
- One common period: Census covers January to September, China Customs January to October, SEMI and SEAJ calendar years.

To be read with it:

- The Netherlands imposed its own controls, and Eurostat shows Dutch shipments to China under the same heading fell 35.3% over the same January to September comparison.

All of it, and what cuts against the figure: [LIMITS.md](LIMITS.md).

## The tables and the sources

- [claims.tsv](claims.tsv): every statement with the rows it rests on
- [elements.tsv](elements.tsv): every string on the figure with its rows
- [record/cells.tsv](record/cells.tsv)
- [record/derived.tsv](record/derived.tsv)
- [record/numbers.tsv](record/numbers.tsv)
- [record/rows.tsv](record/rows.tsv)
- [sources.tsv](sources.tsv): all 22 sources with address, the day each was saved and SHA-256

## Check it

In this folder:

```sh
python3 -I -B build/check.py
```

It ends in a line with `PASS`. How to draw the figure again and to find the words in the sources: [REPRODUCE.md](REPRODUCE.md). What was checked before it was published: [AUDIT.md](AUDIT.md).
