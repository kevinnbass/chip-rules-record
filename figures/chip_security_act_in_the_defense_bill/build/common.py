"""Shared readers for the checks of this folder."""
import csv
import datetime
import os
import re

ENTRY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_OF = {'s1705': 's1705-is', 'hr3447': 'hr3447-ih', 'hr3447ans': 'hr3447-ans-20260326'}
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
        comparison={x['row']: x for x in r('record/comparison_rows.tsv')},
        sections={x['row']: x for x in r('record/section_rows.tsv')},
    )


def numbers(text):
    """Every number written with digits, commas dropped ("21,000" -> "21000")."""
    return {t.replace(',', '') for t in re.findall(r'\d[\d,]*\d|\d', text)}


def value_of(words):
    """What a number cell draws, read from its own words: "180 days", "1 year", "shall" or "may"."""
    m = re.search(r'(\d+) days', words)
    if m:
        return m.group(1) + ' days'
    if re.search(r'one year', words):
        return '1 year'
    m = re.search(r'(?:the|Under) Secretary (shall|may),', words)
    return m.group(1) if m else ''


def post_central(fact):
    """Central time of a post (December: UTC minus 6 hours), from the fact's value "id@unix_time"."""
    ts = int(fact['value'].split('@')[1])
    return datetime.datetime.fromtimestamp(ts, datetime.timezone.utc) - datetime.timedelta(hours=6)


def post_date_words(fact):
    t = post_central(fact)
    return f'{MONTHS[t.month - 1]} {t.day}, {t.year}'


def row_words(rec, rid):
    """The words a row rests on (cell, fact, comparison row, section row, or card string), and its numbers."""
    for key in ('cells', 'facts'):
        if rid in rec[key]:
            x = rec[key][rid]
            words = x['words'] + ' ' + x.get('value', '')
            if key == 'facts' and x['kind'] == 'post':
                words = x['words'] + ' ' + post_date_words(x) + ' ' + str(post_central(x).hour) + ':' + f'{post_central(x).minute:02d}'
            return words
    for key in ('comparison', 'sections'):
        if rid in rec[key]:
            return ' '.join(rec[key][rid].values())
    if rid in rec['strings']:
        return rec['strings'][rid]['text']
    return None


def quotes(text):
    return [q for q in re.findall(r'"([^"]+)"', text)]
