#!/usr/bin/env python3
"""Check that a rewrite kept the protected content of its original.

Usage:
  python3 integrity.py ORIGINAL REWRITTEN [options]
ORIGINAL and REWRITTEN are two Markdown files, or two directories whose *.md
files are paired by relative path. It works on a whole document and on one
chunk of a document (a chunk can start in the middle of a table or have no
heading). It cannot read a chunk that starts inside a fenced code block.

Options:
  --ref-pattern REGEX   add a reference pattern (repeatable), for example a
                        project's requirement identifiers
  --expected FILE       differences that the owner has authorized (see below)
  --names FILE          names to track in prose (check 9b): one per line, a
                        term, a status word, or a fixed name; multi-word names
                        are allowed; lines that start with "#" are comments
  --strict-emphasis     make bold and italic differences FAIL (default WARN)
  --max-ratio R         document length warning above R (default 1.10)
  --max-section-ratio R section length warning above R (default 1.25)
  --min-ratio R         document and section length warning below R
                        (default 0.75)
  --max N               items listed per check (default 30)
  --quiet               print only the checks that are not PASS

Item checks (2, 4, 5, 9, 9b): inline code spans, numbers, reference tokens
and identifiers, requirement keywords, and the names of --names (in prose,
case-insensitive, whole words) are compared item by item:
  dropped    an item of the original that does not occur in the rewrite: FAIL
  added      an item of the rewrite that does not occur in the original: FAIL
  fewer      an item that occurs in both, fewer times in the rewrite: WARN
             (one occurrence is gone; it can be a dropped statement)
  repeated   an item that occurs more times in the rewrite: INFO line only,
             counted as "repeated" in the summary (one per item, as many as
             the INFO lines; a split requirement can repeat its keyword, its
             identifier, or its inline code)

Checks:
   1 code blocks       FAIL: same number, same order, byte-identical (fences
                       and info strings included)
   2 inline code       item check
   3 headings          FAIL: identical text, level, and order
   4 numbers           item check on numbers in prose and tables: integers,
                       decimals, percentages, thousands separators, dates
                       (YYYY-MM-DD), versions (v2.1); a range gives its two end
                       numbers; ordered-list markers are not counted
   5 references        item check on reference tokens: section signs (§ 5.4),
                       Section / Chapter / Clause / Figure / Table / Appendix /
                       Annex + number or letter, RFC and ISO / IEC / IEEE / EN /
                       FIPS identifiers, identifiers of letters, digits, and
                       hyphens with at least one digit (REQ-12, DR-0007,
                       CVE-2024-1234, SEC-3.1, x86), file names with a document
                       extension, and --ref-pattern matches; a shorthand
                       list ("ID-25, 26, 349") counts as ID-25, ID-26, and
                       ID-349, so a rewrite can write each one in full
   6 tables            FAIL: same number of tables; per table the same number
                       of rows and the same number of cells in each row
   7 lists             WARN: item counts per list (a rewrite can split a step)
   8 links             FAIL: same multiset of URLs and link targets
   9 keywords          item check on uppercase requirement keywords (MUST,
                       MUST NOT, SHALL, SHALL NOT, SHOULD, SHOULD NOT, MAY,
                       REQUIRED, RECOMMENDED, NOT RECOMMENDED, OPTIONAL)
  10 emphasis          WARN (FAIL with --strict-emphasis): the multisets of
                       bold and of italic span texts; each missing span is
                       shown with the nearest span of the rewrite
  11 quoted text       FAIL: every string in double quotation marks (straight
                       or curly) of two words or more in the original occurs as
                       a quoted string in the rewrite (quote characters and
                       spaces normalized; spelling counts)
  12 metadata          FAIL: the "**Label:** ..." lines under the H1, when
                       present, are byte-identical
  9b names            with --names: item check on the listed names in prose
  13 document length   WARN: rewritten prose words / original prose words above
                       --max-ratio (growth suggests over-splitting and
                       repeated nouns) or below --min-ratio (a large shrink
                       suggests dropped content)
  14 section length    WARN: the same per heading-delimited section, with
                       --max-section-ratio; sections and documents under 20
                       words on both sides are not rated; a section with no
                       prose in the original that gains prose (for example
                       an orientation sentence) is an INFO line, not rated

Authorized differences (--expected FILE): one per line; blank lines and
lines that start with "#" are ignored.
  + TOKEN          the rewrite adds TOKEN
  - TOKEN          the rewrite removes TOKEN (or one occurrence of it)
  ~ OLD => NEW     the rewrite replaces OLD with NEW
A FAIL or WARN item of checks 2, 4, 5, 8, 9, 9b, 10, and 11 that matches a
line becomes "authorized" and is listed in its own section. A line that
matches no item is then compared with the plain words of the prose
(case-insensitive, whole words): "~ OLD => NEW" is used when OLD occurs fewer
times and NEW more times in the rewrite, "+ T" when T occurs more times, "- T"
when it occurs fewer times. So an authorized rename is never reported as not
used when it happened. A line that matches nothing is reported as unused (a
warning). TOKEN is compared exactly: the
text of an inline code span without backticks, a number as written, a
keyword, a reference, a URL, an emphasis span, or a quoted string.

What it proves: the listed tokens and structures are unchanged. What it does
not prove: that the meaning is unchanged. A rewrite can pass every check and
still drop a condition, add an obligation, or change a term. A number
written as a word ("three") is not compared with "3"; it shows as missing.

Output: one line per check per file pair, then the summary line
"INTEGRITY: PASS (w warnings, r repeated, a authorized)" or
"INTEGRITY: FAIL (f failures, w warnings, r repeated, a authorized)".
Exit codes: 0 no FAIL; 1 at least one FAIL (or a file missing from the
rewritten directory); 2 usage error.
"""

import argparse
import difflib
import os
import re
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import mdtext  # noqa: E402

RFC_RE = re.compile(r'(?<![A-Za-z])(MUST NOT|SHALL NOT|SHOULD NOT|NOT RECOMMENDED|MUST|SHALL|'
                    r'SHOULD|MAY|REQUIRED|RECOMMENDED|OPTIONAL)(?![A-Za-z])')
URL_RE = re.compile(r'(?:https?|ftp|mailto):[^\s<>()\[\]`"\']+')
LINK_TARGET_RE = re.compile(r'\]\((<[^>]*>|[^)\s]*)(?:\s+"[^"]*")?\)')
LINKDEF_RE = re.compile(r'^\s*\[[^\]]+\]:\s*(\S+)')
BUILTIN_REFS = [
    r'§+\s?\d+(?:\.\d+)*[a-z]?',
    r'\b(?:Section|Sections|Chapter|Clause|Figure|Fig\.|Table|Appendix|Annex|Part|Paragraph)'
    r'\s+(?:\d+(?:\.\d+)*[a-z]?|[A-Z](?:\.\d+)*)\b',
    r'\bRFC\s?\d{3,5}\b',
    r'\b(?:ISO(?:/IEC)?|IEC|IEEE|EN|FIPS|NIST\s+SP)\s?\d+(?:[.\-:]\d+)*\b',
    r'(?<![\w/.-])[\w./-]*[\w-]\.(?:md|txt|pdf|json|ya?ml|xml|csv|html?)\b',
    r'(?<![\w.-])(?!v\d+(?:\.\d+)*(?![\w-]))(?=[A-Za-z0-9.-]*\d)[A-Za-z][A-Za-z0-9]*'
    r'(?:[-.][A-Za-z0-9]+)*(?![\w-])',
]
DATE_RE = re.compile(r'(?<![\w-])\d{4}-\d{2}-\d{2}(?![\w-])')
VERSION_RE = re.compile(r'(?<![\w.-])v\d+(?:\.\d+)*(?![\w])')
NUM_RE = re.compile(r'(?<![A-Za-z0-9_.§])(?<![A-Za-z]-)'
                    r'(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?:%|[a-z](?![A-Za-z]))?(?![A-Za-z0-9_])')
BOLD_RE = re.compile(r'(\*\*|__)(?=\S)(.+?)(?<=\S)\1')
QUOTE_RE = re.compile(r'"([^"\n]+)"|“([^”\n]+)”')
HEAD_STRIP_RE = re.compile(r'^\s{0,3}#{1,6}\s*')
LIST_STRIP_RE = re.compile(r'^\s*(?:[-*+]|\d{1,9}[.)])\s+')
QUOTE_STRIP_RE = re.compile(r'^\s{0,3}>\s?')
MIN_SECTION_WORDS = 20
# A shorthand list of references ("ID-25, 26, 349", "REQ-4 and 7"): the first
# reference, then the numbers that continue it.
SHORT_HEAD_RE = re.compile(r'(?<![\w.-])([A-Za-z][A-Za-z0-9]*-)(\d+)(?![\w-]|\.\d)')
SHORT_NEXT_RE = re.compile(r'(?:\s*,\s*(?:(?:and|or)\s+)?|\s+(?:and|or)\s+)(\d+)(?![\w-]|\.\d)')
SHORT_END_RE = re.compile(r'\s*(?:[,;:)\]]|\.(?!\d)|$|(?:and|or)\b)')


def expand_shorthand(text):
    """[(reference, start, end)] for each number that continues a shorthand
    list of references: "ID-25, 26, 349" gives ID-26 and ID-349, so that a
    rewrite that writes each reference in full is compared item by item."""
    out = []
    for m in SHORT_HEAD_RE.finditer(text):
        prefix, first, pos = m.group(1), m.group(2), m.end()
        while True:
            n = SHORT_NEXT_RE.match(text, pos)
            if not n or not SHORT_END_RE.match(text, n.end()):
                break
            num = n.group(1)
            if first.startswith('0') and len(num) < len(first):
                num = num.zfill(len(first))
            out.append((prefix + num, n.start(1), n.end(1)))
            pos = n.end()
    return out


def norm_q(s):
    s = s.replace('“', '"').replace('”', '"').replace('‘', "'").replace('’', "'")
    return re.sub(r'\s+', ' ', s).strip()


class Extract:
    def __init__(self, text, refs, names=()):
        self.names_rx = [(n, re.compile(r'(?<![\w-])' + r'\s+'.join(re.escape(w) for w in n.split()) + r'(?![\w-])',
                                        re.I)) for n in names]
        self.names = []
        self.prose = []
        self.blocks = b = mdtext.parse_blocks(text)
        self.code = [(x.start, '\n'.join(x.lines)) for x in b if x.kind == 'code']
        self.headings = [(x.start, x.level, x.text) for x in b if x.kind == 'heading']
        self.tables = [(x.start, [(r.line, len(r.cells), r.delimiter, r.cells[0] if r.cells else '')
                                  for r in x.rows]) for x in b if x.kind == 'table']
        lists = {}
        for x in b:
            if x.kind == 'item':
                lists.setdefault(x.list_id, []).append(x.start)
        self.lists = [(v[0], len(v)) for _, v in sorted(lists.items())]
        self.codespans, self.urls, self.rfc, self.refs, self.numbers = [], [], [], [], []
        self.bold, self.italic, self.quoted = [], [], []
        for ln, line in self.text_lines():
            self._scan(ln, line, refs)
        self.meta = self._metadata(text)
        units = mdtext.prose_units(b)
        words = Counter()
        for u in units:
            words[u.section] += mdtext.count_words(u.text)
        titles = {0: '(text before the first heading)'}
        for x in b:
            if x.kind == 'heading':
                titles[x.section] = '#' * x.level + ' ' + x.text
        n = max([x.section for x in b], default=0)
        self.sections = [(titles.get(i, '?'), words.get(i, 0)) for i in range(n + 1)]

    def text_lines(self):
        for x in self.blocks:
            if x.kind in ('code', 'hr', 'html'):
                continue
            for i, raw in enumerate(x.lines):
                t = raw
                if x.kind == 'heading':
                    t = HEAD_STRIP_RE.sub('', t)
                elif x.kind == 'item' and i == 0:
                    t = LIST_STRIP_RE.sub('', t, count=1)
                elif x.kind == 'quote':
                    t = QUOTE_STRIP_RE.sub('', t)
                yield x.start + i, t

    def _scan(self, ln, line, refs):
        spans = mdtext.find_code_spans(line)
        for _, _, c in spans:
            self.codespans.append((c, ln))
        masked = line            # code masked by non-space filler (keeps emphasis pairing)
        blank = line             # code removed (for tokens)
        for a, b, _ in reversed(spans):
            masked = masked[:a] + '' * (b - a) + masked[b:]
            blank = blank[:a] + ' ' + blank[b:]
        for m in BOLD_RE.finditer(masked):
            self.bold.append((line[m.start(2):m.end(2)], ln))
        nb = BOLD_RE.sub(lambda m: ' ' * len(m.group()), masked)
        for r in (mdtext.ITAL_STAR_RE, mdtext.ITAL_UND_RE):
            for m in r.finditer(nb):
                self.italic.append((line[m.start(1):m.end(1)], ln))
        for m in QUOTE_RE.finditer(masked):
            if '' in m.group():
                continue
            q = norm_q(m.group(1) or m.group(2))
            if len(q.split()) >= 2:
                self.quoted.append((q, ln))
        nc = blank
        self.prose.append(blank)
        for name, rx in self.names_rx:
            for _ in rx.finditer(blank):
                self.names.append((name, ln))
        m = LINKDEF_RE.match(nc)
        if m:
            self.urls.append((m.group(1), ln))
            nc = nc[:m.start(1)] + ' ' + nc[m.end(1):]
        for m in LINK_TARGET_RE.finditer(nc):
            self.urls.append((m.group(1).strip('<>'), ln))
        nc = LINK_TARGET_RE.sub(']', nc)
        for m in URL_RE.finditer(nc):
            self.urls.append((m.group().rstrip('.,;:!?'), ln))
        nc = URL_RE.sub(' ', nc)
        for m in RFC_RE.finditer(nc):
            self.rfc.append((m.group(1), ln))
        for ref, a, b in reversed(expand_shorthand(nc)):
            self.refs.append((ref, ln))
            nc = nc[:a] + ' ' * (b - a) + nc[b:]
        for rx in refs:
            for m in rx.finditer(nc):
                self.refs.append((re.sub(r'\s+', ' ', m.group()), ln))
            nc = rx.sub(lambda m: ' ' * len(m.group()), nc)
        for rx in (VERSION_RE, DATE_RE):
            for m in rx.finditer(nc):
                self.numbers.append((m.group(), ln))
            nc = rx.sub(' ', nc)
        for m in NUM_RE.finditer(nc):
            self.numbers.append((m.group(), ln))

    @staticmethod
    def _metadata(text):
        lines = text.split('\n')
        for i, line in enumerate(lines):
            if re.match(r'^ {0,3}# ', line):
                j = i + 1
                while j < len(lines) and not lines[j].strip():
                    j += 1
                out = []
                while j < len(lines) and mdtext.META_RE.match(lines[j]):
                    out.append((j + 1, lines[j]))
                    j += 1
                return out
            if line.strip():
                return []
        return []


class Expected:
    """Owner-authorized differences (--expected FILE)."""

    def __init__(self, path):
        self.lines = []          # (lineno, kind, old, new, text)
        with open(path, encoding='utf-8') as f:
            for n, raw in enumerate(f, 1):
                t = raw.strip()
                if not t or t.startswith('#'):
                    continue
                if t.startswith('~'):
                    body = t[1:].strip()
                    if '=>' not in body:
                        raise ValueError('%s:%d: "~ OLD => NEW" expected' % (path, n))
                    old, new = (x.strip() for x in body.split('=>', 1))
                    self.lines.append((n, '~', old, new, t))
                elif t[0] in '+-' and t[1:].strip():
                    self.lines.append((n, t[0], t[1:].strip(), None, t))
                else:
                    raise ValueError('%s:%d: a line must start with "+ ", "- ", or "~ "' % (path, n))
        self.used = set()

    def _match(self, token, kinds):
        def eq(x):
            return x == token or (x is not None and x.lower() == token.lower())
        for n, kind, old, new, text in self.lines:
            if (kind == '+' and '+' in kinds and eq(old)) or \
                    (kind == '-' and '-' in kinds and eq(old)) or \
                    (kind == '~' and '~old' in kinds and eq(old)) or \
                    (kind == '~' and '~new' in kinds and eq(new)):
                self.used.add(n)
                return 'line %d: %s' % (n, text)
        return None

    def added(self, token):
        return self._match(token, ('+', '~new'))

    def dropped(self, token):
        return self._match(token, ('-', '~old'))

    def prose_check(self, prose_a, prose_b, rep):
        """Mark unused lines as used when the change shows in the prose words:
        '~ OLD => NEW' when OLD occurs fewer times and NEW more times in the
        rewrite; '+ T' when T occurs more times; '- T' when fewer times."""
        def count(text, tok):
            rx = re.compile(r'(?<![\w-])' + r'\s+'.join(re.escape(w) for w in tok.split()) + r'(?![\w-])', re.I)
            return len(rx.findall(text))
        for n, kind, old, new, text in self.lines:
            if n in self.used:
                continue
            oa, ob = count(prose_a, old), count(prose_b, old)
            if kind == '~':
                na, nb = count(prose_a, new), count(prose_b, new)
                ok = ob < oa and nb > na
                detail = '%r %d -> %d, %r %d -> %d' % (old, oa, ob, new, na, nb)
            elif kind == '+':
                ok, detail = ob > oa, '%r %d -> %d' % (old, oa, ob)
            else:
                ok, detail = ob < oa, '%r %d -> %d' % (old, oa, ob)
            if ok:
                self.used.add(n)
                rep.authorized.append('prose words: %s [line %d: %s]' % (detail, n, text))

    def unused(self):
        return [(n, text) for n, _, _, _, text in self.lines if n not in self.used]


class Report:
    def __init__(self, maxn, quiet):
        self.maxn, self.quiet, self.fail, self.warn, self.lines = maxn, quiet, 0, 0, []
        self.repeated = 0
        self.authorized = []

    def add(self, status, title, details=()):
        self.fail += status == 'FAIL'
        self.warn += status == 'WARN'
        if self.quiet and status == 'PASS':
            return
        self.lines.append('[%s] %s' % (status, title))
        details = list(details)
        self.lines += ['       ' + d for d in details[:self.maxn]]
        if len(details) > self.maxn:
            self.lines.append('       ... %d more' % (len(details) - self.maxn))


def where_lines(items, t, k=6):
    ls = [str(ln) for x, ln in items if x == t]
    return ', '.join(ls[:k]) + (', ...' if len(ls) > k else '')


def itemcheck(rep, title, a_items, b_items, label, exp):
    """Item comparison: dropped / added FAIL, fewer WARN, more INFO."""
    ca, cb = Counter(t for t, _ in a_items), Counter(t for t, _ in b_items)
    fail, warn, info = [], [], []
    n_auth = len(rep.authorized)
    for t in sorted(ca, key=lambda x: min(ln for y, ln in a_items if y == x)):
        if t not in cb:
            ok = exp.dropped(t) if exp else None
            msg = 'dropped %s %r x%d (original line %s)' % (label, mdtext.truncate(t, 80), ca[t], where_lines(a_items, t))
            (rep.authorized.append('%s: %s [%s]' % (title, msg, ok)) if ok else fail.append(msg))
        elif cb[t] < ca[t]:
            ok = exp.dropped(t) if exp else None
            msg = 'fewer   %s %r: %d -> %d (original line %s; rewrite line %s)' % (
                label, mdtext.truncate(t, 80), ca[t], cb[t], where_lines(a_items, t), where_lines(b_items, t))
            (rep.authorized.append('%s: %s [%s]' % (title, msg, ok)) if ok else warn.append(msg))
        elif cb[t] > ca[t]:
            rep.repeated += 1
            info.append('INFO repeated %s %r: %d -> %d (rewrite line %s)' % (
                label, mdtext.truncate(t, 80), ca[t], cb[t], where_lines(b_items, t)))
    for t in sorted(cb, key=lambda x: min(ln for y, ln in b_items if y == x)):
        if t not in ca:
            ok = exp.added(t) if exp else None
            msg = 'added   %s %r x%d (rewrite line %s)' % (label, mdtext.truncate(t, 80), cb[t], where_lines(b_items, t))
            (rep.authorized.append('%s: %s [%s]' % (title, msg, ok)) if ok else fail.append(msg))
    status = 'FAIL' if fail else 'WARN' if warn else 'PASS'
    summary = '%s: original %d, rewrite %d' % (title, sum(ca.values()), sum(cb.values()))
    parts = []
    if fail:
        parts.append('%d dropped or added' % len(fail))
    if warn:
        parts.append('%d with fewer occurrences' % len(warn))
    if info:
        parts.append('%d repeated (info)' % len(info))
    if len(rep.authorized) > n_auth:
        parts.append('%d authorized' % (len(rep.authorized) - n_auth))
    rep.add(status, summary + ('; ' + ', '.join(parts) if parts else '; same items'), fail + warn + info)


def multiset(rep, status, title, a_items, b_items, label, nearest=False, exp=None):
    ca, cb = Counter(t for t, _ in a_items), Counter(t for t, _ in b_items)
    missing, added = ca - cb, cb - ca
    if exp:
        for t in list(missing):
            ok = exp.dropped(t)
            if ok:
                rep.authorized.append('%s: missing %s %r [%s]' % (title, label, mdtext.truncate(t, 80), ok))
                del missing[t]
        for t in list(added):
            ok = exp.added(t)
            if ok:
                rep.authorized.append('%s: added %s %r [%s]' % (title, label, mdtext.truncate(t, 80), ok))
                del added[t]
    if not missing and not added:
        rep.add('PASS', '%s: %d = %d%s' % (title, sum(ca.values()), sum(cb.values()),
                                          ', same' if ca == cb else ', differences authorized'))
        return
    sa, sb = [t for t, _ in a_items], [t for t, _ in b_items]
    dels, ins = {}, {}
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=sa, b=sb, autojunk=False).get_opcodes():
        if op in ('delete', 'replace'):
            for i in range(i1, i2):
                dels.setdefault(sa[i], []).append(a_items[i][1])
        if op in ('insert', 'replace'):
            for j in range(j1, j2):
                ins.setdefault(sb[j], []).append(b_items[j][1])

    def where(found, items, t):
        ls = found.get(t) or [ln for x, ln in items if x == t]
        return ', '.join(str(x) for x in ls[:6]) + (', ...' if len(ls) > 6 else '')
    pool = list(added.elements()) or list(cb)
    det = []
    for t, n in sorted(missing.items(), key=lambda kv: min(where(dels, a_items, kv[0]).split(', ')[:1] or ['0'])):
        extra = ''
        if nearest:
            near = difflib.get_close_matches(t, pool, n=1, cutoff=0.0)
            extra = '; nearest in rewrite: %r' % mdtext.truncate(near[0], 80) if near else ''
        det.append('missing %s %r x%d (original line %s)%s' % (label, mdtext.truncate(t, 80), n,
                                                               where(dels, a_items, t), extra))
    for t, n in sorted(added.items()):
        det.append('added   %s %r x%d (rewrite line %s)' % (label, mdtext.truncate(t, 80), n,
                                                           where(ins, b_items, t)))
    rep.add(status, '%s: original %d, rewrite %d; %d missing, %d added' % (
        title, sum(ca.values()), sum(cb.values()), sum(missing.values()), sum(added.values())), det)


def check(ta, tb, refs, opts, exp=None, names=()):
    A, B = Extract(ta, refs, names), Extract(tb, refs, names)
    rep = Report(opts.max, opts.quiet)
    # 1 code
    ca, cb = [c for _, c in A.code], [c for _, c in B.code]
    if ca == cb:
        rep.add('PASS', '1. Code blocks: %d = %d, byte-identical' % (len(ca), len(cb)))
    else:
        det = []
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=ca, b=cb, autojunk=False).get_opcodes():
            if op == 'equal':
                continue
            if op == 'replace' and i2 - i1 == j2 - j1:
                for k in range(i2 - i1):
                    la, lb = ca[i1 + k].split('\n'), cb[j1 + k].split('\n')
                    d = next(i for i in range(max(len(la), len(lb)))
                             if (la[i] if i < len(la) else None) != (lb[i] if i < len(lb) else None))
                    det.append('block %d changed (original line %d, rewrite line %d); first difference at '
                               'block line %d: %r -> %r' % (i1 + k + 1, A.code[i1 + k][0], B.code[j1 + k][0],
                                                            d + 1, mdtext.truncate(la[d] if d < len(la) else '', 60),
                                                            mdtext.truncate(lb[d] if d < len(lb) else '', 60)))
                continue
            det += ['block missing or changed (original line %d)' % A.code[k][0] for k in range(i1, i2)]
            det += ['block added or changed (rewrite line %d)' % B.code[k][0] for k in range(j1, j2)]
        rep.add('FAIL', '1. Code blocks: original %d, rewrite %d; differences' % (len(ca), len(cb)), det)
    itemcheck(rep, '2. Inline code', A.codespans, B.codespans, 'span', exp)
    ha, hb = [(l, t) for _, l, t in A.headings], [(l, t) for _, l, t in B.headings]
    if ha == hb:
        rep.add('PASS', '3. Headings: %d = %d, identical' % (len(ha), len(hb)))
    else:
        det = []
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=ha, b=hb, autojunk=False).get_opcodes():
            if op != 'equal':
                det += ['original line %d: %s %s' % (A.headings[k][0], '#' * ha[k][0], ha[k][1]) for k in range(i1, i2)]
                det += ['rewrite  line %d: %s %s' % (B.headings[k][0], '#' * hb[k][0], hb[k][1]) for k in range(j1, j2)]
        rep.add('FAIL', '3. Headings: original %d, rewrite %d; differences' % (len(ha), len(hb)), det)
    itemcheck(rep, '4. Numbers', A.numbers, B.numbers, 'number', exp)
    itemcheck(rep, '5. References', A.refs, B.refs, 'reference', exp)
    det = []
    if len(A.tables) != len(B.tables):
        det.append('table count: original %d, rewrite %d' % (len(A.tables), len(B.tables)))
    for k, (x, y) in enumerate(zip(A.tables, B.tables), 1):
        ra, rb = x[1], y[1]
        if [(c, d) for _, c, d, _ in ra] == [(c, d) for _, c, d, _ in rb]:
            continue
        head = 'table %d (original line %d, rewrite line %d)' % (k, x[0], y[0])
        na, nb = sum(not r[2] for r in ra), sum(not r[2] for r in rb)
        if na != nb:
            det.append('%s: rows %d -> %d' % (head, na, nb))
            fa = [mdtext.inline_to_plain(r[3]).strip().lower() for r in ra]
            fb = [mdtext.inline_to_plain(r[3]).strip().lower() for r in rb]
            for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=fa, b=fb, autojunk=False).get_opcodes():
                if op in ('delete', 'replace'):
                    det += ['  row missing or changed: original line %d, first cell %r' % (ra[i][0], mdtext.truncate(ra[i][3], 60))
                            for i in range(i1, i2)]
                if op in ('insert', 'replace'):
                    det += ['  row added or changed: rewrite line %d, first cell %r' % (rb[j][0], mdtext.truncate(rb[j][3], 60))
                            for j in range(j1, j2)]
        else:
            det += ['%s: row at original line %d has %d cells, rewrite line %d has %d' % (head, p[0], p[1], q[0], q[1])
                    for p, q in zip(ra, rb) if p[1] != q[1] or p[2] != q[2]]
    if det:
        rep.add('FAIL', '6. Tables: original %d, rewrite %d; shape differs' % (len(A.tables), len(B.tables)), det)
    else:
        rep.add('PASS', '6. Tables: %d = %d, same shape' % (len(A.tables), len(B.tables)))
    det = []
    if len(A.lists) != len(B.lists):
        det.append('list count: original %d, rewrite %d' % (len(A.lists), len(B.lists)))
    det += ['list %d (original line %d, rewrite line %d): items %d -> %d' % (k, x[0], y[0], x[1], y[1])
            for k, (x, y) in enumerate(zip(A.lists, B.lists), 1) if x[1] != y[1]]
    rep.add('WARN' if det else 'PASS', '7. Lists: ' + ('differences' if det else '%d lists, same item counts' % len(A.lists)), det)
    multiset(rep, 'FAIL', '8. Links', A.urls, B.urls, 'link', exp=exp)
    itemcheck(rep, '9. Requirement keywords', A.rfc, B.rfc, 'keyword', exp)
    if names:
        itemcheck(rep, '9b. Names (--names)', A.names, B.names, 'name', exp)
    st = 'FAIL' if opts.strict_emphasis else 'WARN'
    multiset(rep, st, '10a. Bold spans', A.bold, B.bold, 'span', nearest=True, exp=exp)
    multiset(rep, st, '10b. Italic spans', A.italic, B.italic, 'span', nearest=True, exp=exp)
    qset = set(q for q, _ in B.quoted)
    det = []
    for q, ln in A.quoted:
        if q not in qset:
            ok = exp.dropped(q) if exp else None
            if ok:
                rep.authorized.append('11. Quoted text: missing "%s" [%s]' % (mdtext.truncate(q, 80), ok))
                continue
            near = difflib.get_close_matches(q, list(qset), n=1, cutoff=0.0)
            det.append('missing (original line %d): "%s"; nearest quoted in rewrite: %s' % (
                ln, mdtext.truncate(q, 80), ('"%s"' % mdtext.truncate(near[0], 80)) if near else 'none'))
    rep.add('FAIL' if det else 'PASS', '11. Quoted text: ' + ('%d of %d missing' % (len(det), len(A.quoted)) if det
                                                             else '%d quoted strings present' % len(A.quoted)), det)
    if [l for _, l in A.meta] == [l for _, l in B.meta]:
        rep.add('PASS', '12. Metadata block: %d lines, identical' % len(A.meta))
    else:
        det = []
        for k in range(max(len(A.meta), len(B.meta))):
            x = A.meta[k] if k < len(A.meta) else (0, '<none>')
            y = B.meta[k] if k < len(B.meta) else (0, '<none>')
            if x[1] != y[1]:
                det += ['original line %d: %r' % (x[0], mdtext.truncate(x[1], 90)),
                        'rewrite  line %d: %r' % (y[0], mdtext.truncate(y[1], 90))]
        rep.add('FAIL', '12. Metadata block differs', det)
    sa, sb = A.sections, B.sections
    ta_, tb_ = sum(w for _, w in sa), sum(w for _, w in sb)
    whole = tb_ / ta_ if ta_ else 0.0
    why_long = 'growth suggests over-splitting and repeated nouns'
    why_short = 'a large shrink suggests dropped content'
    if max(ta_, tb_) < MIN_SECTION_WORDS:
        rep.add('PASS', '13. Document length: %d -> %d prose words (too short to rate)' % (ta_, tb_))
    elif whole > opts.max_ratio or not ta_:
        rep.add('WARN', '13. Document length: %d -> %d prose words, ratio %.2f, above %.2f: %s' % (
            ta_, tb_, whole, opts.max_ratio, why_long))
    elif whole < opts.min_ratio:
        rep.add('WARN', '13. Document length: %d -> %d prose words, ratio %.2f, below %.2f: %s' % (
            ta_, tb_, whole, opts.min_ratio, why_short))
    else:
        rep.add('PASS', '13. Document length: %d -> %d prose words, ratio %.2f (within %.2f-%.2f)' % (
            ta_, tb_, whole, opts.min_ratio, opts.max_ratio))
    pairs = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=[t for t, _ in sa], b=[t for t, _ in sb],
                                                      autojunk=False).get_opcodes():
        if op == 'equal' or (op == 'replace' and i2 - i1 == j2 - j1):
            pairs += list(zip(range(i1, i2), range(j1, j2)))
    det, info = [], []
    for i, j in pairs:
        wa, wb = sa[i][1], sb[j][1]
        if max(wa, wb) < MIN_SECTION_WORDS:
            continue
        if not wa:
            info.append('INFO %s: had no prose, now %d prose words (not rated; read what was added)' % (
                mdtext.truncate(sa[i][0], 60), wb))
            continue
        r = wb / wa
        if r > opts.max_section_ratio:
            det.append('%s: %d -> %d prose words, ratio %.2f, above %.2f: %s' % (
                mdtext.truncate(sa[i][0], 60), wa, wb, r, opts.max_section_ratio, why_long))
        elif r < opts.min_ratio:
            det.append('%s: %d -> %d prose words, ratio %.2f, below %.2f: %s' % (
                mdtext.truncate(sa[i][0], 60), wa, wb, r, opts.min_ratio, why_short))
    rep.add('WARN' if det else 'PASS', '14. Section length: %s' % (
        '%d section(s) outside %.2f-%.2f' % (len(det), opts.min_ratio, opts.max_section_ratio) if det
        else 'all rated sections within %.2f-%.2f' % (opts.min_ratio, opts.max_section_ratio)), det + info)
    if exp:
        exp.prose_check('\n'.join(A.prose), '\n'.join(B.prose), rep)
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(description='Check that a rewrite kept the protected content of its original.',
                                 epilog='Exit 0: no FAIL. Exit 1: a FAIL. Exit 2: usage error.')
    ap.add_argument('original')
    ap.add_argument('rewritten')
    ap.add_argument('--ref-pattern', action='append', default=[], metavar='REGEX')
    ap.add_argument('--strict-emphasis', action='store_true')
    ap.add_argument('--expected', metavar='FILE', help='differences that the owner has authorized')
    ap.add_argument('--names', metavar='FILE', help='names to track in prose, one per line (terms, status words)')
    ap.add_argument('--min-ratio', type=float, default=0.75)
    ap.add_argument('--max-ratio', type=float, default=1.10)
    ap.add_argument('--max-section-ratio', type=float, default=1.25)
    ap.add_argument('--max', type=int, default=30)
    ap.add_argument('--quiet', action='store_true')
    a = ap.parse_args(argv)
    try:
        refs = [re.compile(p) for p in a.ref_pattern] + [re.compile(p) for p in BUILTIN_REFS]
    except re.error as e:
        sys.stderr.write('integrity.py: bad --ref-pattern: %s\n' % e)
        return 2
    names = []
    if a.names:
        try:
            with open(a.names, encoding='utf-8') as f:
                names = [l.strip() for l in f if l.strip() and not l.strip().startswith('#')]
        except OSError as e:
            sys.stderr.write('integrity.py: %s\n' % e)
            return 2
    exp = None
    if a.expected:
        try:
            exp = Expected(a.expected)
        except (OSError, ValueError) as e:
            sys.stderr.write('integrity.py: %s\n' % e)
            return 2
    if os.path.isdir(a.original) != os.path.isdir(a.rewritten) or not os.path.exists(a.original) \
            or not os.path.exists(a.rewritten):
        sys.stderr.write('integrity.py: give two existing files or two existing directories\n')
        return 2
    if os.path.isdir(a.original):
        fa, fb = set(mdtext.md_files(a.original)), set(mdtext.md_files(a.rewritten))
        pairs = [(os.path.join(a.original, r), os.path.join(a.rewritten, r), r) for r in sorted(fa & fb)]
        only = sorted(fa - fb), sorted(fb - fa)
    else:
        pairs, only = [(a.original, a.rewritten, None)], ([], [])
    fails = warns = repeated = authorized = 0
    for pa, pb, rel in pairs:
        with open(pa, encoding='utf-8') as f:
            ta = f.read()
        with open(pb, encoding='utf-8') as f:
            tb = f.read()
        rep = check(ta, tb, refs, a, exp, names)
        print('== %s' % (rel or '%s  vs  %s' % (pa, pb)))
        if rep.lines:
            print('\n'.join(rep.lines))
        if rep.authorized:
            print('Authorized differences (--expected):')
            print('\n'.join('       ' + x for x in rep.authorized))
        print('   -> %s (%d failures, %d warnings, %d repeated, %d authorized)\n' % (
            'FAIL' if rep.fail else 'PASS', rep.fail, rep.warn, rep.repeated, len(rep.authorized)))
        fails += rep.fail
        warns += rep.warn
        repeated += rep.repeated
        authorized += len(rep.authorized)
    for r in only[0]:
        print('[FAIL] missing in the rewritten directory: %s' % r)
        fails += 1
    for r in only[1]:
        print('[WARN] only in the rewritten directory: %s' % r)
        warns += 1
    if exp:
        for n, text in exp.unused():
            print('[WARN] expected difference not used (line %d): %s' % (n, text))
            warns += 1
    if fails:
        print('INTEGRITY: FAIL (%d failures, %d warnings, %d repeated, %d authorized)' % (
            fails, warns, repeated, authorized))
        return 1
    print('INTEGRITY: PASS (%d warnings, %d repeated, %d authorized)' % (warns, repeated, authorized))
    return 0


if __name__ == '__main__':
    sys.exit(main())
