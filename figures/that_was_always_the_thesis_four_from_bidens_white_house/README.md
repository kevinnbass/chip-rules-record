# Four people from Biden's White House now say what to do with America's lead over China: slow America down

![Jake Sullivan's sentence of 2022, cut from the White House page. Below it four rows, each with a name, the post in Biden's White House, the place, the day and the words, with "slow down" in color. The last and largest is Chris McGuire: "That was always the thesis."](CARD.png)

Between October 8 and December 2, 2026 four people who worked in President Biden's White House said in public that America should use its lead over China in AI to slow down at home. Three of them tie the lead to the export controls on chips. All four want it for safety and testing, and all four want America to stay ahead.

- **The tables:** [the statements](tables/the_statements.tsv), [every passage as heard, with its time](tables/read_on_the_sound.tsv), [what they said before](tables/what_they_said_before.tsv), [others of the same White House](tables/others_of_the_same_white_house.tsv).
- **The sources:** recordings, transcripts and pages, with addresses and hashes, in [sources.tsv](sources.tsv).
- **What it does not show:** that a chip rule says any of this, or that Congress was misled. See [LIMITS.md](LIMITS.md).

## The four

**Jake Sullivan**, national security adviser, 2021 to 2025, on October 8, 2026, [GZERO Media](https://www.youtube.com/watch?v=H6znKNSalF8), on stage at the GZERO Summit in London:

> I would say the United States, even without an agreement with China, should be taking steps to impose a degree of slowdown to buy some time to figure out the best way to regulate this unilaterally.

> We have a lead over China. That lead is somewhere on the order of seven months, but it's really probably larger than that, because much of the way China keeps pace is through distillation. So if we slow down, there will be some impact, at least some, on slowing them down as well. I would use that lead right now for safety.

Sullivan gives this as "my view on this", and does not name the chips in this passage.

**Thomas Wright**, senior director for strategic planning, National Security Council, 2022 to 2025, on October 21, 2026, [Brookings](https://www.youtube.com/watch?v=GouQ3mW9_To) ([automated transcript](https://www.brookings.edu/wp-content/uploads/2026/10/aiet_20261021_ai_midterms_transcript.pdf)):

> if we can think about strategically how to, how these chips are distributed, to deny them to China ... That will actually allow US companies to pace the frontier, to slow down, to do the adequate testing.

**Ben Buchanan**, White House special adviser for AI, 2023 to 2025, in a podcast published on November 21, 2026, [The Cognitive Revolution](https://www.cognitiverevolution.ai/spend-the-lead-on-safety-biden-ai-advisors-ben-buchanan-tantum-collins-on-the-fate-of-the-world/):

> we need to act quickly to reestablish an even larger lead than we have, and then we've got to slow down the United States to make sure we are spending that lead well.

In the same talk Buchanan says that the plan to deny China computing power, build a lead and spend it on safety was "the theory of the case" from "even before we showed up in the White House". That passage and Buchanan's work for Anthropic are on [a page of their own](../buchanan_deny_china_then_slow_down_the_united_states/).

**Chris McGuire**, deputy senior director for technology and national security, National Security Council, on November 24, 2026, [Pod Save America](https://audioboom.com/posts/8980845.mp3):

> But slowing China down gives us the ability to actually slow ourselves down more while also protecting ourselves. That was always the thesis.

And on December 2, 2026, [All In with Chris Hayes](https://feeds.simplecast.com/K5Wu8vub):

> But the Biden administration's approach and thinking on this was always, we need to have, we need to build this lead over China as much as possible. And then, at the right time, we spend that lead on AI safety. And that gives us the flexibility to impose the measures that we need to slow us down to prevent these really dangerous models that you talked about as well, and make sure that we can actually have the technology advance in a way that is both safe and kind of economically prosperous.

> And that will require us to slow. And the export controls are the foundation of that.

By McGuire's own account McGuire "broadly oversaw all of the work we did on technology protection, so export controls, but also investment screening" ([podcast of January 6, 2026](https://traffic.megaphone.fm/CSIS2284500845.mp3)).

## The whole passage before "That was always the thesis"

The host had asked what McGuire means by export controls. The answer, from 1:15:28 to 1:16:14 of the file:

"So starting from that premise, if we need to stay ahead, but we want to keep a very big lead, because, first of all, you know, that gives us a bigger buffer, which is always good from a national security perspective. But also we can spend some of that lead on safety. And as we get farther and farther ahead, we can actually afford to slow down without sacrificing leadership to China. That is the only way we can really get both things. Otherwise, like, maybe we slow down a lot and it's, you know, if China takes control, and you have, you know, authoritarian Chinese AI that becomes the lens through which everyone sees the world, that's actually extraordinarily bad. But slowing China down gives us the ability to actually slow ourselves down more while also protecting ourselves. That was always the thesis."

## What they said before

| When | Who | Words |
| --- | --- | --- |
| September 16, 2022, in office | Jake Sullivan | "Given the foundational nature of certain technologies, such as advanced logic and memory chips, we must maintain as large of a lead as possible." ([source](https://bidenwhitehouse.archives.gov/briefing-room/speeches-remarks/2022/09/16/remarks-by-national-security-advisor-jake-sullivan-at-the-special-competitive-studies-project-global-emerging-technologies-summit/)) |
| December 9, 2024, in office | Ben Buchanan | "we can accelerate this technology, retain American leadership, and then ultimately use it to protect our nation and advance our national security" ([source](https://csis-website-prod.s3.amazonaws.com/s3fs-public/2024-12/241209_AI_Outlook_Buchanan.pdf)) |
| November 19, 2025, after office | Chris McGuire | "It is trying to slow China down as much as possible, but it is also running faster." ([source](https://www.cfr.org/podcasts/presidents-inbox/are-we-ready-us-china-chip-war-chris-mcguire)) |
| November 24, 2026, the same answer, a minute earlier | Chris McGuire | "our thesis was, first of all, the US does need to stay ahead of China in AI." ([source](https://audioboom.com/posts/8980845.mp3)) |
| November 24, 2026, the same answer, half a minute earlier | Chris McGuire | "But also we can spend some of that lead on safety." ([source](https://audioboom.com/posts/8980845.mp3)) |

## Others of the same White House

Seven people who worked in that White House were looked up in a collection of their talks, papers and posts up to early December 2026. The four above say slow down. Of the other three, Saif Khan wants to be ready for it and does not call for it now, Jason Matheny named an argument for a pause in 2023 and took no side, and nothing was found from Tarun Chhabra, who works at Anthropic now. Buchanan's co-author Tantum Collins, who served there too, said of the positions Buchanan had just laid out that they are "inextricably linked".

## Check it

```sh
python3 -IB build/count.py --check
```

It holds every quotation on this page against the tables and counts the people. The last line is `count: PASS`. It needs nothing but Python.

## Who read it

The passages of these four from October to December 2026 were heard on the recordings by Gemini, an AI model, in about ten separate readings each, and the readings were compared by Claude, another AI model. The speakers were settled by the name on the screen, by the host's introduction or by comparing voices. The other passages were read by Claude in the published transcripts. No person has listened to the recordings for this page.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. `page/CUT.png` is a cut from Jake Sullivan's speech of September 16, 2022, on the archived White House site, https://bidenwhitehouse.archives.gov/briefing-room/speeches-remarks/2022/09/16/remarks-by-national-security-advisor-jake-sullivan-at-the-special-competitive-studies-project-global-emerging-technologies-summit/ . It shows the whole paragraph, as an ordinary browser 442 points wide showed the page on December 22, 2026, nothing set anew. The color under the words there and the color inside the quotations below are ours. The hash of the page and the place of the cut are in `page/CUT.json`. The rows come from `tables/the_statements.tsv`.
