# DeepSeek serves its open-weight model on Huawei's chips as well as on Nvidia's, and it has published code to run it

![Three parts. A line of three days in 2026, from the model on the paid service on September 10 to software for Nvidia and Huawei on October 20. Two bars, DeepSeek's own estimates of revenue per chip and hour: US$17.60 on Huawei Ascend, US$47.50 on Nvidia. And what is public: the code to run the model offline is, the cache and the routing of requests are partly internal](figure.png)

The figure rests on DeepSeek's own release notes, code and estimates from September to December 2026.

## What the record shows

- On September 10, 2026, DeepSeek V4.1 Flash went live on the DeepSeek API, with peak and off-peak pricing. ([DeepSeek news page: DeepSeek V4.1 Flash release](https://www.deepseek.com/en/news/deepseek-v4-1-flash/))
- On September 30, 2026, DeepSeek open-sourced core components for the Huawei Ascend platform. ([FlashMLA repository, docs/20260930-ascend-prefill-deep-dive.md](https://raw.githubusercontent.com/deepseek-ai/FlashMLA/main/docs/20260930-ascend-prefill-deep-dive.md))
- The first commit of DeepInfer, the software behind the DeepSeek V4.1 Flash inference service, is dated 2026-10-20, and its first README names Huawei Ascend NPUs and Nvidia GPUs. ([GitHub API record of DeepInfer commit d585e65](https://api.github.com/repos/deepseek-ai/DeepInfer/commits/d585e6542c0571176272d703f03c4807ae901284), [DeepInfer README at commit d585e65](https://raw.githubusercontent.com/deepseek-ai/DeepInfer/d585e6542c0571176272d703f03c4807ae901284/README.md), [DeepInfer repository, doc/inference_deployment_qa.md at commit 7008148](https://raw.githubusercontent.com/deepseek-ai/DeepInfer/700814822b63fd04b73146b7deb346380cd90351/doc/inference_deployment_qa.md))
- DeepSeek says the service runs on both Nvidia and Huawei Ascend platforms. ([DeepInfer repository, doc/inference_deployment_qa.md at commit 7008148](https://raw.githubusercontent.com/deepseek-ai/DeepInfer/700814822b63fd04b73146b7deb346380cd90351/doc/inference_deployment_qa.md))
- A commit dated 2026-12-01 added DeepSeek's estimates of off-peak revenue per accelerator-hour: US$17.60 for its Huawei Ascend setup and US$47.50 for its Nvidia setup. ([DeepInfer repository, doc/inference_deployment_qa.md at commit 7008148](https://raw.githubusercontent.com/deepseek-ai/DeepInfer/700814822b63fd04b73146b7deb346380cd90351/doc/inference_deployment_qa.md), [GitHub API list of commits to doc/inference_deployment_qa.md](https://api.github.com/repos/deepseek-ai/DeepInfer/commits?path=doc%2Finference_deployment_qa.md&per_page=10))
- In those estimates the Nvidia setup shows about 2.7 times the Huawei setup's off-peak revenue per accelerator-hour. (counted from [rates.tsv](record/rates.tsv))
- The open-source release provides offline inference; the KV cache management and load balancing code is not yet fully open-sourced. ([DeepInfer README at commit 7008148](https://raw.githubusercontent.com/deepseek-ai/DeepInfer/700814822b63fd04b73146b7deb346380cd90351/README.md), [DeepInfer repository, doc/inference_deployment_qa.md at commit 7008148](https://raw.githubusercontent.com/deepseek-ai/DeepInfer/700814822b63fd04b73146b7deb346380cd90351/doc/inference_deployment_qa.md))
- The model weights are licensed under the MIT License. ([DeepSeek-V4.1-Flash model card](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/raw/main/README.md))
- On April 9, 2025, the U.S. government told Nvidia it requires a license to export its H20 to China. ([Nvidia current report on Form 8-K](https://www.sec.gov/Archives/edgar/data/1045810/000104581025000082/nvda-20250409.htm))
- Nvidia reported that the PRC government restricted the H20 sales Washington licensed from August 2025 and the H200 sales it licensed from February 2026. ([Nvidia quarterly report on Form 10-Q, second quarter of fiscal 2027](https://investor.nvidia.com/files/doc_financials/2027/NVDA-2027-Q2-10Q-Final-including-exhibits.pdf))

## What it does not show

- Profit, or the speed of one chip against another.
- That the H20 rule caused any Huawei purchase.

To be read with it:

- These are estimates for the setups DeepSeek used.
- No breakdown by chip was found in DeepSeek's notes, and no named training chip in its report.
- No DeepSeek disclosure was found that ties a Huawei purchase to the H20 rule.

All of it, and what cuts against the figure: [LIMITS.md](LIMITS.md).

## The tables and the sources

- [claims.tsv](claims.tsv): every statement with the rows it rests on
- [elements.tsv](elements.tsv): every string on the figure with its rows
- [record/facts.tsv](record/facts.tsv)
- [record/figure_values.tsv](record/figure_values.tsv)
- [record/rates.tsv](record/rates.tsv)
- [sources.tsv](sources.tsv): all 13 sources with address, the day each was saved and SHA-256

## Check it

In this folder:

```sh
python3 -I -B build/check_record.py
python3 -I -B build/check_claims.py
```

Each one ends in a line with `PASS`. How to draw the figure again and to find the words in the sources: [REPRODUCE.md](REPRODUCE.md). What was checked before it was published: [AUDIT.md](AUDIT.md).
