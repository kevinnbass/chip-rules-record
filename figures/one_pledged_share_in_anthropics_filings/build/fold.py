"""Fold a saved page into one searchable string, keeping where each piece came from.

Matching rule (the same for every page): lowercase, curly quotes straightened, then only a-z and 0-9 kept.
So spacing, line breaks, tags splitting a word, punctuation and quotation marks do not matter; every letter and
digit does. A page is read as served: script and style dropped, tags removed (a line ends where a paragraph,
heading, list item, division or table cell ends), entities decoded; a place is "line N" of the text left after that.
"""
import bisect
import html as _html
import re


def norm(s):
    s = s.replace('‘', "'").replace('’', "'").replace('“', '"').replace('”', '"').lower()
    return re.sub(r'[^a-z0-9]', '', s)


class Folded:
    """A folded page: .n is the string; .place(i) names the line offset i came from."""

    def __init__(self, n, starts, labels):
        self.n, self.starts, self.labels = n, starts, labels

    def place(self, i):
        return self.labels[bisect.bisect_right(self.starts, i) - 1]

    def find(self, q, lo=0, hi=None):
        hi = len(self.n) if hi is None else hi
        j = self.n.find(q, lo) if q else -1
        return j if 0 <= j and j + len(q) <= hi else -1


def html_text(raw):
    t = re.sub(r'(?is)<(script|style)\b.*?</\1>', '', raw)
    t = re.sub(r'(?i)</(p|h[1-6]|li|div|td|tr)>|<br\s*/?>', '\n', t)
    t = re.sub(r'(?s)<[^>]+>', '', t)
    return _html.unescape(t)


def fold_html(raw):
    parts, starts, labels, pos = [], [], [], 0
    for i, ln in enumerate(html_text(raw).split('\n'), 1):
        k = norm(ln)
        if not k:
            continue
        starts.append(pos); labels.append(f'line {i}'); parts.append(k); pos += len(k)
    return Folded(''.join(parts), starts, labels)


def read(path):
    return fold_html(open(path, encoding='utf-8', errors='replace').read())


def find_words(f, words, lo=0, hi=None, gap=400):
    """Find words given as fragments joined by ' ... ', in order, each within `gap` folded characters of the one
    before. Returns the offset of the first fragment, or -1."""
    frags = [norm(x) for x in words.split(' ... ') if norm(x)]
    if not frags:
        return -1
    hi = len(f.n) if hi is None else hi
    start = lo
    while True:
        j = f.find(frags[0], start, hi)
        if j < 0:
            return -1
        k, ok = j + len(frags[0]), True
        for fr in frags[1:]:
            m = f.find(fr, k, hi)
            if m < 0 or m - k > gap:
                ok = False
                break
            k = m + len(fr)
        if ok:
            return j
        start = j + 1


def span(f, scope):
    """Offsets [a, z) of a scope: 'whole', or 'from A to B' (A and B words standing once each, B after A)."""
    if scope == 'whole':
        return 0, len(f.n)
    m = re.fullmatch(r'from (.+) to (.+)', scope)
    if not m:
        raise SystemExit(f'fold: scope not understood: {scope}')
    a_w, b_w = norm(m.group(1)), norm(m.group(2))
    if f.n.count(a_w) != 1:
        raise SystemExit(f'fold: scope start stands {f.n.count(a_w)} times, not once: {m.group(1)}')
    a = f.n.find(a_w)
    z = f.n.find(b_w, a + len(a_w))
    if z < 0:
        raise SystemExit(f'fold: scope end not found after its start: {m.group(2)}')
    return a, z
