"""python3 -IB build/count.py --check   looks up every line of the bill on its page and holds README.md and LIMITS.md against the tables."""
import csv, re
from pathlib import Path
P = Path(__file__).resolve().parents[1]
def rd(n):
    with open(P / n, encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
def ok(x, w):
    if not x: raise SystemExit('count: FAIL ' + w)
def flat(t): return re.sub('(?<=[a-z])- (?=[a-z])', '', re.sub(r'\s+', ' ', t).replace('\u2019', "'"))
BL, GR, Q, S = (rd(n) for n in ('tables/the_bill.tsv', 'tables/the_grants.tsv', 'tables/quotations.tsv', 'sources.tsv')); R, L = ((P / n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md')); W = {s['source_id']: s['address'] for s in S}
PG = (P / 'bill/S6088_enrolled.txt').read_text(encoding='utf-8', errors='ignore').split('\f')
ok('SEC. 4. CHIP SECURITY.' in PG[12] and 'SEC. 5.' not in ''.join(PG[13:20]), 'where section 4 stands')
for b in BL:
    n = int(b['page']); ok('S. 6088\u2014{}'.format(n) in PG[n - 1] and b['words_of_the_bill'] in flat(PG[n - 1]), 'the bill, page {}'.format(n)); ok('| {} | {} | {} | {} |'.format(n, b['place_in_section_4'], b['in_plain_words'], b['words_of_the_bill']) in R, 'the row of page {}'.format(n))
ok([int(b['page']) for b in BL] == [16, 14, 20, 20, 21, 15, 15], 'the places of the bill')
ok('the Under Secretary may, not later than two years after' in flat(PG[19]) and 'the Under Secretary may\u2014' in flat(PG[19]) and 'may waive any requirements of this section' in flat(PG[20]) and 'be construed to direct the Under Secretary\u2014' in flat(PG[14]), 'may and may not')
lv = [r for r in GR if r['given_to'] == 'Longview Philanthropy']; fp = [r for r in GR if r['given_to'] == 'Institute for Progress']; ok(len(lv) == 1 and lv[0]['day'] == '2025-06-06' and lv[0]['committed_dollars'] == '4000000' and len(lv) + len(fp) == len(GR) == 4, 'the grants')
ok('On June 6, 2025 Coefficient Giving committed ${:,} to Longview Philanthropy'.format(int(lv[0]['committed_dollars'])) in R and '**The ${:,}** is the sum'.format(int(lv[0]['committed_dollars'])) in L and 'The {} grants to the Institute for Progress are ${:,} together.'.format(len(fp), sum(int(r['committed_dollars']) for r in fp)) in R, 'the sums')
for r in GR: ok('| {} | {} | {} | ${:,} | {} |'.format(r['day'], r['given_to'], r['name_of_the_grant'], int(r['committed_dollars']), r['area_on_the_list']) in R, 'the row of ' + r['day'])
ok(all('Transformative AI' not in r['area_on_the_list'] for r in fp), 'the area of the think tank')
ok(R.startswith('# The head of AI governance grants at Coefficient Giving says that chip controls create "a lot of hooks" for more rules on the chips. The chip bill has them on pages 20 and 21\n'), 'the title')
pic = R.splitlines()[2]; ok(pic.startswith('![Are chip controls good for AI safety? ') and pic.endswith('](CARD.png)') and '"It creates a lot of hooks on requiring this or that about the chips, and that can lead to more compute governance options."' in pic and 'page 20, the government may ask for additional mechanisms later' in pic and 'page 21, it may keep a record with the location and current end-user of each chip.' in pic and pic.endswith('for 2027, the next bill of Rep. Bill Foster, cut from MIT Technology Review: "The new rule would require licenses to operate advanced GPUs"](CARD.png)') and any('The new rule would require licenses to operate advanced GPUs' in x['words'] for x in Q), 'the picture line')
for w in ('Nothing here says that Foster has the idea from there.', 'Muehlhauser never says that the controls were made for this, and nothing here says so.', 'The first is China.', 'no page says that any of them paid for the paper', '## What speaks for Muehlhauser', 'sat on the board of Anthropic until May 2024', 'On August 9, 2026, a week before the recording', 'recorded on August 16 and 17, 2026, published on October 29', 'nothing in the section directs a kill switch, and nothing in it is for chips in the United States', 'passed the Senate on December 20 and the House on December 21, 2026'): ok(w in R, 'the fairness: ' + w[:50])
for w in ('Not what the controls were made for.', '"May" is not "will".', 'Nothing here says that Anthropic had a part in them.', 'wrote any part of it or paid for it', 'They are not the same words.', 'The license is not in this bill.', 'No page says in so many words that the two are one.', 'No page was found that says they spoke', 'The quotations are from the later version.'): ok(w in L, 'the limits: ' + w[:50])
used = R + L; words = [x['words'] for x in Q]; own = ('a lot of hooks', 'It creates a lot of hooks on requiring this or that about the chips, and that can lead to more compute governance options.', 'The new rule would require licenses to operate advanced GPUs', 'Compute governance', 'AI takeover', 'pacing', 'May', 'will', 'requiring this or that about the chips', 'you can require this, or that, or that about the chips', 'to avoid an AI arms race')
body = used
for x in Q: ok(x['words'] in used and x['source_id'] in W, 'a quotation that is not used: ' + x['id']); body = body.replace('"' + x['words'] + '"', '').replace('"' + x['words'].rstrip('.') + '"', '')
for t in re.findall('"([^"\n]+)"', body): ok(t in own, 'a quotation that the table has not: ' + t[:70])
for t in own[:2]: ok(any(t in w for w in words), 'the short form ' + t)
for s in S: ok('](' + s['address'] + ')' in used and re.fullmatch('[0-9a-f]{64}', s['sha256_of_the_saved_file']), 'the address of ' + s['source_id'])
for x in re.findall(r'\]\((?!http)([^)#]+)\)', used): ok(x == 'CARD.png' or x == '../foster_next_bill_a_license_to_operate_a_gpu/' or (P / x).exists(), 'link ' + x)
print('{} places in the bill, {} grants, ${:,} for the call, {} quotations'.format(len(BL), len(GR), int(lv[0]['committed_dollars']), len(Q))); print('count: PASS')
