"""How a saved or downloaded source is turned into text, and how two texts are compared.

page_texts(path) gives a list of texts: one per page for a PDF, else one. A PDF is read through the program pdftotext
(poppler) if it is installed, or through a file of the same name ending in .txt that the reader made with it.
HTML: scripts, styles and comments dropped, tags removed, entities decoded. WebVTT captions: time lines dropped, and a
line that repeats the line before it dropped (the file prints each line twice as it rolls). JSON: its strings, joined.

fold(text) is what is compared: curly quotation marks made straight, dashes made hyphens, every hyphen dropped with the
space after it (a PDF's text layer breaks words at line ends), whitespace runs made one space. With caption=True
capitals are also made small, because the captions are printed in capitals.
"""
import html
import json
import re
import shutil
import subprocess
import unicodedata
from pathlib import Path

INLINE = r'a|abbr|b|cite|em|font|i|mark|small|span|strong|sub|sup|u'


def squeeze(s):
    return re.sub(r'\s+', ' ', s).strip()


def html_text(t):
    t = re.sub(r'(?is)<(script|style|noscript|svg)\b.*?</\1\s*>', ' ', t)
    t = re.sub(r'(?s)<!--.*?-->', ' ', t)
    t = re.sub(r'(?i)</?(?:%s)(?:\s[^>]*)?>' % INLINE, '', t)
    t = re.sub(r'(?s)<[^>]+>', ' ', t)
    return squeeze(html.unescape(t))


def vtt_cues(t):
    """[(time the line first appears, line)], the doubled lines dropped."""
    out, when = [], ''
    for line in t.splitlines():
        line = line.strip()
        m = re.match(r'(\d\d:\d\d:\d\d\.\d{3}) -->', line)
        if m:
            when = m.group(1)
        elif line and line != 'WEBVTT' and not line.startswith('X-TIMESTAMP') and not (out and out[-1][1] == line):
            out.append((when, html.unescape(line)))
    return out


def _strings(x):
    if isinstance(x, str):
        return [x]
    if isinstance(x, dict):
        return [s for v in x.values() for s in _strings(v)]
    if isinstance(x, list):
        return [s for v in x for s in _strings(v)]
    return []


def decode(raw, suffix):
    t = raw.decode('utf-8', errors='replace')
    if suffix == '.vtt':
        return ' '.join(line for _, line in vtt_cues(t))
    if suffix == '.json':
        return squeeze(' '.join(_strings(json.loads(t))))
    if suffix in ('.html', '.htm'):
        return html_text(t)
    return t


def page_texts(path):
    path = Path(path)
    if path.suffix.lower() == '.pdf':
        if shutil.which('pdftotext'):
            t = subprocess.run(['pdftotext', '-enc', 'UTF-8', str(path), '-'], capture_output=True, check=True).stdout.decode('utf-8', 'replace')
        elif path.with_suffix('.txt').exists():
            t = path.with_suffix('.txt').read_text(encoding='utf-8', errors='replace')
        else:
            return None
        return t.split('\f')
    t = decode(path.read_bytes(), path.suffix.lower())
    return t.split('\f')


def fold(s, caption=False):
    s = unicodedata.normalize('NFKC', s)
    for a, b in (('\u2018', "'"), ('\u2019', "'"), ('\u201c', '"'), ('\u201d', '"'),
                 ('\u2010', '-'), ('\u2011', '-'), ('\u2013', '-'), ('\u2014', '-'), ('\u00ad', '')):
        s = s.replace(a, b)
    s = re.sub(r'-\s*', '', s)
    s = squeeze(s)
    return s.casefold() if caption else s
