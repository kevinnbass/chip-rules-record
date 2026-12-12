"""Check claims.tsv, the statements this card and the texts about it make.

    python3 -I -B build/check_claims.py

Every fact a claim rests on is in record/facts.tsv; every number in it stands in the words of those facts (or is the
printed page of one); every quotation in it stands in those words; no refused word and no pronoun for a person stands in it outside a quotation.
Last line "check_claims: PASS (n claims)" or "check_claims: FAIL".
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402
from check_figure import PRONOUNS, REFUSED  # noqa: E402
from fold import norm  # noqa: E402


def check(entry=common.ENTRY, out=print):
    rec = common.load(entry)
    claims = common.read_tsv(os.path.join(entry, 'claims.tsv'))
    bad = []
    for c in claims:
        cid, s = c['claim_id'], c['statement']
        facts, unknown = common.rows_of(rec, c['rests_on'])
        if unknown or not facts:
            bad.append(f'{cid}: rests on {" ".join(unknown) or "nothing"}')
        for n in sorted(common.numbers(s)):
            if not common.number_in(n, facts):
                bad.append(f'{cid}: number {n} is in none of its facts')
        for q in common.quotes(s):
            if not any(norm(q) in norm(f['words']) for f in facts):
                bad.append(f'{cid}: quotation not in its facts: "{q}"')
        plain = ' '.join(s.split('"')[0::2])
        for rx in REFUSED:
            if re.search(rx, plain, re.I):
                bad.append(f'{cid}: refused words: {rx}')
        if re.search(PRONOUNS, plain, re.I):
            bad.append(f'{cid}: a pronoun outside a quotation')
    for b in bad:
        out('PROBLEM ' + b)
    out(f'check_claims: PASS ({len(claims)} claims)' if not bad else 'check_claims: FAIL')
    return not bad


if __name__ == '__main__':
    sys.exit(0 if check() else 1)
