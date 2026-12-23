# Washington revoked Qualcomm's license for Huawei on May 7, 2024. By then Huawei had been selling a phone with a chip made in China since August 29, 2023

![Five rows in the order of the days. May 2019: Huawei is put on the Entity List, Skyworks books $66.1 million. 2020: the rules are tightened, phone shipments of Huawei and Honor in China go from 33.3 million to 18.8 million in a quarter. August 2023: the Mate 60 Pro with a chip made by SMIC. May 2024: Qualcomm loses its license, after about $560 million of Huawei sales. And Beijing's own order of May 2023 against Micron: about half of its revenue from customers in China at risk](figure.png)

The figure sets out what followed after the Commerce Department put Huawei on the Entity List, the export blacklist, in May 2019, in the order in which it happened. The last row is Beijing's own order against an American firm.

## What the record shows

- The Commerce rule adding Huawei to the Entity List was effective May 16, 2019. ([Final rule adding Huawei and affiliates to the Entity List](https://www.govinfo.gov/content/pkg/FR-2019-05-21/html/2019-10616.htm))
- Skyworks ceased all shipments to Huawei and its affiliates as of the date Huawei was added to the Entity List. ([Skyworks press release updating its June 2019 quarter guidance](https://investors.skyworksinc.com/node/21371/pdf))
- In fiscal 2019 Skyworks incurred a $66.1 million inventory-related charge due to lower expected demand as a result of Huawei being added to the Entity List. ([Skyworks annual report on Form 10-K, fiscal 2019](https://www.sec.gov/Archives/edgar/data/4127/000000412719000049/fy1910k92719.htm))
- TSMC says the U.S. tightened its export control measures against Huawei in May 2020 and again in August 2020. ([TSMC 2020 Annual Report, web edition, page 125](https://investor.tsmc.com/static/annualReports/2020/english/ebook/files/basic-html/page125.html))
- TSMC says it discontinued shipment of products to Huawei from September 15, 2020, to comply with the rules. ([TSMC 2020 Annual Report, web edition, page 125](https://investor.tsmc.com/static/annualReports/2020/english/ebook/files/basic-html/page125.html))
- Canalys estimated that Huawei, including Honor, shipped 33.3 million smartphones in mainland China in Q4 2019 and 18.8 million in Q4 2020. ([Canalys press release: mainland China smartphone shipments, Q4 2020](https://canalys-prod-public.s3.eu-west-1.amazonaws.com/static/press_release/2021/China-PR-Q4-2020-.pdf))
- Canalys said Huawei was unable to fulfil demand in the foreseeable future. ([Canalys press release: mainland China smartphone shipments, Q4 2020](https://canalys-prod-public.s3.eu-west-1.amazonaws.com/static/press_release/2021/China-PR-Q4-2020-.pdf))
- Huawei put the Mate 60 Pro on sale on August 29, 2023. ([Huawei consumer support page: Mate 60 Pro sale dates](https://consumer.huawei.com/cn/support/content/zh-cn15967410/))
- TechInsights found that the chip in the Mate 60 Pro is manufactured by SMIC, a Chinese foundry. ([TechInsights teardown note: HiSilicon Kirin 9000s in the Mate 60 Pro](https://www.techinsights.com/ja/node/53134))
- Qualcomm says that on May 7, 2024 Commerce informed it that it was revoking its license to export 4G and certain other integrated circuit products to Huawei, effective immediately. ([Qualcomm annual report on Form 10-K, fiscal 2024](https://www.sec.gov/Archives/edgar/data/804328/000080432824000075/qcom-20240929.htm))
- Qualcomm reported product revenues from Huawei of approximately $560 million in fiscal 2024 before the revocation, and said it did not expect any further product revenues from Huawei. ([Qualcomm annual report on Form 10-K, fiscal 2024](https://www.sec.gov/Archives/edgar/data/804328/000080432824000075/qcom-20240929.htm))
- On May 21, 2023, the Cyberspace Administration of China told operators of critical information infrastructure to stop buying Micron products, citing cybersecurity risks. ([Cyberspace Administration of China notice on its Micron review (in Chinese)](https://www.cac.gov.cn/2023-05/21/c_1686348043518073.htm))
- On June 16, 2023, Micron estimated that about half of its revenue from customers headquartered in mainland China and Hong Kong was at risk. ([Micron current report on Form 8-K](https://www.sec.gov/Archives/edgar/data/723125/000072312523000034/mu-20230616.htm))

## What it does not show

- An American job tied to the restrictions by a filing or a layoff notice.
- Huawei's phone sales: the Canalys numbers drawn are estimates of shipments.

All of it, and what cuts against the figure: [LIMITS.md](LIMITS.md).

## The tables and the sources

- [claims.tsv](claims.tsv): every statement with the rows it rests on
- [elements.tsv](elements.tsv): every string on the figure with its rows
- [record/facts.tsv](record/facts.tsv)
- [record/figure_rows.tsv](record/figure_rows.tsv)
- [sources.tsv](sources.tsv): all 15 sources with address, the day each was saved and SHA-256

## Check it

In this folder:

```sh
python3 -I -B build/check_record.py
python3 -I -B build/check_claims.py
```

Each one ends in a line with `PASS`. How to draw the figure again and to find the words in the sources: [REPRODUCE.md](REPRODUCE.md). What was checked before it was published: [AUDIT.md](AUDIT.md).
