#!/usr/bin/env python3
"""Write a review file in which each part of an original is followed directly
by its rewrite, in small pairs, with a word-level difference.

Usage:
  python3 sidebyside.py --orig ORIGINAL --new REWRITTEN --to DIR [--max-words N] [--full]
ORIGINAL and REWRITTEN are two Markdown files, or two directories whose *.md
files are paired by relative path. DIR is a directory (created if missing);
the review file of NAME.md is DIR/NAME.compare.md (for directories,
DIR/RELPATH.compare.md).

Pairing:
  * Both files are split at heading lines. Headings are expected to be
    identical, so sections pair one to one. If the heading lists differ,
    the whole file is aligned as one section, with a warning.
  * In a section, structural blocks pair in order: fenced code blocks (one
    line when identical), tables (row by row when the row counts agree),
    lists (item by item when the number of top-level items agrees). The
    paragraphs between two structural blocks form a prose group. If the
    block structure of a section differs, the whole section is aligned as
    one prose group, with a warning.
  * Inside a prose group or a list item, sentences are aligned. Identical
    sentences are anchors: a run of unchanged sentences is one pair marked
    "unchanged" (printed in short form: first and last words and the word
    count; --full prints it all). Each changed stretch between anchors is
    its own pair. A changed pair longer than --max-words (default 250) is
    split further at sentence boundaries where the alignment allows it.
  * A sentence of the original that occurs unchanged at another position in
    the same section of the rewrite is "moved": it is shown as "moved out"
    at its old place and "moved in" at its new place, each with the number
    of the other, and is not reported as removed and added. The moves of a
    section are listed at its top. (At the depth "edit" no sentence moves;
    at "restructure" and "cold-reader rewrite" moves are expected.)
  * After the two texts of a changed pair, a line "DIFF" shows the word-level
    difference: [-removed-] and {+added+}, with unchanged words shortened to
    a few words of context.
Pair numbers are stable within a run, so that the independent check can
cite them. The summary at the top gives the counts of changed, unchanged,
and moved pairs, the changed pairs whose length ratio is below 0.85 or above
1.9, and every structural warning.

What it proves: nothing. It arranges the text for a reader who did not write
the rewrite; the reader judges the meaning. The alignment is mechanical: a
sentence that changed by one word is "changed", not "moved".
Exit codes: 0 done; 2 usage error or no file pair.
"""

import argparse
import difflib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import mdtext  # noqa: E402

LOW, HIGH = 0.85, 1.9
PROSE_KINDS = ('para', 'quote', 'meta', 'hr', 'html', 'linkdef')
MAX_WORDS = 250


# ---------------------------------------------------------------- structure

def sections(text):
    """[(heading line or None, [blocks])]"""
    blocks = mdtext.parse_blocks(text)
    out = [(None, [])]
    for b in blocks:
        if b.kind == 'heading':
            out.append((b.lines[0], []))
        else:
            out[-1][1].append(b)
    if not out[0][1] and len(out) > 1:
        out = out[1:]
    return out


def structure(blocks):
    """Sequence of units: ('prose', [blocks]), ('code', block), ('table', block),
    ('list', [[blocks of item 1], ...])."""
    units, prose, i = [], [], 0
    while i < len(blocks):
        b = blocks[i]
        if b.kind in PROSE_KINDS:
            prose.append(b)
            i += 1
            continue
        units.append(('prose', prose))
        prose = []
        if b.kind in ('code', 'table'):
            units.append((b.kind, b))
            i += 1
            continue
        lid, items = b.list_id, []
        while i < len(blocks) and blocks[i].kind == 'item' and blocks[i].list_id == lid:
            items.append(blocks[i])
            i += 1
        top = min(x.level for x in items)
        groups = []
        for x in items:
            if x.level == top or not groups:
                groups.append([x])
            else:
                groups[-1].append(x)
        units.append(('list', groups))
    units.append(('prose', prose))
    return units


def raw(blocks):
    return '\n\n'.join('\n'.join(b.lines) for b in blocks).strip('\n')


def item_raw(group):
    return '\n'.join('\n'.join(b.lines) for b in group)


def words(t):
    return len(t.split())


# ---------------------------------------------------------------- sentences

class Sent:
    __slots__ = ('text', 'norm', 'para', 'moved', 'side')

    def __init__(self, text, para):
        self.text, self.para = text, para
        self.norm = ' '.join(text.split())
        self.moved = None       # Pair of the other end, set later
        self.side = None


def split_sents(text):
    """Raw Markdown text -> [Sent], paragraph by paragraph."""
    out = []
    for p, par in enumerate(re.split(r'\n[ \t]*\n', text.strip('\n'))):
        joined = ' '.join(l.strip() for l in par.split('\n') if l.strip())
        for _, s in mdtext.split_sentences(joined):
            out.append(Sent(s, p))
    return out


def join_sents(sents):
    out, last = [], None
    for s in sents:
        if last is not None:
            out.append('\n\n' if s.para != last else ' ')
        out.append(s.text)
        last = s.para
    return ''.join(out)


def word_diff(a, b, ctx=3):
    wa, wb = a.split(), b.split()
    out = []
    ops = difflib.SequenceMatcher(a=wa, b=wb, autojunk=False).get_opcodes()
    for k, (op, i1, i2, j1, j2) in enumerate(ops):
        if op == 'equal':
            seg = wa[i1:i2]
            first, last = k == 0, k == len(ops) - 1
            if first and len(seg) > ctx:
                out.append('… ' + ' '.join(seg[-ctx:]))
            elif last and len(seg) > ctx:
                out.append(' '.join(seg[:ctx]) + ' …')
            elif len(seg) > 2 * ctx + 1:
                out.append(' '.join(seg[:ctx]) + ' … ' + ' '.join(seg[-ctx:]))
            else:
                out.append(' '.join(seg))
        else:
            if i2 > i1:
                out.append('[-' + ' '.join(wa[i1:i2]) + '-]')
            if j2 > j1:
                out.append('{+' + ' '.join(wb[j1:j2]) + '+}')
    return ' '.join(out)


# ---------------------------------------------------------------- pairs

class Pair:
    def __init__(self, section, kind, state, a='', b='', first=True, block=0):
        self.n = 0
        self.section, self.kind, self.state = section, kind, state
        self.a, self.b, self.first, self.block = a, b, first, block
        self.other = None       # for moved-out / moved-in
        self.note = ''


def segments(sa, sb):
    """Align two sentence lists: [('equal', [a], [b]) | ('change', [a], [b])]."""
    out = []
    sm = difflib.SequenceMatcher(a=[s.norm for s in sa], b=[s.norm for s in sb], autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        out.append(('equal' if op == 'equal' else 'change', sa[i1:i2], sb[j1:j2]))
    return out


def split_large(a, b, max_words):
    """Split a changed stretch (lists of Sent) into smaller (a, b) units."""
    wa, wb = sum(words(s.text) for s in a), sum(words(s.text) for s in b)
    if max_words is None or max(wa, wb) <= max_words or (len(a) <= 1 and len(b) <= 1):
        return [(a, b)]
    if not a or not b:
        side, out, cur, n = (a or b), [], [], 0
        for s in side:
            if cur and n + words(s.text) > max_words:
                out.append(cur)
                cur, n = [], 0
            cur.append(s)
            n += words(s.text)
        out.append(cur)
        return [(x, []) if a else ([], x) for x in out]
    # map each rewritten sentence to its most similar original sentence, monotonic
    best, last = [], 0
    for s in b:
        scores = [difflib.SequenceMatcher(a=t.norm.split(), b=s.norm.split(), autojunk=False).ratio()
                  for t in a]
        k = max(range(len(a)), key=lambda i: scores[i])
        if scores[k] < 0.3 or k < last:
            k = last
        best.append(k)
        last = k
    groups = []            # (a_start, b_start)
    for j, k in enumerate(best):
        if j == 0:
            groups.append((0, 0))
        elif k > best[j - 1]:
            groups.append((k, j))
    units = []
    for g, (ka, jb) in enumerate(groups):
        ka2, jb2 = (groups[g + 1] if g + 1 < len(groups) else (len(a), len(b)))
        units.append((a[ka:ka2], b[jb:jb2]))
    merged = []
    for u in units:
        if merged:
            pa, pb = merged[-1]
            size = max(sum(words(s.text) for s in pa + u[0]), sum(words(s.text) for s in pb + u[1]))
            if size <= max_words:
                merged[-1] = (pa + u[0], pb + u[1])
                continue
        merged.append(u)
    return merged


def short(text, n=6):
    w = text.split()
    if len(w) <= 2 * n + 2:
        return ' '.join(w)
    return ' '.join(w[:n]) + ' … ' + ' '.join(w[-n:])


class Out:
    def __init__(self, max_words=MAX_WORDS):
        self.pairs = []
        self.warnings = []
        self.max_words = max_words
        self.first = True
        self.block = 0
        self.lines = []

    def add(self, p):
        p.first = self.first
        p.block = self.block
        self.pairs.append(p)
        return p

    @property
    def records(self):
        """(n, section, kind, original, rewrite, first_section) of changed pairs
        (kept for scripts that use the pairs)."""
        return [(p.n, p.section, p.kind, p.a, p.b, p.first) for p in self.pairs if p.state == 'changed']


def prose_section(o, sec, groups):
    """groups: list of (kind label, original raw text, rewritten raw text, block marker).
    Aligns each group by sentences, detects moves inside the section, adds pairs."""
    staged = []        # (kind, block, [('equal'|'change', a, b)])
    removed, added = {}, {}
    for kind, ta, tb in groups:
        o.block += 1
        segs = segments(split_sents(ta), split_sents(tb))
        staged.append((kind, o.block, segs))
        for st, a, b in segs:
            if st == 'change':
                for s in a:
                    removed.setdefault(s.norm, []).append(s)
                for s in b:
                    added.setdefault(s.norm, []).append(s)
    moves = []
    for norm, outs in removed.items():
        ins = added.get(norm, [])
        for s_out, s_in in zip(outs, ins):
            if len(norm.split()) < 3:
                continue          # too short to say that it moved
            s_out.side, s_in.side = 'out', 'in'
            s_out.moved, s_in.moved = s_in, s_out
            moves.append((s_out, s_in))
    pair_of = {}
    for kind, block, segs in staged:
        o.block = block
        for st, a, b in segs:
            if st == 'equal':
                if a:
                    o.add(Pair(sec, kind, 'unchanged', join_sents(a), join_sents(b)))
                continue
            # moved sentences become their own pairs, in place
            rest_a = [s for s in a if s.side != 'out']
            rest_b = [s for s in b if s.side != 'in']
            for s in a:
                if s.side == 'out':
                    p = o.add(Pair(sec, kind, 'moved-out', s.text, ''))
                    pair_of[id(s)] = p
            for ua, ub in split_large(rest_a, rest_b, o.max_words):
                if ua or ub:
                    o.add(Pair(sec, kind, 'changed', join_sents(ua), join_sents(ub)))
            for s in b:
                if s.side == 'in':
                    p = o.add(Pair(sec, kind, 'moved-in', '', s.text))
                    pair_of[id(s)] = p
    for s_out, s_in in moves:
        po, pi = pair_of.get(id(s_out)), pair_of.get(id(s_in))
        if po and pi:
            po.other, pi.other = pi, po
    return moves


def compare_section(o, sec, ba, bb):
    ua, ub = structure(ba), structure(bb)
    if [u[0] for u in ua] != [u[0] for u in ub]:
        o.warnings.append('section "%s": block structure differs (original %s; rewrite %s); '
                          'the whole section is aligned as one prose group' % (
                              sec, ' '.join(u[0] for u in ua if u[0] != 'prose') or 'prose only',
                              ' '.join(u[0] for u in ub if u[0] != 'prose') or 'prose only'))
        prose_section(o, sec, [('whole section', raw(ba), raw(bb))])
        return
    groups = []

    def flush():
        if groups:
            prose_section(o, sec, list(groups))
            groups.clear()
    for (ka, xa), (kb, xb) in zip(ua, ub):
        if ka == 'prose':
            if xa or xb:
                groups.append(('paragraph group', raw(xa), raw(xb)))
        elif ka == 'list':
            if len(xa) != len(xb):
                o.warnings.append('section "%s": list at original line %d has %d top-level items, '
                                  'the rewrite %d; the lists are aligned as one prose group' % (
                                      sec, xa[0][0].start, len(xa), len(xb)))
                groups.append(('whole list', '\n\n'.join(item_raw(g) for g in xa),
                               '\n\n'.join(item_raw(g) for g in xb)))
            else:
                for i, (ga, gb) in enumerate(zip(xa, xb), 1):
                    groups.append(('list item %d' % i, item_raw(ga), item_raw(gb)))
        else:
            flush()
            o.block += 1
            if ka == 'code':
                ta, tb = '\n'.join(xa.lines), '\n'.join(xb.lines)
                if ta == tb:
                    o.add(Pair(sec, 'code', 'code-identical', ta, tb))
                else:
                    o.warnings.append('section "%s": code block at original line %d differs' % (sec, xa.start))
                    o.add(Pair(sec, 'code', 'changed', ta, tb))
            else:   # table
                ra = [r for r in xa.rows if not r.delimiter]
                rb = [r for r in xb.rows if not r.delimiter]
                la = {r.line: l for r, l in zip(xa.rows, xa.lines)}
                lb = {r.line: l for r, l in zip(xb.rows, xb.lines)}
                if len(ra) != len(rb):
                    o.warnings.append('section "%s": TABLE ROW COUNT DIFFERS (original %d rows at line %d, '
                                      'rewrite %d); both tables printed whole' % (sec, len(ra), xa.start, len(rb)))
                    o.add(Pair(sec, 'whole table', 'changed', '\n'.join(xa.lines), '\n'.join(xb.lines)))
                    continue
                for r, (x, y) in enumerate(zip(ra, rb), 1):
                    a_, b_ = la.get(x.line, ''), lb.get(y.line, '')
                    o.add(Pair(sec, 'table row %d' % r, 'unchanged' if a_ == b_ else 'changed', a_, b_))
    flush()


def compare(orig_text, new_text, label, max_words=MAX_WORDS, full=False):
    o = Out(max_words)
    sa, sb = sections(orig_text), sections(new_text)
    sec_bounds = []        # (section title, heading line, first pair index)
    if [h for h, _ in sa] != [h for h, _ in sb]:
        o.warnings.append('heading lines differ between original and rewrite; the whole file is aligned '
                          'as one prose group')
        sec_bounds.append(('(whole file)', None, 0))
        prose_section(o, '(whole file)', [('whole file', orig_text, new_text)])
    else:
        for (h, ba), (_, bb) in zip(sa, sb):
            sec = h.strip().lstrip('#').strip() if h else '(before the first heading)'
            if h is not None and not (h.lstrip().startswith('# ') or h.strip() == '#'):
                o.first = False
            sec_bounds.append((sec, h, len(o.pairs)))
            compare_section(o, sec, ba, bb)
    for i, p in enumerate(o.pairs, 1):
        p.n = i
    return render(o, label, sec_bounds, full), o


def render(o, label, sec_bounds, full):
    changed = [p for p in o.pairs if p.state == 'changed']
    unchanged = [p for p in o.pairs if p.state in ('unchanged', 'code-identical')]
    moved = [p for p in o.pairs if p.state == 'moved-out']
    outliers = []
    for p in changed:
        na, nb = words(p.a), words(p.b)
        if na and (nb / na < LOW or nb / na > HIGH) or (not na and nb):
            outliers.append(p.n)
    lines = ['# Side by side: %s' % label, '',
             'Pairs: %d (changed %d, unchanged %d, moved %d). Changed pairs with a length ratio below %.2f or '
             'above %.1f: %s.' % (len(o.pairs), len(changed), len(unchanged), len(moved), LOW, HIGH,
                                 ', '.join('[%d]' % x for x in outliers) or 'none'),
             'Structural warnings: %d.' % len(o.warnings)]
    lines += ['- ' + w for w in o.warnings]
    if not changed and not moved:
        lines.append('The rewrite has no change in prose against the original.')
    lines += ['', 'Format: "<<< [n] ORIGINAL", ">>> [n] REWRITE", and "DIFF" ([-removed-] {+added+}) for a changed '
              'pair; "=== [n] UNCHANGED", "=== [n] MOVED OUT/IN", "=== [n] CODE" for the others. Words are '
              'whitespace tokens.', '']
    bounds = sec_bounds + [(None, None, len(o.pairs))]
    for k in range(len(sec_bounds)):
        sec, h, i0 = bounds[k]
        i1 = bounds[k + 1][2]
        lines.append('=' * 72)
        lines.append('SECTION: ' + (h.strip() if h else sec))
        mv = [p for p in o.pairs[i0:i1] if p.state == 'moved-out']
        if mv:
            lines.append('Moves in this section: ' + '; '.join(
                '[%d] -> [%d] "%s"' % (p.n, p.other.n if p.other else 0, short(p.a, 4)) for p in mv))
        lines.append('')
        for p in o.pairs[i0:i1]:
            if p.state == 'unchanged':
                lines.append('=== [%d] UNCHANGED (section "%s", kind: %s)  words: %d' % (p.n, p.section, p.kind, words(p.a)))
                lines.append(p.a if full else short(p.a))
            elif p.state == 'code-identical':
                lines.append('=== [%d] CODE (section "%s"): identical in both%s' % (
                    p.n, p.section, '' if full else ', %d lines' % (p.a.count('\n') + 1)))
                if full:
                    lines.append(p.a)
            elif p.state == 'moved-out':
                lines.append('=== [%d] MOVED OUT (section "%s", kind: %s)  words: %d; now at pair [%d]' % (
                    p.n, p.section, p.kind, words(p.a), p.other.n if p.other else 0))
                lines.append(p.a)
            elif p.state == 'moved-in':
                lines.append('=== [%d] MOVED IN (section "%s", kind: %s)  words: %d; from pair [%d]' % (
                    p.n, p.section, p.kind, words(p.b), p.other.n if p.other else 0))
                lines.append(p.b)
            else:
                na, nb = words(p.a), words(p.b)
                lines.append('<<< [%d] ORIGINAL (section "%s", kind: %s)  words: %d' % (p.n, p.section, p.kind, na))
                lines.append(p.a if p.a.strip() else '(nothing: added in the rewrite)')
                lines.append('>>> [%d] REWRITE  words: %d   ratio: %s' % (p.n, nb, '%.2f' % (nb / na) if na else 'n/a'))
                lines.append(p.b if p.b.strip() else '(nothing: removed in the rewrite)')
                lines.append('DIFF: ' + word_diff(p.a, p.b))
            lines.append('')
    return '\n'.join(lines) + '\n'


def file_pairs(orig, new, to, suffix):
    """[(orig file, new file, output file, label)] or None when the inputs do not fit."""
    if os.path.isdir(orig) and os.path.isdir(new):
        rels = sorted(set(mdtext.md_files(orig)) & set(mdtext.md_files(new)))
        return [(os.path.join(orig, r), os.path.join(new, r), os.path.join(to, r[:-3] + suffix), r) for r in rels]
    if os.path.isfile(orig) and os.path.isfile(new):
        name = os.path.basename(orig)
        return [(orig, new, os.path.join(to, (name[:-3] if name.endswith('.md') else name) + suffix), name)]
    return None


def main(argv=None):
    ap = argparse.ArgumentParser(description='Original and rewrite in small pairs, with a word-level difference.',
                                 epilog='Exit 0: done. Exit 2: usage error or no file pair.')
    ap.add_argument('--orig', required=True, help='original file or directory')
    ap.add_argument('--new', required=True, help='rewritten file or directory')
    ap.add_argument('--to', required=True, help='output directory (created if missing)')
    ap.add_argument('--max-words', type=int, default=MAX_WORDS, metavar='N',
                    help='split a changed pair longer than N words (default %d)' % MAX_WORDS)
    ap.add_argument('--full', action='store_true', help='print unchanged pairs and code in full')
    a = ap.parse_args(argv)
    jobs = file_pairs(a.orig, a.new, a.to, '.compare.md')
    if jobs is None:
        sys.stderr.write('sidebyside.py: give two existing files or two existing directories\n')
        return 2
    if not jobs:
        sys.stderr.write('sidebyside.py: no file pair\n')
        return 2
    tot = {'pairs': 0, 'changed': 0, 'unchanged': 0, 'moved': 0}
    warned = []
    for pa, pb, dst, label in jobs:
        with open(pa, encoding='utf-8') as f:
            ta = f.read()
        with open(pb, encoding='utf-8') as f:
            tb = f.read()
        text, o = compare(ta, tb, label, a.max_words, a.full)
        os.makedirs(os.path.dirname(os.path.abspath(dst)), exist_ok=True)
        with open(dst, 'w', encoding='utf-8') as f:
            f.write(text)
        c = {'pairs': len(o.pairs), 'changed': sum(p.state == 'changed' for p in o.pairs),
             'unchanged': sum(p.state in ('unchanged', 'code-identical') for p in o.pairs),
             'moved': sum(p.state == 'moved-out' for p in o.pairs)}
        for k in tot:
            tot[k] += c[k]
        if o.warnings:
            warned.append('%s (%d)' % (label, len(o.warnings)))
        print('%-50s pairs %4d  changed %4d  unchanged %4d  moved %3d  warnings %d -> %s' % (
            label, c['pairs'], c['changed'], c['unchanged'], c['moved'], len(o.warnings), dst))
    print('files: %d; pairs: %d (changed %d, unchanged %d, moved %d); files with structural warnings: %s' % (
        len(jobs), tot['pairs'], tot['changed'], tot['unchanged'], tot['moved'], ', '.join(warned) or 'none'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
