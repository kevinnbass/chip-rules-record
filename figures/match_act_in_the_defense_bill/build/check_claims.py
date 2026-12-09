"""Check claims.tsv: every statement of the card, of the short claim and of the two medium texts, and what it rests on.

    python3 -I -B build/check_claims.py

1. Every id a claim rests on is a cell, a fact, a comparison row, a section row or a card string held here; a claim
   that rests on nothing ("-") is a question or a lead-in and holds no number and no quotation.
2. Every number in a claim is in the words of the rows it rests on (a post's own date and time count).
3. Every quotation in a claim is found, word for word (letters and digits), in the words of those rows.
4. The sentences of each text of record/texts/ (claim.txt, medium.txt, medium__closing_question_to_readers.txt), in
   order, are the claims of that text, and each file has the sha256 named in record/texts/texts.tsv.
5. A claim of kind card-row says, for one row of the card, which texts have the provision, which have it only in the
   way a word cell prints ("by number"), and which do not; it must
   be word for word the statement made from record/cells.tsv.
Last line "claims: PASS (n claims)" or "claims: FAIL (n problems in m claims)".
"""
import argparse
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402
import fold  # noqa: E402

COLNAME = {'A': 'H.R. 8170 as introduced', 'B': 'S. 4281', 'C': 'his substitute', 'D': 'section 10323'}
LABEL = {'R1': 'T30', 'R2': 'T32', 'R3': 'T34', 'R4': 'T36', 'R5': 'T38', 'R6': 'T40', 'R7': 'T42', 'R8': 'T44'}
UNIT = {'R2': 'percent', 'R6': 'days'}


TEXTS = ('claim.txt', 'medium.txt', 'medium__closing_question_to_readers.txt')


def _join(names, word):
    return names[0] if len(names) == 1 else ', '.join(names[:-1]) + f' {word} ' + names[-1]


def row_statement(rec, row):
    cells = [rec['cells'][f'{row}-{c}'] for c in 'ABCD']
    label = rec['strings'][LABEL[row]]['text']
    if any(c['mark'] == 'number' for c in cells):
        body = ', '.join((f"{c['value']} {UNIT[row]} in " if c['mark'] == 'number' else 'none in ') + COLNAME[c['column']]
                         for c in cells)
        return f'Row {row} ({label}): {body}.'
    have = [COLNAME[c['column']] for c in cells if c['mark'] == 'filled']
    lack = [COLNAME[c['column']] for c in cells if c['mark'] == 'hollow']
    parts = []
    if have:
        parts.append('in ' + _join(have, 'and'))
    for c in cells:
        if c['mark'] == 'word':
            parts.append(f"{c['value']} in {COLNAME[c['column']]}")
    if lack:
        parts.append('not in ' + _join(lack, 'or'))
    return f'Row {row} ({label}): ' + '; '.join(parts) + '.'


def row_rests(row):
    return ' '.join(f'{row}-{c}' for c in 'ABCD') + ' ' + LABEL[row] + ' H-A H-B H-C H-C2 H-D2'


def sentences_of(text):
    return ' '.join(text.replace('[YOUR FIRST LINE]', ' ').split())


def check(entry, out=print):
    rec = common.load(entry)
    claims = common.read_tsv(os.path.join(entry, 'claims.tsv'))
    P = []
    for c in claims:
        cid, s, rests = c['claim_id'], c['sentence'], c['rests_on'].split()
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
        body = re.sub(r'^Row R\w+ ', '', s) if c['text_of'] == 'card-row' else s
        for num in sorted(common.numbers(body) - common.numbers(' '.join(words))):
            P.append(f'{cid}: number {num} is in none of its rows')
        for q in common.quotes(s):
            if not any(fold.norm(q) in fold.norm(w) for w in words) and \
                    fold.norm(q) not in fold.norm(' '.join(rec['facts'][r]['words'] for r in rests if r in rec['facts'])):
                P.append(f'{cid}: quotation not found in its rows: "{q[:60]}"')
        if c['text_of'] == 'card-row':
            row = re.match(r'Row (R\w+) ', s).group(1)
            if s != row_statement(rec, row):
                P.append(f'{cid}: says "{s}", the cells say "{row_statement(rec, row)}"')
    texts = {r['file']: r for r in common.read_tsv(os.path.join(entry, 'record/texts/texts.tsv'))}
    for name in TEXTS:
        raw = open(os.path.join(entry, 'record/texts', name), 'rb').read()
        if hashlib.sha256(raw).hexdigest() != texts[name]['sha256']:
            P.append(f'{name}: sha256 is not the one named in texts.tsv')
        mine = ' '.join(c['sentence'] for c in claims if c['text_of'] == name)
        if mine != sentences_of(raw.decode('utf-8')):
            P.append(f'{name}: its sentences are not the claims of {name}, in order')
    for p in P:
        out('PROBLEM ' + p)
    out(f'claims: PASS ({len(claims)} claims)' if not P else f'claims: FAIL ({len(P)} problems in {len(claims)} claims)')
    return not P


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--entry', default=common.ENTRY)
    a = ap.parse_args()
    sys.exit(0 if check(a.entry) else 1)
