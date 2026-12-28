# Documents and methods

[Overview](README.md) · [Register](data/sources.tsv)

The question is whether a new rule would materially change a particular military capability in time to affect an operation. A capability can be improved upstream, for instance by training an image classifier for military use. To count, the effect must reach an identifiable military activity. The review gives no credit to general economic or civilian technological gains.

**Evidence cutoff December 28, 2026.** The review compares the enrolled text with the rules in force, then looks separately at enforcement, equipment, users, military performance and casualties. It uses the December 22, 2026 editions of Titles 15 and 22 of the Code of Federal Regulations and the December 18 edition of Title 31. Historical measurement definitions use the dates specified in S. 6088. The [Federal Register list for the Bureau of Industry and Security](https://www.federalregister.gov/api/v1/documents.json?conditions%5Bagencies%5D%5B%5D=industry-and-security-bureau&conditions%5Bpublication_date%5D%5Bgte%5D=2026-12-17&conditions%5Bpublication_date%5D%5Blte%5D=2026-12-28&per_page=100&order=newest) provides a check on changes after the eCFR cutoff. The last listed publication date when checked was December 22, including the [Entity List rule](https://www.federalregister.gov/documents/full_text/html/2026/12/22/2026-26009.html) discussed here. The query can update. The eCFR links open official, dated XML files. In a long regulation, use the section number, product code or name supplied with the link.

## How to check the findings

- **Read the underlying document first.** A press release may describe one path through the law. The bill can allow more. A judicial admission and an indictment have different evidentiary weight. A government attribution is identified as such. A news article quoting that attribution supplies no second observation.
- **Keep units intact.** Applications, licenses, chips, baseboards, servers, GPU-hours and procurement requests cannot be added together. Quoted benchmark scores are specific to their datasets and evaluation methods. References to PDF pages count from the first file page unless a printed page is specified.
- **Check the sales comparison.** The [House transcription](data/applications.tsv) gives the page and ordinal of each row of the [released table](https://democrats-foreignaffairs.house.gov/wp-content/uploads/2026/11/11.19.26-ECRA-Information-Disclosure-of-BIS-License-Decisions.pdf). The [bandwidth data](data/bandwidth.tsv) list the ratings and sources for the chart. The [Python 3 calculations](data/recalculate.py) use the standard library. Keep the files together and run `python3 recalculate.py` from their directory. The script checks the arithmetic. It does not decide a real license application.
- **Check the casualty comparison.** The [monthly transcription](data/casualties.tsv) includes the months shown in two December 21 DCAS tables. It keeps hostile deaths, other or pending deaths, and wounded personnel separate. The [incident file](data/incidents.tsv) matches the names and dates on the two rosters to the event notices. There are two distinct dates when a fatal wound precedes death. Roster and notice discrepancies are discussed in the [incident review](partners.md). These are complete counts for the specified hostile-death columns at that cutoff. They are not a census of all U.S. casualties or all Iranian attacks.
- **Keep selection limits in view.** The counts of House rows cover the table that was released. The military examples are a purposive search for strong tests and contrary evidence, in English and Chinese, supplemented by Ukrainian, Finnish and South Korean sources. They are not a random sample or a census of procurement. Secret orders, undisclosed enforcement actions and classified assessments could change the conclusion. Missing evidence is not evidence of zero use.

The legal examples describe the specified facts and editions only. Before relying on a classification for a transaction, consult current law, the exact model and the applicable licensing authority.

## About the links

The [source register](data/sources.tsv) records 201 links, what each source contributes, how it was read and a SHA-256 identifier for the saved material. They are not 201 independent observations. Two links may be different versions of the same record. Some sources have access limits, change over time or require sign-in. “Indexed text” labels a passage from the original page available in search results. “Web text” indicates a text reading rather than the original file. A hash of either identifies the text used. A live file can differ. The two social posts use a common saved thread record. The DCAS links are live tables. Their identifiers refer to saved browser views, including both pages for the Epic Fury names.

The Chinese, Ukrainian, Finnish and Korean passages are summarized in English. In the satellite case the available materials include the technical paper, filings, published reporting and official responses. This review did not inspect the underlying leaked Iranian records, classified intelligence or physical drones.

## The claim and the vote

- **[Rep. Bill Foster on X](https://x.com/RepBillFoster/status/2137367213547929955)** · Post in thread. Dec. 27, 2026 Central. The passage assessed here follows a criticism of the President.
- **[Foster's next post](https://x.com/RepBillFoster/status/2137367216295203299)** · Post in thread. The next message in the thread calls passage a first step.
- **[Foster, statement on passage](https://foster.house.gov/media/press-releases/foster-statement-passage-chip-security-act)** · Web page. Dec. 21. Compare the two bullets on location and reporting with §4(b) and §4(e).
- **[National Archives, U.S. Constitution](https://www.archives.gov/founding-docs/constitution-transcript)** · Web page. Article I, §7, cl. 2. Presentment, return, Sundays and adjournment.
- **[President Donald Trump on Truth Social](https://truthsocial.com/@realDonaldTrump/117860386332225859)** · Web page. Dec. 27. Final sentences on allowing the measure to proceed unsigned.
- **[Congressional Record, H8119–H8134](https://www.govinfo.gov/content/pkg/CREC-2026-12-21/html/CREC-2026-12-21-pt1-PgH8119.htm)** · Web page. Dec. 21. Search for Mast, Foster and the discussion of casualties.
- **[House roll call 382](https://clerk.house.gov/Votes/2026382)** · Web page. Suspension vote, Dec. 21. See the result and roll call totals.
- **[GovInfo legislative history of S. 6088](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s6088.xml)** · XML. Structured actions, including presentation. The file can update.
- **[S. 6088, enrolled](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/pdf/BILLS-119s6088enr.pdf)** · PDF. Controlling text for this analysis. §2 begins on p. 1, §3 on 6, §4 on 13, §5 on 22, §6 on 27, §7 on 36.
- **[S. 6088, considered and passed in the Senate](https://www.govinfo.gov/content/pkg/BILLS-119s6088cps/xhtml/BILLS-119s6088cps.html)** · Web page. Compare the Senate version with the enrollment.
- **[S. 6088, engrossed in the Senate](https://www.govinfo.gov/content/pkg/BILLS-119s6088es/xhtml/BILLS-119s6088es.html)** · Web page. Text transmitted after Senate passage.

## Proposals compared with the enrollment

- **[S. 1705, Chip Security Act](https://www.govinfo.gov/content/pkg/BILLS-119s1705is/html/BILLS-119s1705is.htm)** · Web page. Introduced May 2025. Definitions and primary and secondary requirements in §§3–4.
- **[H.R. 3447, Chip Security Act](https://www.govinfo.gov/content/pkg/BILLS-119hr3447ih/html/BILLS-119hr3447ih.htm)** · Web page. Introduced May 2025. Sponsor, original cosponsors and §§3–4.
- **[GovInfo legislative history of H.R. 3447](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/hr/BILLSTATUS-119hr3447.xml)** · XML. Committee action on March 26, 2026.
- **[Committee substitute for H.R. 3447](https://docs.house.gov/meetings/FA/FA00/20260326/118999/BILLS-1193447ANSih-U2.pdf)** · PDF. Compare the definition of a qualifying mechanism with the rule on pp. 10–13.
- **[House FY2027 defense text for H.R. 11244](https://docs.house.gov/billsthisweek/20261207/NDAA27_HR_xml.pdf)** · PDF. Find §§10303–10306. Only the relevant portion of the bill was examined.
- **[House roll call 366](https://clerk.house.gov/Votes/2026366)** · Web page. Failed December 16 motion on H.R. 11244.
- **[H.R. 3447, December suspension text](https://docs.house.gov/billsthisweek/20261221/H3447_SUS_xml.pdf)** · PDF. Compare §1 with §4 of the enrollment.
- **[H.R. 6875, AI OVERWATCH](https://www.govinfo.gov/content/pkg/BILLS-119hr6875ih/html/BILLS-119hr6875ih.htm)** · Web page. Introduced House version. §2 includes license termination and congressional disapproval.
- **[S. 4456, AI OVERWATCH](https://www.govinfo.gov/content/pkg/BILLS-119s4456is/html/BILLS-119s4456is.htm)** · Web page. Introduced Senate version. Compare prior licenses and interim restrictions.
- **[H.R. 2683, Remote Access Security](https://www.govinfo.gov/content/pkg/BILLS-119hr2683eh/html/BILLS-119hr2683eh.htm)** · Web page. House-passed text, §2. Compare the items reached.
- **[S. 3519, Remote Access Security](https://www.govinfo.gov/content/pkg/BILLS-119s3519is/html/BILLS-119s3519is.htm)** · Web page. Introduced Senate version, §2.
- **[H.R. 8170, MATCH](https://www.govinfo.gov/content/pkg/BILLS-119hr8170ih/html/BILLS-119hr8170ih.htm)** · Web page. Introduced House version, §3. Equipment and timing.
- **[S. 4281, MATCH](https://www.govinfo.gov/content/pkg/BILLS-119s4281is/html/BILLS-119s4281is.htm)** · Web page. Introduced Senate version, §3.
- **[H.R. 8169, Entity List proposals](https://www.govinfo.gov/content/pkg/BILLS-119hr8169ih/html/BILLS-119hr8169ih.htm)** · Web page. Introduced House version, §2. Different from the package's enforcement provisions.
- **[H.R. 8283, BLADE](https://www.govinfo.gov/content/pkg/BILLS-119hr8283ih/html/BILLS-119hr8283ih.htm)** · Web page. Introduced House version, §§4–5. Compare the officials and deadlines.

## Regulations and statutory cross-references

- **[Federal Register, BIS document list](https://www.federalregister.gov/api/v1/documents.json?conditions%5Bagencies%5D%5B%5D=industry-and-security-bureau&conditions%5Bpublication_date%5D%5Bgte%5D=2026-12-17&conditions%5Bpublication_date%5D%5Blte%5D=2026-12-28&per_page=100&order=newest)** · JSON. December 17–28, 2026 publication window. Compare with the last amendments shown in the eCFR. This is a live query.
- **[eCFR edition metadata](https://www.ecfr.gov/api/versioner/v1/titles.json)** · JSON. Revision dates vary by title. The individual links below pin the text actually used.
- **[10 USC §4872(f), LII](https://www.law.cornell.edu/uscode/text/10/4872)** · Web page. Definition of covered nation used in §3.
- **[50 USC §4819, LII](https://www.law.cornell.edu/uscode/text/50/4819)** · Web page. ECRA penalty text before the proposed §5 amendment.
- **[15 CFR Part 6](https://www.ecfr.gov/api/versioner/v1/full/2026-12-22/title-15.xml?part=6)** · XML. Inflation adjustment, §6.3(c)(6).
- **[15 CFR Part 734](https://www.ecfr.gov/api/versioner/v1/full/2026-12-22/title-15.xml?part=734)** · XML. Jurisdiction, foreign-made items and definitions of transfers.
- **[15 CFR Part 736](https://www.ecfr.gov/api/versioner/v1/full/2026-12-22/title-15.xml?part=736)** · XML. General prohibitions, including prohibited end users and end uses.
- **[15 CFR Part 738](https://www.ecfr.gov/api/versioner/v1/full/2026-12-22/title-15.xml?part=738)** · XML. Supplement 1, Commerce Country Chart. Compare China and Iran in AT Column 1.
- **[15 CFR Part 740](https://www.ecfr.gov/api/versioner/v1/full/2026-12-22/title-15.xml?part=740)** · XML. Country groups in Supplement 1, NAC and ACA in §740.8, encryption in §740.17.
- **[15 CFR Part 742](https://www.ecfr.gov/api/versioner/v1/full/2026-12-22/title-15.xml?part=742)** · XML. §742.6(a)(6), (a)(11) and (b)(10). Distinguish triggers from review standards.
- **[15 CFR Part 744](https://www.ecfr.gov/api/versioner/v1/full/2026-12-22/title-15.xml?part=744)** · XML. §§744.6, .11, .17 and .21–.24, Supplements 2 and 4. Search for individual university names.
- **[15 CFR Part 746](https://www.ecfr.gov/api/versioner/v1/full/2026-12-22/title-15.xml?part=746)** · XML. §§746.4, .7 and .8, embargoed destinations and exceptions.
- **[15 CFR Part 748](https://www.ecfr.gov/api/versioner/v1/full/2026-12-22/title-15.xml?part=748)** · XML. Supplement 2(dd), special evidence for designated advanced-computing applications.
- **[15 CFR Part 764](https://www.ecfr.gov/api/versioner/v1/full/2026-12-22/title-15.xml?part=764)** · XML. §764.2, existing violations.
- **[15 CFR Part 772](https://www.ecfr.gov/api/versioner/v1/full/2026-12-22/title-15.xml?part=772)** · XML. Current definitions of knowledge and aggregate TPP.
- **[15 CFR Part 774](https://www.ecfr.gov/api/versioner/v1/full/2026-12-22/title-15.xml?part=774)** · XML. Supplement 1. Search 3A090, 4A090, 5A992 and their technical notes.
- **[15 CFR Part 774, January 1, 2026](https://www.ecfr.gov/api/versioner/v1/full/2026-01-01/title-15.xml?part=774)** · XML. 3A090 for processing and area. 3B993.f.1 for lithography.
- **[15 CFR §772.1, January 1, 2026](https://www.ecfr.gov/api/versioner/v1/full/2026-01-01/title-15.xml?part=772&section=772.1)** · XML. Advanced-node integrated circuits. Logic, NAND and DRAM follow different rules.
- **[15 CFR Part 748, November 1, 2026](https://www.ecfr.gov/api/versioner/v1/full/2026-11-01/title-15.xml?part=748)** · XML. Bandwidth calculation in the technical notes to Supplement 2(dd).
- **[22 CFR §121.1](https://www.ecfr.gov/api/versioner/v1/full/2026-12-22/title-22.xml?part=121&section=121.1)** · XML. U.S. Munitions List, Category VIII(a)(5). A defined class of unmanned aircraft.
- **[22 CFR §123.1](https://www.ecfr.gov/api/versioner/v1/full/2026-12-22/title-22.xml?part=123&section=123.1)** · XML. State Department approval for exports of defense articles, subject to exemptions.
- **[22 CFR §126.1](https://www.ecfr.gov/api/versioner/v1/full/2026-12-22/title-22.xml?part=126&section=126.1)** · XML. Embargo cross-reference for §4. Check the version in force at enactment.
- **[31 CFR §560.204](https://www.ecfr.gov/api/versioner/v1/full/2026-12-18/title-31.xml?part=560&section=560.204)** · XML. U.S. exports and U.S. persons. Read with the other provisions of Part 560.
- **[31 CFR §560.205](https://www.ecfr.gov/api/versioner/v1/full/2026-12-18/title-31.xml?part=560&section=560.205)** · XML. Specified third-country reexports to Iran.

## Implementation, enforcement and allied controls

- **[BIS, January 15, 2026 rule](https://www.federalregister.gov/documents/full_text/html/2026/01/15/2026-00789.html)** · Web page. H200 and MI325X examples, case-by-case policy, thresholds and certification requirements.
- **[BIS, November 9 notice](https://www.federalregister.gov/documents/full_text/html/2026/11/09/2026-22793.html)** · Web page. Stay of the general affiliates rule. Check the expiration date.
- **[BIS, November 19 rule](https://www.federalregister.gov/documents/full_text/html/2026/11/19/2026-23529.html)** · Web page. Remote access, five destinations and due diligence.
- **[BIS, December 1 FAQ](https://www.bis.gov/media/documents/faq-12.1.2026.pdf)** · PDF. Two pages. Grace period, existing services, shipments, advisory opinions and exception.
- **[Chairman John Moolenaar to Commerce](https://chinaselectcommittee.house.gov/sites/evo-subsites/selectcommitteeontheccp.house.gov/files/evo-media-document/letter-to-secretary-lutnick-on-follow-ups-to-november-rule.pdf)** · PDF. December 13, p. 3. Domestic hosting and verification recommendations.
- **[Commerce inspector general, FY2027 management challenges](https://www.oversight.gov/sites/default/files/documents/reports/2026-10/OIG-27-001_%28SECURED%29.pdf)** · PDF. PDF p. 6. Actual September 2026 staffing and separate end-of-year plan.
- **[Commerce inspector general, Russia and Belarus audit](https://www.oversight.gov/sites/default/files/documents/reports/2026-05/OIG-26-019-A%20%28SECURED%29.pdf)** · PDF. PDF pp. 16–19. Procedures and investigative follow-up.
- **[Dutch government, September 6, 2024](https://www.government.nl/latest/news/2024/09/06/the-netherlands-expands-export-control-measure-advanced-semiconductor-manufacturing-equipment)** · Web page. Expansion of national licensing for lithography equipment.
- **[ASML, September 6, 2024](https://investor.asml.com/news-releases/news-release-details/statement-regarding-dutch-governments-updated-export-license-requirement)** · Web text. Identifies the immersion lithography products in the Dutch licensing change.
- **[BIS, Applied Materials settlement](https://www.bis.gov/press-release/applied-materials-pay-252-million-penalty-bis-illegally-exporting-semiconductor-manufacturing-equipment?site=mapping_hyperlink)** · Web page. Ion implanters shipped to a listed customer, value and penalty.

## Products, disclosures and licensing

- **[NVIDIA technical blog on Jetson Thor](https://developer.nvidia.com/blog/introducing-nvidia-jetson-thor-the-ultimate-platform-for-physical-ai)** · Web page. Table 1. Compare the T5000 dense and sparse FP4 entries.
- **[NVIDIA, Ada GPU architecture](https://images.nvidia.com/aem-dam/Solutions/geforce/ada/nvidia-ada-gpu-architecture.pdf)** · PDF. Appendix A, PDF pp. 30–31. GeForce RTX 4090 peak INT8 and FP8 rates and sparsity footnote.
- **[Lenovo, ThinkSystem H200 141GB guide](https://lenovopress.lenovo.com/lp1944-nvidia-h200-141gb-gpu)** · Web page. Table 2, H200 SXM column. The footnote distinguishes rates with and without structural sparsity.
- **[Institute for Progress, How to Increase America's AI Lead Over China](https://ifp.org/how-to-increase-americas-ai-lead-over-china/)** · Web page. Chip conversion factors table, H20 row. Research assumptions for dense FP8 and memory bandwidth.
- **[NVIDIA H200](https://www.nvidia.com/en-us/data-center/h200/)** · Web page. SXM versus NVL and the footnote to the published throughput figures.
- **[NVIDIA, embedded computing](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/)** · Web page. Jetson's positioning in edge applications.
- **[NVIDIA, Jetson FAQ](https://developer.nvidia.com/embedded/faq)** · Web page. Search ECCN for the manufacturer's classification of modules and kits.
- **[NVIDIA, Jetson Orin](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/)** · Web page. AGX Orin 64GB memory and sparse INT8 specifications.
- **[NVIDIA, Jetson Thor](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-thor/)** · Web page. T5000 module, memory bandwidth and sparse FP4.
- **[NVIDIA, GeForce RTX 4090](https://www.nvidia.com/en-us/geforce/graphics-cards/40-series/rtx-4090/)** · Web page. Product positioning. Cross-check with the October 2026 Form 10-Q.
- **[NVIDIA, L4](https://www.nvidia.com/en-us/data-center/l4/)** · XML. INT8 rates and the footnote for dense arithmetic.
- **[NVIDIA Tesla P100 PCIe](https://www.nvidia.com/content/dam/en-zz/Solutions/Data-Center/tesla-p100/pdf/nvidia-tesla-p100-PCIe-datasheet.pdf)** · PDF. PDF p. 1, memory rates for 12GB and 16GB.
- **[NVIDIA Tesla P100 with NVLink](https://www.nvidia.com/content/dam/en-zz/Solutions/Data-Center/tesla-product-literature/nvidia-tesla-p100-datasheet.pdf)** · PDF. PDF p. 1, memory rate for the SXM2 variant.
- **[NVIDIA, Turing GPU Architecture](https://www.nvidia.com/content/dam/en-zz/Solutions/design-visualization/technologies/turing-architecture/NVIDIA-Turing-Architecture-Whitepaper.pdf)** · PDF. Appendix B, PDF p. 70. RTX 2070 memory bandwidth.
- **[NVIDIA, A100 data sheet](https://www.nvidia.com/content/dam/en-zz/Solutions/Data-Center/a100/pdf/nvidia-a100-datasheet-us-nvidia-1758950-r4-web.pdf)** · PDF. PCIe and SXM memory variants, INT8 and FP16 columns.
- **[NVIDIA, Form 10-Q for October 2022](https://www.sec.gov/Archives/edgar/data/1045810/000104581022000166/nvda-20221030.htm)** · Web page. Search A800 for then-current licensing treatment.
- **[NVIDIA, October 2023 Form 8-K](https://www.sec.gov/Archives/edgar/data/1045810/000104581023000221/nvda-20231023.htm)** · Web page. A800 and other models subject to immediate license requirements.
- **[NVIDIA, H100](https://www.nvidia.com/en-us/data-center/h100/)** · Web page. Memory and configuration for SXM.
- **[NVIDIA, HGX hardware table](https://docs.nvidia.com/reference-architectures/hgx-ai-factory-h100-h200-b200/components.html)** · Web page. Table 1. Distinguish each processor's bandwidth from system totals.
- **[AMD, Instinct MI325X](https://www.amd.com/en/products/accelerators/instinct/mi300/mi325x.html)** · Web text. Peak memory bandwidth in the product specifications.
- **[NVIDIA, December 10, 2025](https://blogs.nvidia.com/blog/optional-data-center-fleet-management-software/)** · Web page. Customer-installed fleet software and monitoring.
- **[NVIDIA, November 30, 2026](https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs)** · Web page. Fleet Intelligence, planned requirement for some customers and on-site checks.
- **[AMD, November 4, 2026 Form 10-Q](https://ir.amd.com/financial-information/sec-filings/content/0000002488-26-000191/0000002488-26-000191.pdf)** · PDF. PDF p. 46. Compare the statement of MI308 shipments with the conditions of MI325 licenses.
- **[NVIDIA, October 25, 2026 Form 10-Q, PDF](https://s201.q4cdn.com/141608511/files/content_files/5ee35d28-005e-4c9f-81b8-f84d23cec374.pdf)** · PDF. Printed pp. 30 and 51. Revenue, shipment limits and controlled products.
- **[NVIDIA, same 10-Q on EDGAR](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm)** · Web text. Filing text. Search H200 and H20 separately.
- **[Jensen Huang, House interview of December 1](https://democrats-foreignaffairs.house.gov/wp-content/uploads/2026/12/HFAC-SCC-HUANG-TI-TRANSCRIPT_Redacted.pdf_6029.pdf)** · PDF. Pp. 106–107 on DeepSeek and p. 241, lines 8–17 on diversion.
- **[House Foreign Affairs Committee, November 19](https://foreignaffairs.house.gov/news/press-releases/chairman-brian-mast-exercises-legislative-authority-to-publicly-release-ai-chip-license-information-for-china)** · Web page. Public release decision for the Commerce records.
- **[House committee disclosure summary](https://democrats-foreignaffairs.house.gov/wp-content/uploads/2026/11/11.19.26-ECRA-Information-Disclosure-HFAC-Summary.pdf)** · PDF. Two pages. Scope of products in note i, warnings on applications, company groupings.
- **[BIS license decisions released by the House](https://democrats-foreignaffairs.house.gov/wp-content/uploads/2026/11/11.19.26-ECRA-Information-Disclosure-of-BIS-License-Decisions.pdf)** · PDF. Four-page table. Units and statuses as of May 11. Row numbering in the transcription restarts on each page.
- **[Tencent Holdings, Form 2 on HKEX, CS20260114E00530](https://di.hkex.com.hk/di/NSForm2.aspx?fn=CS20260114E00530&lang=EN&pn=Tencent+Holdings+Limited&sa1=pl&sa2=np&sced=18%2F09%2F2026&scpid1=16126&scpid2=527996&scpid3=2&scsd=18%2F09%2F2025&src=Main)** · Web page. Event of December 30, 2025. Fields 7–9 and 22, controlling persons, addresses, incorporation and control percentages.
- **[Tencent Holdings, amended Form 2 on HKEX, CS20261102E00309](https://di.hkex.com.hk/di/NSForm2.aspx?cid=2&cn=1&corpn=Beijing+Yunji+Technology+Co.%2C+Ltd.++-+H+Shares&ed=03%2F11%2F2026&fn=CS20261102E00309&lang=EN&sa1=cl&sa2=an&sa2p=1&sced=03%2F11%2F2026&scsd=03%2F11%2F2025&sd=03%2F11%2F2025&sid=519177&src=Main&srchCorpName=Beijing+Yunji+Technology+Co.%2C+Ltd.+-+H+Shares)** · Web page. Event of October 21, 2026. Field 22. Use this amendment to CS20261026E00352.
- **[Tencent Holdings, 2025 annual report](https://static.www.tencent.com/uploads/2026/04/09/62d786fcf3d3c8cb7e54791ee95439ac.pdf)** · PDF. Corporate information, printed p. 2, PDF p. 3. Group head office in Shenzhen.
- **[June 10 notice of §1260H designations](https://www.federalregister.gov/documents/full_text/html/2026/06/10/2026-11571.html)** · Web page. Look up the four corporate groups named in the House summary. The list is later than the snapshot.

## Chinese military customers and equipment

- **[Military procurement, two servers for training](https://www.plap.mil.cn/freecms/site/juncai/ggxx/info/2023/8a1d04df8c6d8cd4018c7ad0365d0d31.html)** · Indexed text. Dec. 21, 2023. A preliminary HGX A800 specification. The page flags corrections.
- **[Military procurement, 2024-YK01-W1243](https://www.plap.mil.cn/freecms/site/juncai/ggxx/info/2024/8a1d00269087fd790190c86956b94164.html)** · Indexed text. July 22, 2024. Compare graphics cards and planned capacity for expansion.
- **[Government procurement, 2024-YK01-W1243](https://www.ccgp.gov.cn/cggg/dfgg/gkzb/202411/t20241111_23591028.htm)** · Indexed text. Nov. 11, 2024. Matching solicitation, quantity and price ceiling.
- **[Newsweek on Data Abyss records, republished by AOL](https://www.aol.com/articles/exclusive-china-sought-nvidia-chips-120116000.html)** · Web page. Dec. 22, 2026. Mixed set of tenders and contracts, including installation.
- **[The Washington Post on Malan Air Base](https://www.washingtonpost.com/world/2026/12/16/chinas-military-sought-banned-nvidia-chips-shadowy-air-base-records-show/)** · Web text. Dec. 16, 2026. Two H100 requests and the limits of geographic attribution.
- **[PLA portal, June 14, 2024](https://www.plap.mil.cn/freecms/site/juncai/ggxx/info/2024/8a1d048d900c39d9019010d7e5942e39.html)** · Web text. Proposed Ascend 910 purchase and notice status.
- **[PLA portal, October 10, 2024](https://www.plap.mil.cn/freecms/site/juncai/ggxx/info/2024/8a1d02e9923ca38301927403634f24da.html)** · Indexed text. 2024-JK11-W1097, item 3. Proposed airborne modules.
- **[PLA portal, April 18, 2025](https://www.plap.mil.cn/freecms/site/juncai/ggxx/info/2025/8a1d04b695320c3701963c50c05b0061.html)** · Indexed text. 2025-YDKWLX-F9005, sections III through V. Four offers and one provisional selection.
- **[PLA portal, April 9, 2025](https://www.plap.mil.cn/freecms/site/juncai/ggxx/info/2025/8a1d04b695320c370196149acc3e2d3f.html)** · Indexed text. 2025-YDKWLX-F9005. Request for quotations, Jetson development kits.
- **[PLA portal, June 26, 2026](https://www.plap.mil.cn/freecms/site/juncai/ggxx/info/2026/8a1d04a39d897f6e019efde4243c4af4.html?channel=a2399540-ac44-4c68-a612-9bdbdb3634e5&noticeType=59)** · Web text. Preliminary specification, alternative server configurations and note 1.
- **[CSET, Silicon Twist](https://cset.georgetown.edu/wp-content/uploads/CSET-Silicon-Twist-1.pdf)** · PDF. PDF pp. 9–11 and Table 2. Sample of PLA contract awards.
- **[Strider, The Alice Huang Network](https://striderintel.com/wp-content/uploads/2026/12/Alice-Huang-Network-Report.pdf)** · PDF. P. 8 and endnote 8. Counts of requests and the restricted subset.
- **[The Wall Street Journal via To Vima](https://www.tovima.com/wsj/the-chinese-military-has-developed-an-insatiable-appetite-for-nvidia-chips/)** · Web page. December 16 account of CSET's data-center request count.
- **[CBS News on PLA procurement](https://www.cbsnews.com/news/nvidia-ai-chips-china-military/)** · Web page. March 2025 bid involving imagery of the northern Philippines.
- **[U.S.–China Commission, 2026 report, chapter 2](https://www.uscc.gov/sites/default/files/2026-11/Chapter_2--U.S.-China_Security_and_Foreign_Affairs_Year_in_Review.pdf)** · PDF. PDF pp. 19 and 43. Notes 103–105 distinguish exercises, processor requests and data constraints.
- **[China Central Television, republished by Xinhua](https://www1.xinhuanet.com/politics/20260805/e7c7c85841d94b519d586aecb3e4a13d/c.html)** · Web page. August 5, 2026. Episode 6, the account of Yang Zhimou's team, one of the sources in note 103.
- **[McFaul and Bresnick, Emerging Technology Observatory](https://etoblog.substack.com/p/the-national-security-case-for-limiting)** · Web page. April 20, 2026. H100 purchase request and a separate computing service request.
- **[CSET, China's Military AI Wish List](https://cset.georgetown.edu/wp-content/uploads/CSET-Chinas-Military-AI-Wish-List.pdf)** · PDF. PDF pp. 5, 13, 20. Scope and reported undersea applications.
- **[Reuters via Investing.com, January 2024](https://www.investing.com/news/stock-market-news/exclusivechinas-military-and-government-acquire-nvidia-chips-despite-us-ban-3274170)** · Web page. Contrast the outcomes for the universities with the Wuxi bids.
- **[John Costello, WireScreen](https://webflow.wirescreen.ai/research/gpu-procurement-report)** · Web page. June 1, 2026 public summary. The full gated report is outside this review.
- **[Reuters via The Straits Times, November 11](https://www.straitstimes.com/world/pla-linked-chinese-university-bought-nvidia-h200-chips-despite-us-blacklist-records-show)** · Web page. Northwestern Polytechnical University, the management school and separate computing contracts.
- **[National University of Defense Technology](https://english.nudt.edu.cn/nav/About/index.htm)** · Web page. The university's account of its mission and background.
- **[Chinese government on NUDT's anniversary](https://english.www.gov.cn/news/202309/01/content_WS64f1a0abc6d0868f4e8df01f.html)** · Web page. The school's military education role.
- **[Wang and colleagues, YOLO-UIR](https://mdpi-res.com/d_attachment/drones/drones-09-00479/article_deploy/drones-09-00479.pdf)** · PDF. Drones, 2025. P. 11 and pp. 20–21. Equipment, runtime setup and Table 5.
- **[CGAQ-DETR radar imagery research](https://mdpi-res.com/d_attachment/remotesensing/remotesensing-17-03254/article_deploy/remotesensing-17-03254.pdf)** · PDF. Remote Sensing, 2025. Hardware and Tables 4 and 5 on pp. 15–18.
- **[PLA Daily, April 22, 2026](https://www.81.cn/yw_208727/16456458.html)** · Web page. Original Chinese account of a battalion collecting and labeling radar data.
- **[Hanna Dohmen, testimony to the U.S.-China Commission](https://www.uscc.gov/sites/default/files/2025-02/Hanna_Dohmen_Testimony.pdf)** · PDF. February 6, 2025, p. 7. Military access, prioritization and substitution.

## DeepSeek and direct military applications

- **[Anthropic, February 23, 2026](https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks)** · Web page. Company attribution and exchange counts, with a separate DeepSeek subsection.
- **[White House science and technology office, NSTM-4](https://www.whitehouse.gov/wp-content/uploads/2026/04/NSTM-4.pdf)** · PDF. April 23, 2026, first page. Scope of the government's assessment of unauthorized extraction.
- **[Reuters on the State Department warning, via Investing.com](https://www.investing.com/news/stock-market-news/exclusiveus-state-dept-orders-global-warning-about-alleged-ai-thefts-by-deepseek-other-chinese-firms-4637543?ampMode=1)** · Web text. April 2026. Response from the Chinese embassy in Washington.
- **[DeepSeek-V3 technical report](https://arxiv.org/pdf/2412.19437)** · PDF. Training stages and exclusions on p. 5, cluster size on p. 11.
- **[DeepSeek-R1 paper](https://arxiv.org/pdf/2501.12948)** · PDF. Model lineage and release, PDF pp. 2 and 6.
- **[House China committee letter to Commerce](https://chinaselectcommittee.house.gov/sites/evo-subsites/selectcommitteeontheccp.house.gov/files/evo-media-document/letter-to-doc-nvidia-deepseek-pla-use_final.pdf)** · PDF. Jan. 28, 2026. Military evidence in footnotes 2–3 and technical assistance on p. 3.
- **[Cheung and Lau, China Brief, Oct. 31, 2025](https://jamestown.org/wp-content/uploads/CB-V-25-Issue-20-October-31.pdf)** · PDF. See pp. 26–28 on military use, technical difficulties and limits.
- **[China News Service interview with Wang Yongqing](https://www.chinanews.com.cn/sh/2025/05-02/10409564.shtml)** · Web page. May 2, 2025. The two systems are discussed in successive paragraphs. Search for “Deep Seek”.
- **[Xi’an Technological University, May 14, 2025](https://www.xatu.edu.cn/info/1033/10148.htm)** · Web text. Opening sentences in the university announcement about generating scenarios.
- **[Reuters, republished in The Indian Express](https://indianexpress.com/article/technology/tech-news-technology/robot-dogs-and-ai-drone-swarms-how-china-could-use-deepseek-for-an-era-of-war-10329085/)** · Web page. Oct. 2025. Military procurement and the 10,000 scenarios claim.

## Diversion, court records and the earlier hardware change

- **[United States v. Hsu, plea agreement](https://www.justice.gov/usao-sdtx/media/1420176/dl?inline=)** · PDF. Southern District of Texas, 4:25-cr-00510, document 33, pp. 12–13.
- **[Justice Department on Operation Gatekeeper](https://www.justice.gov/opa/pr/us-authorities-shut-down-major-china-linked-ai-tech-smuggling-network)** · Web page. Plea dates, dollar amount and mixed attempted and completed transactions.
- **[Shao superseding indictment](https://www.justice.gov/sites/default/files/2026-12/shao_indictment.pdf)** · PDF. Printed pp. 3–5, paragraphs 6–9 and footnote 2. Allegations only.
- **[Southern District of New York, December 8](https://www.justice.gov/opa/pr/three-defendants-charged-superseding-indictment-conspiring-divert-us-technology-china)** · Web page. Prosecutors' account of the superseding charges.
- **[Commerce, December 2026 Entity List action](https://www.federalregister.gov/documents/full_text/html/2026/12/22/2026-26009.html)** · Web page. Effective date and PT Megaspeed International Indonesia.
- **[Federal Register, 80 FR 8524](https://www.govinfo.gov/content/pkg/FR-2015-02-18/pdf/2015-03321.pdf)** · PDF. February 2015. Original listing and basis, second PDF page.
- **[Federal Register, 84 FR 29371](https://www.govinfo.gov/content/pkg/FR-2019-06-24/pdf/2019-13245.pdf)** · PDF. June 2019. P. 29372, NUDT and the types of simulation.
- **[NUDT, profile of the Yinhe Feiteng team](https://www.nudt.edu.cn/kxyj/kydt/31f6bbf5056c4be5b5483d9690f38dd1.htm)** · Web page. January 29, 2026. Section 01 on replacement of a flight-control chip and subsequent processor families.
- **[TOP500 technical report on Tianhe-2A](https://www.top500.org/news/tianhe-2-supercomputer-being-upgraded-to-95-petaflops/)** · Web page. September 19, 2017. Original plan for accelerator replacement.
- **[Jack Dongarra, Report on the Tianhe-2A System](https://icl.utk.edu/files/publications/2017/icl-utk-970-2017.pdf)** · PDF. September 24, 2017. PDF p. 14, expected schedule and development time.
- **[TOP500 system history, Tianhe-2A](https://www.top500.org/system/177999/)** · Web page. Compare Rmax, processor and accelerator columns for November 2017 and June 2018.
- **[United States v. Cadence Design Systems, agreement](https://www.justice.gov/usao-ndca/media/1409241/dl?inline=)** · PDF. Northern District of California, 5:25-cr-00217, document 2, pp. 3, 24, 28 and 31.
- **[Justice Department on Cadence](https://www.justice.gov/usao-ndca/pr/cadence-design-systems-agrees-plead-guilty-and-pay-over-140-million-unlawfully)** · Web text. Scope of the admissions, university and export count.

## Iran, the satellite records and U.S. deaths

- **[Chinese Foreign Ministry, July 11, 2026](https://www.fmprc.gov.cn/eng/wjb/zzjg_663340/yzs_663350/xwlb_663352/202607/t20260713_11980494.html)** · Web page. Sixty-fifth anniversary of the China–DPRK treaty.
- **[U.S.-China Commission, 2025 report, chapter 3](https://www.uscc.gov/annual-report/2025/chapter-3-axis-of-autocracy)** · Web page. Types of cooperation and limits to alliance commitments.
- **[The New York Times via The Philadelphia Inquirer](https://www.inquirer.com/news/nation-world/us-chips-iran-drones-nvidia-amd-smuggling-china-huang-lutnick-trump-20261222.html)** · Web page. December 22, 2026. Unnamed officials on drone recoveries, processors and destinations.
- **[Ukrainian military intelligence, Shahed-136](https://gur.gov.ua/en/content/warsanctions-rozkryvaie-nachynku-modernizovanoho-shahed136-vyrobnytstva-iranu-z-kameroiu-ta-shtuchnym-intelektom)** · Indexed text. MS-series aircraft recovered in Ukraine, June 2025.
- **[Sen. Jim Banks, December 3, 2026](https://www.banks.senate.gov/news/press-releases/sen-banks-presses-nvidia-ceo-jensen-huang-at-senate-banking-committee-hearing-on-ai-export-controls/)** · Web page. Statement on questions put to NVIDIA's CEO at Senate Banking.
- **[CNBC, December 3 report as reproduced by HUE Legacy Ventures](https://huelv.com/newsroom/87317-nvidia-s-chips-helped-train-a-chinese-satellite-s-ai-then-iran-used-it-to)** · Web page. Satellite, Tesari, NVIDIA's response and the attribution of a 90% share. The reproduction links to CNBC.
- **[Treasury, May 8, 2026 list changes](https://ofac.treasury.gov/recent-actions/20260508_33/)** · Web page. Look for the before-and-after Chang Guang entries and their registration code.
- **[U.S. government editorial, May 11, 2026](https://editorials.voa.gov/a/holding-china-accountable-for-support-of-iran/8148868.html)** · Web page. Account of State Department findings about Iran and the Houthis.
- **[U.S.-China Commission, timeline on Iran](https://www.uscc.gov/research/enabling-iran-timeline-chinas-role-during-and-after-operation-epic-fury)** · Web page. May 8 entry on operations and imagery. The commission renders the name as Chuang Guang.
- **[Chang Guang, draft prospectus in Chinese](https://pdf.dfcfw.com/pdf/H2_AN202212231581331189_1.pdf)** · PDF. PDF pp. 41 and 166. Registration and military imagery detection.
- **[Capital Online, Wenchang venture proposal, February 9, 2022](https://static.cninfo.com.cn/finalpage/2022-02-09/1212325698.PDF)** · PDF. Disclosure 2022-027, pp. 1, 3 and 5. Partners, capital split and name of the center.
- **[Capital Online, annual report for 2025](https://static.cninfo.com.cn/finalpage/2026-03-20/1225019832.PDF)** · PDF. PDF pp. 277–278. Group composition. The 60% entry is in the indirect column (间接).
- **[People's Daily, December 8, 2025](https://www.gjbmj.gov.cn/n1/2025/1208/c409080-40619215.html)** · Web page. Project manager Zou Guansheng on the three Wenchang satellites and Jilin-1.
- **[People's Daily, November 29, 2026](https://paper.people.com.cn/rmrb/pc/attachement/202611/29/f9abc388-9180-4197-be63-725429901701.pdf)** · PDF. Printed p. 3, second column, Ye Shiyang on image processing. Search for 叶世阳.
- **[CGEarthEye, company-affiliated preprint](https://arxiv.org/pdf/2507.00356)** · PDF. PDF pp. 1, 10, 16–17, 22, 24. Tables 2, 7, 11 and 12.
- **[Financial Times via The Irish Times](https://www.irishtimes.com/world/middle-east/2026/04/15/iran-used-chinese-spy-satellite-to-target-us-bases/)** · Web page. April 15 reporting on TEE-01B, Iranian documents and imagery.
- **[Chinese Embassy in the UK](https://gb.china-embassy.gov.cn/eng/PressandMedia/Spokepersons/202604/t20260417_11893615.htm)** · Web page. April 17 response to the satellite story.
- **[The Earth Eye, satellite products](https://www.teesat.com/en/product/)** · Indexed text. Company description of TEE-01B and its constellation.
- **[Kharon on China's commercial launch providers](https://www.kharon.com/brief/china-space-military-intelligence-iran-russia-rocket-satellite)** · Web page. Distinguishes commissioning the satellite from building it.
- **[French Institute of International Relations](https://www.ifri.org/en/memos/toward-space-based-intelligence-all-case-spring-2026-iranian-strikes)** · Web text. Account of TEE-01B, ground infrastructure and uncertainty about image sources.
- **[Capital Online, investor relations record in Chinese](https://static.cninfo.com.cn/finalpage/2025-02-09/1222495045.PDF)** · PDF. February 2025. Answer to Q1 on p. 2. Inference versus training and third-party capacity.
- **[Justice Department, Sadeghi conviction](https://www.justice.gov/opa/pr/massachusetts-man-convicted-violating-us-sanctions-against-iran)** · Web page. July 2026. Navigation equipment at Tower 22 and the offenses of conviction.
- **[ABC News on the casualty count](https://abcnews.com/US/pentagon-quietly-updates-categorizes-iran-war-casualties/story?id=135101765)** · Web page. July 26, 2026. Why the Pentagon reports two series for events in the Iran war.
- **[DCAS, Operation Epic Fury by category](https://dcas.dmdc.osd.mil/dcas/app/conflictCasualties/oefu/byCategory)** · Web page. Dec. 21, 2026. Army killed in action and died of wounds.
- **[DCAS, Operation Epic Fury by month](https://dcas.dmdc.osd.mil/dcas/app/conflictCasualties/oefu/byMonth)** · Web page. Dec. 21, 2026. Match the March row with the year total.
- **[DCAS, Operation Epic Fury names](https://dcas.dmdc.osd.mil/dcas/app/conflictCasualties/oefu/namesOfFallen)** · Web page. Dec. 21, 2026. Both pages of the roster, including the six deaths in Port Shuaiba.
- **[DCAS, Overseas Operations by category](https://dcas.dmdc.osd.mil/dcas/app/conflictCasualties/oo/byCategory)** · Web page. Dec. 21, 2026. Compare hostile deaths with the separate non-hostile and pending categories.
- **[DCAS, Overseas Operations by month](https://dcas.dmdc.osd.mil/dcas/app/conflictCasualties/oo/byMonth)** · Web page. Dec. 21, 2026. July hostile deaths and two December entries in a different column.
- **[DCAS, Overseas Operations names](https://dcas.dmdc.osd.mil/dcas/app/conflictCasualties/oo/namesOfFallen)** · Web page. Dec. 21, 2026. Eight names, including all four Army deaths in July.
- **[Daily Compilation of Presidential Documents, DCPD202600160](https://www.govinfo.gov/content/pkg/DCPD-202600160/html/DCPD-202600160.htm)** · Web page. Editorial note to the March 9 remarks, search Port Shuaiba for the six names.
- **[U.S. Army Reserve, updated casualty notice](https://innovation.army.mil/News/Article-View/Article/4421439/update-immediate-release-fallen-heroes/)** · Indexed text. Five names for Port Shuaiba, March 1, 2026.
- **[Defense Department, Jeffrey O’Brien](https://www.war.gov/News/Releases/Release/Article/4421430/dow-identifies-army-casualty/)** · Indexed text. Fifth name also included in the Army Reserve update on the Kuwait attack.
- **[Defense Department, Robert Marzan](https://www.war.gov/News/Releases/Release/Article/4430996/dow-identifies-army-casualty/)** · Indexed text. March 11, 2026. Identification of the sixth soldier killed in the Kuwait attack.
- **[Sen. Richard Blumenthal, letter and attachments](https://www.blumenthal.senate.gov/imo/media/doc/20261115_letter_from_blumenthal_to_sec_hegsethpdf1.pdf)** · PDF. Nov. 15, 2026. See PDF pp. 6 and 13 for the source of the allegations about force protection.
- **[CBS News, account of the Army inquiry](https://www.cbsnews.com/news/pentagon-report-kuwait-iran-drone-strike-that-killed-6-soldiers/?intcid=CNR-01-0623)** · Web page. Investigators’ assessment of the precautions at Port Shuaiba and competing testimony.
- **[Army Space and Missile Defense Command, March 9](https://www.army.mil/article/290942)** · Web page. Benjamin Pennington's unit, dates, location and attribution to Iran.
- **[Defense Department, Benjamin Pennington](https://www.war.gov/News/Releases/Release/Article/4428396/dow-identifies-army-casualty/)** · Indexed text. Wounds on March 1 in Saudi Arabia and death on March 8.
- **[Congressional Research Service, Jordan, RL33546](https://www.everycrsreport.com/files/2026-10-20_RL33546_6a56d5a3f8ac68553b491d9ba8afa38572908278.pdf)** · PDF. Oct. 20, 2026. Iranian missile strike and three deaths, PDF pp. 2 and 4. Copy from EveryCRSReport.
- **[Army, transfer of four soldiers’ remains](https://www.army.mil/article/294063/nations_leaders_honor_the_fallen_during_dignified_transfer)** · Web page. July 2026. Attack and initial death dates. Compare with the later DCAS roster.
- **[Army, death of Michael Swinton](https://www.army.mil/article-amp/294025/dow_announces_death_of_usasmdc_soldier_in_iraq)** · Web page. Role of the downed aircraft and the July 19 date.
- **[Air & Space Forces Magazine, four Americans killed](https://www.airandspaceforces.com/2-americans-killed-one-missing-as-iran-attacks-u-s-base-in-jordan/)** · Web page. Early Central Command account covering both the Jordan missile strike and the detonation in Iraq.
- **[Sen. Angus King, December 10, 2026](https://www.king.senate.gov/newsroom/press-releases/king-army-report-on-deadly-iranian-drone-strike-meaningless-for-drawing-no-conclusions)** · Web page. Description of the Army inquiry and deaths in Kuwait.

## Russia and North Korea

- **[U.S. Treasury, December 12, 2023](https://home.treasury.gov/news/press-releases/jy1978)** · Web page. Chang Guang, Beijing Yunze and satellite imagery in Ukraine.
- **[Ukrainian military intelligence, V2U](https://gur.gov.ua/content/warsanctions-rozpakovka-novoho-rosiiskoho-udarnoho-bpla-v2u-zi-shtuchnym-intelektom.html)** · Indexed text. June 9, 2025. Chinese computer assembly and Jetson module.
- **[Ukrainian military intelligence, S-71](https://gur.gov.ua/content/warsanctions-u-novii-rosiiskii-raketi-monokhrom-vyiavyly-mikrokompiuter-nvidia-jetson-shcho-mozhe-svidchyty-pro-vykorystannia-shi.html)** · Web text. August 12, 2026. The assessment is conditional about AI use.
- **[Yle, MOT investigation, December 5, 2026](https://yle.fi/a/74-20260214)** · Web page. In Finnish. Russian customs analysis and independent limits of the hardware evidence.
- **[WireScreen on the Russia trade](https://webflow.wirescreen.ai/insights/the-malaysia-hong-kong-russia-chip-pipeline)** · Web page. November 24, 2026. Distinguish offers from completed sales.
- **[Hyuk Kim, 38 North](https://www.38north.org/2024/01/north-koreas-artificial-intelligence-research-trends-and-potential-civilian-and-military-applications/)** · Web page. Study highlight 2, a North Korean military simulation paper.
- **[South Korean Institute for National Security Strategy](https://www.inss.re.kr/publication/bbs/js_view.do?bbsId=js&nttId=41037918&page=1&searc=&searchCnd=100)** · Web page. Minjung Kim's Korean summary of Strategic Report 399 on North Korean AI.
- **[Minjung Kim, Strategic Report 399](https://www.inss.re.kr/common/download.do?atchFileId=F20260615153609490&fileSn=0)** · PDF. June 2026. PDF pp. 10–11 and note 23. The author's inference about a product spelling.
- **[Korean spoken accent identification](https://www.sciencepg.com/article/10.11648/j.sr.20251302.11)** · Web page. 2025. §2.4 names the GeForce RTX 2070 in training.
- **[Tracking players in soccer videos](https://www.sciencepg.com/article/10.11648/j.sr.20251304.15)** · Web page. 2025. §6.3 actually prints RTL 2070.
- **[A fast acoustic model for text-to-speech synthesis](https://www.sciencepg.com/article/10.11648/j.ajnna.20251101.13)** · Web page. 2025. §3.1 identifies the P100 for training and the phone for inference.
- **[Incremental text-to-speech synthesis](https://www.sciencepg.com/article/10.11648/j.ajetm.20251006.11)** · Web page. 2025. §3.1 also identifies a training GPU and a different inference device.
- **[KBS, June 16, 2026](https://world.kbs.co.kr/service/news_view.htm?Seq_Code=202204&id=IK&lang=e)** · Web page. Report on a South Korean review of chips used by North Korean researchers.

## Scale and estimates

- **[CSIS, The First Battle of the Next War](https://csis-website-prod.s3.amazonaws.com/s3fs-public/publication/230109_Cancian_FirstBattle_NextWar.pdf?VersionId=XlDrfCUHet8OZSOYW_9PWx3xtc0ScGHn)** · PDF. Base case setup, PDF p. 8. Personnel estimates, printed pp. 119–120, PDF pp. 125–126.
- **[Pilz and Khan, A US-China Net Assessment in AI Compute](https://techstatecraft.org/compute)** · Web page. December 2026. Appendix G, pathway E and policy options 10–11.
- **[2430 Group, Arming Our Adversaries](https://static1.squarespace.com/static/6572026973c5981bbe67fcc5/t/67be429a39540c78bfb06615/1740522139702/ARMING%2BOUR%2BADVERSARIES_%2BTHE%2BINADEQUACY%2BOF%2BUS%2BCHIP%2BCONTROLS%2B%281%29.pdf)** · PDF. February 2025. Read the introduction against the drone-component study on pp. 3–5.

---

[Previous · American lives](lives.md) &nbsp; · &nbsp; [Return to overview](README.md)
