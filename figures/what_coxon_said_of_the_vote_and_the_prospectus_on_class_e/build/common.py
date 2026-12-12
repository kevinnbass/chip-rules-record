"""Shared readers for the checks of this folder."""
import csv
import os
import re

ENTRY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NUMWORDS = {'2': 'two', '6': 'six', '7': 'seven'}


def read_tsv(path):
    with open(path, encoding='utf-8', newline='') as fh:
        return list(csv.DictReader(fh, delimiter='\t', quoting=csv.QUOTE_NONE))


def load(entry=ENTRY):
    return dict(strings={x['string_id']: x for x in read_tsv(os.path.join(entry, 'record/strings.tsv'))},
                facts={x['fact_id']: x for x in read_tsv(os.path.join(entry, 'record/facts.tsv'))})


def rows_of(rec, rests):
    """The facts a string or claim rests on; the ids that are in no table."""
    ids = [r for r in rests.split() if r != '-']
    return [rec['facts'][i] for i in ids if i in rec['facts']], [i for i in ids if i not in rec['facts']]


def numbers(text):
    """Every number written with digits, commas dropped; "424(b)(4)", a form's name, is not a number."""
    text = text.replace('Form 424(b)(4)', ' ')
    return {t.replace(',', '') for t in re.findall(r'\d[\d,.]*\d|\d', text)}


def number_in(n, facts):
    """A number stands in the words of a fact, or is the printed page of one, or is the word for it ("six"); a whole
    number also counts where the fact writes it with a leading zero ("04" in a date) or where it is part of the time of
    the caption cue the fact stands at ("19" and "18" of "cue 0:19:18")."""
    for f in facts:
        w = f['words'].replace(',', '')
        if re.search(r'(?<![\d.])' + re.escape(n) + r'(?!\d)', w) or f['page'] == n:
            return True
        if n.isdigit() and any(t.isdigit() and int(t) == int(n) for t in re.findall(r'\d+', w)):
            return True
        if n.isdigit() and f['place'].startswith('cue ') and n in f['place'][4:].split(':'):
            return True
        if n in NUMWORDS and re.search(r'\b' + NUMWORDS[n] + r'\b', w, re.I):
            return True
    return False


def quotes(text):
    """The text between each opening and closing straight quotation mark, taken in order (an even count)."""
    parts = text.split('"')
    if len(parts) % 2 == 0:
        raise SystemExit(f'common: an odd number of quotation marks: {text[:80]}')
    return [p for p in parts[1::2]]
