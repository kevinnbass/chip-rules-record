"""Shared readers for the checks of this folder."""
import csv
import datetime
import os
import re

ENTRY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MONTHS = ['Jan.', 'Feb.', 'March', 'April', 'May', 'June', 'July', 'Aug.', 'Sept.', 'Oct.', 'Nov.', 'Dec.']


def read_tsv(path):
    with open(path, encoding='utf-8', newline='') as fh:
        return list(csv.DictReader(fh, delimiter='\t', quoting=csv.QUOTE_NONE))


def load(entry=ENTRY):
    r = lambda p: read_tsv(os.path.join(entry, p))  # noqa: E731
    return dict(
        strings={x['string_id']: x for x in r('record/strings.tsv')},
        cells={x['cell_id']: x for x in r('record/cells.tsv')},
        facts={x['fact_id']: x for x in r('record/facts.tsv')},
    )


def numbers(text):
    """Every number written with digits, commas dropped ("21,000" -> "21000")."""
    return {t.replace(',', '') for t in re.findall(r'\d[\d,]*\d|\d', text)}


def post_central(fact):
    """Central time of a post (December: UTC minus 6 hours), from the row's "id@unix_time"."""
    ts = int((fact.get('post') or fact['value']).split('@')[1])
    return datetime.datetime.fromtimestamp(ts, datetime.timezone.utc) - datetime.timedelta(hours=6)


def post_date_words(fact):
    t = post_central(fact)
    return f'{MONTHS[t.month - 1]} {t.day}, {t.year}'


def row_words(rec, rid):
    """The words a row rests on (cell, fact or card string), and its numbers; a post adds its date and time in Central."""
    for key in ('cells', 'facts'):
        if rid in rec[key]:
            x = rec[key][rid]
            words = x['words'] + ' ' + x['value']
            if x.get('mark') == 'numbers':
                words += ' ' + x['place']
            for other in x.get('also', '').split():
                words += ' ' + rec['facts'][other]['words']
            if x.get('mark') == 'quote' or x.get('kind') in ('post', 'author'):
                t = post_central(x)
                words += f' {post_date_words(x)} {t.hour}:{t.minute:02d}'
            return words
    if rid in rec['strings']:
        return rec['strings'][rid]['text']
    return None


def pieces(quotation):
    """A quotation's pieces, cut at its own marks of omission."""
    return [q.strip() for q in quotation.split('...') if q.strip()]


def quotes(text):
    return [q for q in re.findall(r'"([^"]+)"', text)]
