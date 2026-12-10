"""Check claims.tsv: every string of the card and every sentence of the short claim and the long text, and what each
rests on.

    python3 -I -B build/check_claims.py

1. Every id a claim rests on is a cell, a fact or a card string held here; a claim that rests on nothing ("-") is a
   question, a lead-in or the writer's own line, and holds no number and no quotation.
2. Every number in a claim stands in the words of the rows it rests on.
3. Every quotation in a claim is found, word for word (letters and digits), in the words of those rows; a quotation
   in pieces joined by " ... " is found piece by piece.
4. A claim of the card (text_of "card", id "K-" and the string's id) is word for word the string of
   record/strings.tsv, and rests on the same rows.
5. The sentences of each text of record/texts/ (claim.txt, long_post.txt), in order, are the claims of that text,
   and each file has the sha256 named in record/texts/texts.tsv.
6. No claim uses a refused word (the list REFUSED of build/check_card.py).
Last line "claims: PASS (n claims)" or "claims: FAIL (n problems in m claims)".
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_card  # noqa: E402
import common  # noqa: E402
import fold  # noqa: E402

TEXTS = ('claim.txt', 'long_post.txt')


def check(entry=common.ENTRY, out=print):
    rec = common.load(entry)
    claims = common.read_tsv(os.path.join(entry, 'claims.tsv'))
    P = []
    for c in claims:
        cid, s, rests = c['claim_id'], c['sentence'], c['rests_on'].split()
        for rx in check_card.REFUSED:
            if re.search(rx, s, re.I):
                P.append(f'{cid}: refused words: {rx}')
        if c['text_of'] == 'card':
            st = rec['strings'].get(cid[2:])
            if st is None or st['text'] != s or (st['rests_on'] or '-') != c['rests_on']:
                P.append(f'{cid}: is not the string of record/strings.tsv with its rows')
        if rests == ['-']:
            if common.numbers(s) or common.quotes(s):
                P.append(f'{cid}: rests on nothing but holds a number or a quotation')
            continue
        words = []
        for rid in rests:
            w = common.row_words(rec, rid)
            if w is None:
                P.append(f'{cid}: rests on {rid}, which is in no table')
            else:
                words.append(w)
        allw = ' '.join(words)
        for n in sorted(common.numbers(s)):
            if not common.number_in(n, allw):
                P.append(f'{cid}: number {n} is in none of its rows')
        for q in common.quotes(s):
            for piece in q.split(' ... '):
                if fold.norm(piece) not in fold.norm(allw):
                    P.append(f'{cid}: quotation not found in its rows: "{piece[:60]}"')
    texts = {r['file']: r for r in common.read_tsv(os.path.join(entry, 'record/texts/texts.tsv'))}
    for name in TEXTS:
        raw = open(os.path.join(entry, 'record/texts', name), 'rb').read()
        if hashlib.sha256(raw).hexdigest() != texts[name]['sha256']:
            P.append(f'{name}: sha256 is not the one named in texts.tsv')
        mine = [c['sentence'] for c in claims if c['text_of'] == name]
        if mine != common.sentences(raw.decode('utf-8')):
            P.append(f'{name}: its sentences are not the claims of {name}, in order')
    for p in P:
        out('PROBLEM ' + p)
    out(f'claims: PASS ({len(claims)} claims)' if not P else f'claims: FAIL ({len(P)} problems in {len(claims)} claims)')
    return not P


if __name__ == '__main__':
    sys.exit(0 if check() else 1)
