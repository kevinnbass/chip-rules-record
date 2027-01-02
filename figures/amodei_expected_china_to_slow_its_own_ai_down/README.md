# Anthropic's CEO expected China to slow its own AI down, because AI is a threat to the Party

**On December 6, 2026, Dario Amodei, the head of Anthropic, wrote on X: "China slows itself down a bit because AI is a mundane political threat to the CCP (similar to how their tech industry was)." On December 31, China's draft AI law was out. It forbids using AI for content that "incites subversion of State power or the overthrow of the socialist system".**

![Dario Amodei's post of December 6, 2026, with one sentence marked: "China slows itself down a bit because AI is a mundane political threat to the CCP (similar to how their tech industry was)."](CARD.png)

## What the post answers

On December 31, 2026, Representative Ted Lieu of California joked about China's draft law: "Wow, the regulatory capture scheme by Anthropic and OpenAI is truly impressive. They even got to the Chinese Communist Party."

Amodei had given another reason 25 days earlier: the Party sees AI as a political threat.

## What the draft law says about politics

| Article | Words |
|---|---|
| 43, online services with AI | "rigorous security assessments of the services' public opinion attributes and social mobilization capabilities shall be conducted" |
| 45, forbidden content | "incites subversion of State power or the overthrow of the socialist system" |

Both are quoted from an unofficial English translation.

## What speaks against a big reading

- **It was an expectation.** The paragraph begins: "I think what is more realistic is that through a combination of efforts, there is a global slowdown." It doesn't report what Beijing did.
- **Amodei also wants China held back from outside.** The sentence before the marked one reads: "Export controls on chips, crackdowns on distillation, and rapid increases in lab security slow down China enough that we can afford the pacing in democracies."
- **The draft law is about safety, too.** It has rules on testing before release and on human control. That the rules serve the Party is the post's judgment.
- **Nothing here says** that Amodei or Anthropic asked Beijing for anything or had a part in the draft.

More in [LIMITS.md](LIMITS.md).

## Files and how to check

- `sources/quotations.tsv`: the exact words. `sources.tsv`: the addresses.
- `python3 build/count.py --check` tests that every quotation stands on this page word for word. With `amodei=FILE`, `lieu=FILE` or `draft_law=FILE` it looks the words up in a copy that you saved yourself.
- `python3 build/draw.py` draws the card (needs Pillow). Checksums: `sha256sum -c MANIFEST.sha256`.

## Sources

1. Dario Amodei, X, December 6, 2026: https://x.com/DarioAmodei/status/2129780817027379486
2. Ted Lieu, X, December 31, 2026: https://x.com/tedlieu/status/2138768633266688501
3. Charles Mok, unofficial English translation of China's draft AI law: https://charlesmok.substack.com/p/the-released-draft-of-the-artificial
