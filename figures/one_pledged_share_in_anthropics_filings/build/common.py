"""Shared readers for the checks of this folder."""
import csv
import os
import re

ENTRY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NUMWORDS = {'1': 'one', '2': 'two', '3': 'three', '4': 'four', '5': 'five', '6': 'six', '7': 'seven'}
ABBREV = ('Oct.', 'Nov.', 'Sept.', 'Dec.', 'Jan.', 'Feb.', 'Aug.', 'sec.', 'Inc.', 'No.')


def read_tsv(path):
    with open(path, encoding='utf-8', newline='') as fh:
        return list(csv.DictReader(fh, delimiter='\t', quoting=csv.QUOTE_NONE))


def load(entry=ENTRY):
    r = lambda p: read_tsv(os.path.join(entry, p))  # noqa: E731
    return dict(strings={x['string_id']: x for x in r('record/strings.tsv')},
                cells={x['cell_id']: x for x in r('record/cells.tsv')},
                facts={x['fact_id']: x for x in r('record/facts.tsv')})


def row_words(rec, rid):
    """The words a row rests on: a cell's quotation and value, a fact's words and value, or a string's text."""
    if rid in rec['cells']:
        x = rec['cells'][rid]
        return x['words'] + ' ' + x['value'] + ' ' + x['section']
    if rid in rec['facts']:
        x = rec['facts'][rid]
        return x['words'] + ' ' + x['value']
    if rid in rec['strings']:
        return rec['strings'][rid]['text']
    return None


PLACES = r'\bsecs?\. [0-9a-z(), ]*[0-9a-z)]|\bForm 424\(b\)\(4\)|\bS-1\b|\bExhibits? 10\.\d+(?:, 10\.\d+)*(?: and 10\.\d+)?|\bnote \(\d\)'


def numbers(text):
    """Every number written with digits, commas dropped ("553,441,297" -> "553441297"); "2.1" stays "2.1". A place in a
    document (a section such as "sec. 2(dd)", "Form 424(b)(4)", "S-1", an exhibit number, "note (4)") is not a number."""
    return {t.replace(',', '') for t in re.findall(r'\d[\d,.]*\d|\d', re.sub(PLACES, ' ', text))}


def number_in(n, words):
    w = words.replace(',', '')
    if re.search(r'(?<![\d.])' + re.escape(n) + r'(?![\d])', w):
        return True
    return n in NUMWORDS and re.search(r'\b' + NUMWORDS[n] + r'\b', words, re.I) is not None


def quotes(text):
    return re.findall(r'"([^"]+)"', text)


def sentences(text):
    """A text's sentences in order: split at paragraph breaks, then after . ? or ! (and a closing quotation mark) before
    a capital letter, a quotation mark or a digit; never after the abbreviations in ABBREV."""
    out = []
    for para in [p.strip() for p in text.split('\n') if p.strip()]:
        cur = ''
        toks = para.split(' ')
        for i, t in enumerate(toks):
            cur = (cur + ' ' + t).strip()
            nxt = toks[i + 1] if i + 1 < len(toks) else ''
            end = re.search(r'[.?!]"?$', t) and t not in ABBREV and (not nxt or re.match(r'["A-Z\[]', nxt))
            if end or not nxt:
                out.append(cur)
                cur = ''
    return out
