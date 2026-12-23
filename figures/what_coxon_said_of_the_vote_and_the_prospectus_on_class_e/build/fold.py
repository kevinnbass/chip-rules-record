"""Fold a saved page into one searchable string, keeping where each piece came from.

Matching rule (the same for every page): lowercase, curly quotes straightened, then only a-z and 0-9 kept.
So spacing, line breaks, tags splitting a word, punctuation and quotation marks do not matter; every letter and
digit does. A page is read as served: script and style dropped, tags removed (a line ends where a paragraph,
heading, list item, division or table cell ends), entities decoded; a place is "line N" of the text left after that.
A caption file (YouTube's timed text, .xml) is read cue by cue: each cue's words, its entities decoded twice (the file
encodes them twice), and its place is "cue H:MM:SS", the cue's start time in the video. A page read whole (a video's
watch page, whose title, date and chapter list stand in its scripts and meta tags) keeps its scripts and tags: a place
is "line N" of the file as saved.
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
    return fold_any(open(path, encoding='utf-8', errors='replace').read(), path.rsplit('/', 1)[-1])

def fold_captions(raw):
    parts, starts, labels, pos = [], [], [], 0
    for m in re.finditer(r'(?s)<text start="([0-9.]+)"[^>]*>(.*?)</text>', raw):
        k = norm(_html.unescape(_html.unescape(m.group(2))))
        if not k:
            continue
        t = int(float(m.group(1)))
        starts.append(pos); labels.append(f'cue {t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}'); parts.append(k); pos += len(k)
    return Folded(''.join(parts), starts, labels)


def caption_cues(raw):
    """[(cue label, words as printed)] in order, for passages."""
    out = []
    for m in re.finditer(r'(?s)<text start="([0-9.]+)"[^>]*>(.*?)</text>', raw):
        t = int(float(m.group(1)))
        out.append((f'cue {t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}', _html.unescape(_html.unescape(m.group(2))).replace('\n', ' ').strip()))
    return out


def fold_raw(raw):
    parts, starts, labels, pos = [], [], [], 0
    for i, ln in enumerate(_html.unescape(raw).split('\n'), 1):
        k = norm(ln)
        if not k:
            continue
        starts.append(pos); labels.append(f'line {i}'); parts.append(k); pos += len(k)
    return Folded(''.join(parts), starts, labels)


def fold_any(raw, name):
    """The reader a source is read with, by the name it is saved under."""
    if name.endswith('.xml'):
        return fold_captions(raw)
    if name.startswith('watch-'):
        return fold_raw(raw)
    return fold_html(raw)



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


def printed_pages(text_lines):
    """The page number the prospectus prints for each line. A page begins at its number: the number is printed at the foot
    of the sheet, but in the file it stands before the words of that sheet. It is a line holding only a number, with the
    words "Table of Contents" (the same sheet's head) within the 12 lines after it. Returns a list of (first line, page);
    stops if the numbers do not rise. The filing's own table of contents is a test: "Principal and Selling Stockholders"
    is on 297 there."""
    starts = []
    for i, ln in enumerate(text_lines):
        if re.fullmatch(r'\s*\d{1,3}\s*', ln) and any('Table of Contents' in x for x in text_lines[i + 1:i + 13]):
            starts.append((i + 1, int(ln)))
    for (a, p), (b, q) in zip(starts, starts[1:]):
        if q <= p:
            raise SystemExit(f'fold: page numbers do not rise: {p} at line {a}, {q} at line {b}')
    return starts


def page_of(starts, line):
    """The printed page of a line, or '-' where the page after it was not read (then the page is not certain)."""
    i = bisect.bisect_right([e[0] for e in starts], line) - 1
    return str(starts[i][1]) if 0 <= i < len(starts) - 1 and starts[i + 1][1] == starts[i][1] + 1 else '-'
