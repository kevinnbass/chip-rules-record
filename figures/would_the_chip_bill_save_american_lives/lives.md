# How many American lives?

[Overview](README.md) · [Documents](sources.md)

[Comparison](#set-the-comparison-before-counting) · [Single strike](#an-estimate-for-a-small-conflict) · [Taiwan](#how-large-an-effect-would-it-take-in-a-taiwan-war-game) · [Missing evidence](#where-a-forecast-breaks-down) · [War risk](#a-second-question-concerns-the-probability-of-war) · [Reassessment](#what-would-change-this-judgment)

**No defensible numerical forecast emerges from these records.** Zero additional deaths prevented is compatible with the evidence. So is a benefit if a supply interruption changes an operation. The documents do not establish a positive minimum, a likely value, or a useful upper limit for the bill. Two narrower counts can be made. One concerns evidence about previous deaths, the other a particular license test. Neither is a forecast.

The outcome here is deaths of U.S. military personnel across the services, including Army soldiers. Wounded personnel, equipment losses, allied and civilian deaths are separate outcomes. No estimate here credits broader civilian innovation.

## Set the comparison before counting

For the direct effect, hold fixed the decision to fight, the forces present at the outset and the period being measured. Compare deaths with **existing rules and enforcement** to deaths with **those rules plus the additional effects of S. 6088**. Allow both sides to adapt to changes in chip supply. Subtract the second number from the first. A positive result is lives saved. A negative one is additional deaths.

A counterfactual with unrestricted American chip sales answers a different question. [Hsu's guilty plea](https://www.justice.gov/usao-sdtx/media/1420176/dl?inline=#page=12) shows that enforcement operated before the bill. The [November rule](https://www.federalregister.gov/documents/full_text/html/2026/11/19/2026-23529.html) already addresses some foreign data centers. Even a new seizure under a strengthened regime would require us to ask whether existing enforcement would have caught it.

| What can be counted? | Answer | Reason |
|:---|:---|:---|
| Hostile deaths in the [two 2026 series](partners.md) that the records trace to a smuggled U.S. AI chip | **0 established among 11** | The accounts identify an incident for each soldier. A verified link to a particular smuggled chip and a fatal outcome is missing. |
| Chips in the [May approvals](licenses.md) caught by the new upper-tier denial solely on product grounds and a China destination | **0 of 879,868** | Commerce places the two disclosed products below both thresholds. Other provisions can matter. |
| Future U.S. military deaths averted by better controls on smuggling, access, fabrication or model theft | **Unidentified** | The evidence does not measure how often a changed transfer alters a military outcome that would otherwise be fatal. |

## An estimate for a small conflict

Use the [eleven individual cases](data/incidents.tsv) as a scale for a **future** episode with the same pattern of losses. This is deliberately narrow. The six deaths at Port Shuaiba followed one strike. The death in Iraq followed the downing of an aircraft. The three deaths in Jordan followed a missile strike. The Saudi death notice leaves the weapon unspecified.

Suppose the only change the bill can make in that episode is to prevent an attack like the one at Shuaiba. Assume six deaths if it succeeds, none if prevented and no replacement attack. The expected benefit is **six times the probability that this law makes the difference**. Saving one life on average would require that the new rules alone prevent the attack in one out of six such episodes, about **16.7%**. Even total prevention could save at most six in this example. If the mission relies on an embedded module unaffected by §§2 and 4, existing training and unchanged enforcement, the direct effect in this example is **zero**.

The six deaths are tied to one event. Treating them as six independent trials would exaggerate the information available. The [incident record](partners.md) supplies neither the probability that a covered processor was necessary nor the probability that the new law would have denied it. The zero-to-six span describes only the chosen example. Expanding the claim to effects on missiles, intelligence services, drone disposal or the probability of war requires other assumptions.

## How large an effect would it take in a Taiwan war game?

For scale, the [Center for Strategic and International Studies' 2023 study](https://csis-website-prod.s3.amazonaws.com/s3fs-public/publication/230109_Cancian_FirstBattle_NextWar.pdf?VersionId=XlDrfCUHet8OZSOYW_9PWx3xtc0ScGHn#page=8) modeled a **2026** amphibious invasion of Taiwan. The researchers played their base scenario three times. They estimated U.S. personnel losses from ships and aircraft lost. The game did not directly track individual casualties. In the base case, the authors report an average of **6,960 casualties**, including **about 3,200 killed** in roughly three weeks. The calculation omits some fighting, including in the South China Sea. [Printed pp. 119–120 and Figure 11, PDF pp. 125–126](https://csis-website-prod.s3.amazonaws.com/s3fs-public/publication/230109_Cancian_FirstBattle_NextWar.pdf?VersionId=XlDrfCUHet8OZSOYW_9PWx3xtc0ScGHn#page=125)

This is a way to picture the scale of a conflict. The simulation predates the bill and did not test it. The 3,200 is neither a prediction for the next war nor the number of deaths exposed to an AI-dependent system. Using that scale, divide the proposed number of lives saved by 3,200.

| Proposed reduction in U.S. deaths in one such conflict | Required net reduction across all 3,200 deaths | If only a tenth of those deaths were reachable, reduction needed within that tenth |
|---:|---:|---:|
| 1 | 0.03125% | 0.3125% |
| 10 | 0.3125% | 3.125% |
| 100 | 3.125% | 31.25% |

The last column is a **sensitivity test**. One tenth is a round illustration, with no empirical weight. If only 32 of the 3,200 deaths were exposed to capabilities this law could change, even perfectly preventing all 32 would fall short of 100. If no relevant capability changed in time, the direct benefit for that conflict would be zero. A large battle makes even a small relative effect important. It does not make that effect likely. [Arithmetic and assumptions](data/recalculate.py)

**Run the calculation in the other direction.** Suppose the policy reduced deaths within the affected group by 10% and changed nothing outside it. If the group accounted for 32 of the 3,200 baseline deaths, the arithmetic gives **3.2 fewer deaths on average**. With 320 in the group, the result is **32 fewer**. A 10% increase within that second group would instead mean **32 additional deaths**. These examples describe separate assumptions. They do not define the endpoints of an estimated range.

Fractional results describe averages across repeated conflicts. The hypothetical 10% is the change in deaths **after** enforcement, changes in military computing, substitution and any resulting change in operations. It is not a change in shipments, training time, or a model's accuracy score. A system whose performance is unchanged gives zero benefit through that channel.

## Where a forecast breaks down

Consider one military operation. A death can be prevented through the chip channel only if the bill changes access, that change matters for the mission despite substitutes, and the change in the mission prevents an American death. Apply those conditions in order. For example, the relevant substitution rate is the rate **among military users whose access the bill changes**, not the rate among all chip buyers. Several systems may contribute to one death. Count that outcome once.

| Missing measurement | A record that would help | What we have instead |
|:---|:---|:---|
| How often does the bill change a delivery or computing service? | Matched cases under the old and new rules, including decisions, user checks, delays, alerts and recoveries | [Applications](https://democrats-foreignaffairs.house.gov/wp-content/uploads/2026/11/11.19.26-ECRA-Information-Disclosure-of-BIS-License-Decisions.pdf), [an admitted shipment](https://www.justice.gov/usao-sdtx/media/1420176/dl?inline=#page=12) and [new duties](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/pdf/BILLS-119s6088enr.pdf#page=16) |
| How often does that leave the military short of usable computing power at a deadline? | Inventory, actual use, preferential allocation, replacement results and time to resume the same job | [Requests](https://striderintel.com/wp-content/uploads/2026/12/Alice-Huang-Network-Report.pdf#page=8), [published research runs](https://mdpi-res.com/d_attachment/drones/drones-09-00479/article_deploy/drones-09-00479.pdf#page=20) and [substitution arguments](https://www.uscc.gov/sites/default/files/2025-02/Hanna_Dohmen_Testimony.pdf#page=7) |
| How much does the shortfall impair a mission? | Comparable trials against realistic opposition, with and without the computing capacity in question | [A measured laboratory accuracy difference](https://arxiv.org/pdf/2507.00356#page=17) and [a battalion's account of data quality](https://www.81.cn/yw_208727/16456458.html) |
| Does the impaired mission reduce deaths? | Incident or exercise records connecting the affected output to a decision, outcome and credible alternative | [Recovered equipment](https://www.inquirer.com/news/nation-world/us-chips-iran-drones-nvidia-amd-smuggling-china-huang-lutnick-trump-20261222.html), [known deaths](https://www.justice.gov/opa/pr/massachusetts-man-convicted-violating-us-sanctions-against-iran) and [a conflict simulation](https://csis-website-prod.s3.amazonaws.com/s3fs-public/publication/230109_Cancian_FirstBattle_NextWar.pdf?VersionId=XlDrfCUHet8OZSOYW_9PWx3xtc0ScGHn#page=125) in different settings |

One superficially tempting number comes from [Konstantin Pilz and Saif Khan, Appendix G, pathway E](https://techstatecraft.org/compute). For a **different** package of targeted controls they estimate 50% less smuggling, with a 25–75% range. Their options 10 and 11 combine restrictions on purchases inside the U.S. with mandatory location verification. [Section 4](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/pdf/BILLS-119s6088enr.pdf#page=13) permits inventories and other methods. Their number is a modeled supply assumption for a policy package. Multiplying 3,200 by 50% would quietly assume the same proportional change in **all American battle deaths**. Nothing in either study supports that step.

Some accounts speak directly of lives lost. For instance, the [2430 Group's 2025 report, pp. 2–5](https://static1.squarespace.com/static/6572026973c5981bbe67fcc5/t/67be429a39540c78bfb06615/1740522139702/ARMING%2BOUR%2BADVERSARIES_%2BTHE%2BINADEQUACY%2BOF%2BUS%2BCHIP%2BCONTROLS%2B%281%29.pdf#page=2) connects illicit trade with American deaths. Its quantitative work examines availability of 96 components of two Russian drone designs. A count of component listings cannot establish the fraction of American fatalities caused by a shortage or supply of data-center GPUs.

### A second question concerns the probability of war

American deaths in a given conflict and the risk of that conflict occurring are different. Over a fixed period, expected deaths from one conflict scenario equal its probability times the expected deaths if it occurs. One must compare both products, with and without the policy. An analysis of several scenarios also needs to handle overlap.

A loss of capability could discourage an attack. A government might instead respond to a perceived future loss of capability by acting sooner. These are possibilities. Neither the [House argument about casualties](https://www.govinfo.gov/content/pkg/CREC-2026-12-21/html/CREC-2026-12-21-pt1-PgH8119.htm) nor the [President's warning about national security](https://truthsocial.com/@realDonaldTrump/117860386332225859) gives a measured change in that probability. The fixed-conflict calculation above assigns neither effect to the bill.

## What would change this judgment?

The most valuable evidence would be a named operation where a newly denied delivery, interrupted service or delayed replacement caused a military unit to miss a deadline even after trying the best available alternative. Evidence of a comparable operation that succeeded on older or domestic hardware would push the other way. Either would be more informative than a larger national chip count.

[Section 5(e)](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/pdf/BILLS-119s6088enr.pdf#page=25) gives Congress a chance to obtain some of the missing evidence. The report should break out the military end user, legal authority used, action that was new, operational delay, and any substitute. It should also count cases in which the military completed the work anyway. A count of sanctions or site visits alone would leave the question about American lives open.

---

[Previous · Military partners](partners.md) &nbsp; · &nbsp; [Next · Documents](sources.md)
