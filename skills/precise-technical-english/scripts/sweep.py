#!/usr/bin/env python3
"""Build worklists of the places where a rewrite may have changed a precise
word or added a word of logic, force, or restriction (the sweep).

Usage:
  python3 sweep.py --orig ORIGINAL --new REWRITTEN --to DIR [--with-logic] [--rules RULES.tsv ...] [--max-words N]
ORIGINAL and REWRITTEN are two Markdown files or two directories whose *.md
files are paired by relative path. DIR is always a directory (created if
missing): the worklist of NAME.md is DIR/NAME.worklist.md (for directories,
DIR/RELPATH.worklist.md). A worklist is written for every file pair, also
when it has no candidate.

Rule files: without --rules and --with-logic the trap list traps.tsv beside
the script is used (near-synonym substitutions and added words).
--with-logic adds traps-logic.tsv (broad rules on common words of logic).
--rules can be given more than once; the files add up. Format: tab-separated,
header id, direction, pattern, counter, note; lines that start with "#" are
comments. A regex is case-insensitive unless it contains an uppercase letter
(escape sequences such as \\b, \\W, \\S do not count); (?-i:...) makes a
part case sensitive.

Units: the pairs of sidebyside.py (same pairing, same numbers when
--max-words is the same). Inside a paragraph group or a list item, the
sentences of the original and the rewrite are aligned; identical sentences
are anchors. A changed unit is a stretch of rewritten sentences together with
the original sentences that they replace. Rules are evaluated on each changed
unit only, so that an unchanged occurrence elsewhere in a long block can
neither hide a dropped word nor license an added one. Unchanged and moved
sentences are not evaluated (a sentence that only moved has no new word; at
the depths restructure and cold-reader rewrite, the order is checked by the
independent check).
  forward  a unit is a candidate when its ORIGINAL side matches pattern,
           unless counter is filled and the REWRITE side matches counter at
           least as many times (the word was kept).
  reverse  a unit is a candidate when its REWRITE side matches pattern more
           times than its ORIGINAL side matches pattern and counter together
           (the rewrite added the word).
Counting skips code blocks, inline code, headings, the metadata block under
the H1, text in bold spans, and text in double quotation marks.

Output per file pair: the number of blocks compared, of changed blocks, and
of changed units evaluated (so that "no candidates" can be read correctly;
an identical rewrite is said to be identical), the candidates per rule, and
each candidate unit with its pair number, the rule notes, and both sides
with the matches marked [[ ]]. The console gets a table per rule and file,
the candidates per rule (most first), and the totals.

What it proves: nothing. A candidate is a place to read; most rules also
match correct rewrites. A change of a word that no rule names is not found.
Exit codes: 0 done (with or without candidates); 2 usage error, a bad rule
file, or no file pair.
"""

import argparse
import os
import re
import sys
from collections import Counter, OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import mdtext  # noqa: E402
import sidebyside  # noqa: E402

MAX_WORDS = 220
LIST_RE = re.compile(r'^\s*(?:[-*+]|\d{1,9}[.)])\s+')
QUOTE_RE = re.compile(r'^\s{0,3}>\s?')
QSPAN_RE = re.compile(r'"[^"]*"|“[^”]*”')
CODE_TOKEN_RE = re.compile(r'`[^`\s]*`')


def compile_rx(pat):
    if not pat:
        return None
    flags = 0 if re.search(r'[A-Z]', re.sub(r'\\.', '', pat)) else re.I
    return re.compile(pat, flags)


def load_rules(path):
    rules = []
    head = None
    with open(path, encoding='utf-8') as f:
        for ln, line in enumerate(f, 1):
            if not line.strip() or line.startswith('#'):
                continue
            if head is None:
                head = line.rstrip('\n').split('\t')
                continue
            row = dict(zip(head, line.rstrip('\n').split('\t')))
            d = row.get('direction', '').strip().lower()
            if d not in ('forward', 'reverse') or not row.get('pattern'):
                sys.stderr.write('%s:%d: bad rule (direction forward/reverse and a pattern are required)\n'
                                 % (path, ln))
                sys.exit(2)
            rules.append({'id': row['id'].strip(), 'dir': d, 'pattern': compile_rx(row['pattern']),
                          'counter': compile_rx(row.get('counter', '').strip()),
                          'note': row.get('note', '').strip()})
    return rules


def block_plain(raw, first_section):
    """Plain text of a raw Markdown block and the masked copy used for
    counting (same length; masked parts are spaces)."""
    parts, bold = [], []
    pos = 0
    fence = None
    seen_h2 = not first_section
    for line in raw.split('\n'):
        m = mdtext.FENCE_RE.match(line)
        if fence is None and m:
            fence = (m.group(2)[0], len(m.group(2)))
            continue
        if fence is not None:
            if m and m.group(2)[0] == fence[0] and len(m.group(2)) >= fence[1] and not m.group(3).strip():
                fence = None
            continue
        if not line.strip():
            continue
        if line.lstrip().startswith('#') and mdtext.HEADING_RE.match(line):
            if not line.lstrip().startswith('# '):
                seen_h2 = True
            continue
        if not seen_h2 and mdtext.META_RE.match(line):
            continue
        if line.strip().startswith('|'):
            if mdtext.DELIM_ROW_RE.match(line):
                continue
            cells, ivs, cpos = [], [], 0
            for c in mdtext.split_cells(line):
                t, iv = mdtext.plain_bold(c, enum=False)
                if cells:
                    cpos += 3
                ivs += [(a + cpos, b + cpos) for a, b in iv]
                cells.append(t)
                cpos += len(t)
            t, iv = ' | '.join(cells), ivs
        else:
            line = QUOTE_RE.sub('', LIST_RE.sub('', line, count=1), count=1)
            t, iv = mdtext.plain_bold(line, enum=False)
        if not t:
            continue
        if parts:
            pos += 1
        bold += [(a + pos, b + pos) for a, b in iv]
        parts.append(t)
        pos += len(t)
    text = ' '.join(parts)
    masked = list(text)
    spans = bold + [(m.start(), m.end()) for m in QSPAN_RE.finditer(text)] + \
        [(m.start(), m.end()) for m in CODE_TOKEN_RE.finditer(text)]
    for a, b in spans:
        for k in range(max(0, a), min(len(masked), b)):
            masked[k] = ' '
    return text, ''.join(masked)


def mark(text, matches):
    """text with each (start, end) match wrapped in [[ ]]."""
    out, last = [], 0
    for a, b, _ in sorted(matches):
        if a < last:
            continue
        out += [text[last:a], '[[', text[a:b], ']]']
        last = b
    out.append(text[last:])
    return ''.join(out)


def sweep_pair(ta, tb, label, rules, max_words=sidebyside.MAX_WORDS):
    """Evaluate the rules on the changed units of one file pair."""
    _, o = sidebyside.compare(ta, tb, label, max_words)
    per_rule = Counter()
    entries = []
    units = [p for p in o.pairs if p.state == 'changed' and p.kind != 'code']
    for p in units:
        pa, ma = block_plain(p.a, p.first)
        pb, mb = block_plain(p.b, p.first)
        fwd, rev, ids = [], [], []
        for r in rules:
            if r['dir'] == 'forward':
                hits = [(m.start(), m.end(), r['id']) for m in r['pattern'].finditer(ma)]
                if not hits:
                    continue
                if r['counter'] is not None and len(r['counter'].findall(mb)) >= len(hits):
                    continue
                fwd += hits
            else:
                hits = [(m.start(), m.end(), r['id']) for m in r['pattern'].finditer(mb)]
                base = len(r['pattern'].findall(ma)) + (len(r['counter'].findall(ma)) if r['counter'] else 0)
                if len(hits) <= base:
                    continue
                rev += hits
            ids.append(r['id'])
            per_rule[r['id']] += 1
        if ids:
            entries.append((p, ids, pa, pb, fwd, rev))
    blocks = {p.block for p in o.pairs}
    changed_blocks = {p.block for p in o.pairs if p.state in ('changed', 'moved-out', 'moved-in')}
    stats = {'identical': ta == tb, 'pairs': len(o.pairs), 'blocks': len(blocks),
             'changed_blocks': len(changed_blocks), 'units': len(units),
             'moved': sum(p.state == 'moved-out' for p in o.pairs)}
    return entries, per_rule, stats


def cut_text(text, n=MAX_WORDS):
    w = text.split()
    return text if len(w) <= n else ' '.join(w[:n]) + ' \u2026 (cut)'


def render(label, entries, per_rule, rules, stats, max_words):
    notes = OrderedDict((r['id'], r) for r in rules)
    out = ['# Sweep worklist: %s' % label, '']
    if stats['identical']:
        out.append('The rewrite is identical to the original: nothing to evaluate.')
    out.append('Blocks compared (paragraph groups, list items, tables, code blocks): %d; changed: %d. '
               'Changed units evaluated: %d (pairs as numbered by sidebyside.py --max-words %d); '
               'moved sentences, not evaluated: %d.' % (
                   stats['blocks'], stats['changed_blocks'], stats['units'], max_words, stats['moved']))
    out.append('Candidates per rule (units): ' +
               (', '.join('%s %d' % (r, per_rule[r]) for r in notes if per_rule[r]) or 'no candidates') + '.')
    out.append('Rules are evaluated on each changed unit: the changed sentences of the original against the '
               'sentences that replace them. Each item is a candidate.')
    out.append('')
    for p, ids, pa, pb, fwd, rev in entries:
        out.append('## Pair [%d] (section "%s", %s): %s' % (p.n, p.section, p.kind, ', '.join(ids)))
        for i in ids:
            out.append('- %s (%s): %s' % (i, notes[i]['dir'], notes[i]['note']))
        out.append('')
        out.append('ORIGINAL (changed sentences)%s:' % (', matches of forward rules marked' if fwd else ''))
        out.append(cut_text(mark(pa, fwd)) if pa.strip() else '(nothing: added in the rewrite)')
        out.append('')
        out.append('REWRITE (replacement)%s:' % (', matches of reverse rules marked' if rev else ''))
        out.append(cut_text(mark(pb, rev)) if pb.strip() else '(nothing: removed in the rewrite)')
        out.append('')
    if not entries:
        out.append('No candidates.')
    return '\n'.join(out) + '\n'


def main(argv=None):
    ap = argparse.ArgumentParser(description='Worklists of near-synonym traps and added words.',
                                 epilog='Exit 0: done. Exit 2: usage error, bad rules, or no file pair.')
    ap.add_argument('--orig', required=True, help='original file or directory')
    ap.add_argument('--new', required=True, help='rewritten file or directory')
    ap.add_argument('--to', required=True, help='output directory (created if missing)')
    ap.add_argument('--max-words', type=int, default=sidebyside.MAX_WORDS, metavar='N',
                    help='split changed units as sidebyside.py does (default %d); use the same value as '
                         'for sidebyside.py so that the pair numbers agree' % sidebyside.MAX_WORDS)
    ap.add_argument('--rules', action='append', metavar='RULES.tsv',
                    help='rule file; repeat to add more files (default: traps.tsv beside this script)')
    ap.add_argument('--with-logic', action='store_true',
                    help='shortcut for --rules traps.tsv --rules traps-logic.tsv (beside this script), '
                         'plus any --rules given')
    a = ap.parse_args(argv)
    here = os.path.dirname(os.path.abspath(__file__))
    paths = list(a.rules or [])
    if a.with_logic:
        paths = [os.path.join(here, 'traps.tsv'), os.path.join(here, 'traps-logic.tsv')] + paths
    if not paths:
        paths = [os.path.join(here, 'traps.tsv')]
    rules = []
    try:
        for p in paths:
            rules += load_rules(p)
    except (OSError, re.error) as e:
        sys.stderr.write('sweep.py: %s\n' % e)
        return 2
    jobs = sidebyside.file_pairs(a.orig, a.new, a.to, '.worklist.md')
    if jobs is None:
        sys.stderr.write('sweep.py: give two existing files or two existing directories\n')
        return 2
    if not jobs:
        sys.stderr.write('sweep.py: no file pair\n')
        return 2
    table = OrderedDict()
    distinct = units = changed_blocks = blocks = 0
    identical = []
    for pa, pb, dst, label in jobs:
        with open(pa, encoding='utf-8') as f:
            ta = f.read()
        with open(pb, encoding='utf-8') as f:
            tb = f.read()
        entries, per_rule, stats = sweep_pair(ta, tb, label, rules, a.max_words)
        os.makedirs(os.path.dirname(os.path.abspath(dst)), exist_ok=True)
        with open(dst, 'w', encoding='utf-8') as f:
            f.write(render(label, entries, per_rule, rules, stats, a.max_words))
        table[label] = per_rule
        distinct += len(entries)
        units += stats['units']
        blocks += stats['blocks']
        changed_blocks += stats['changed_blocks']
        if stats['identical']:
            identical.append(label)
    ids = [r['id'] for r in rules]
    tot = Counter()
    print('Candidates (units) per rule and file; rules with no candidate are not shown.')
    for label, c in table.items():
        tot.update(c)
    shown = [i for i in ids if tot[i]]
    w = min(max([len(x) for x in table] + [8]), 40)
    print('%-*s %s %6s' % (w, 'File', ' '.join('%8s' % i[:8] for i in shown), 'Total'))
    for label, c in table.items():
        print('%-*s %s %6d' % (w, label[:w], ' '.join('%8d' % c[i] for i in shown), sum(c.values())))
    print('%-*s %s %6d' % (w, 'TOTAL', ' '.join('%8d' % tot[i] for i in shown), sum(tot.values())))
    print()
    print('Candidate units per rule, most first (rule files: %s):' % ', '.join(os.path.basename(p) for p in paths))
    for i, n in sorted(tot.items(), key=lambda kv: (-kv[1], kv[0])):
        if n:
            print('  %-24s %6d' % (i, n))
    print('  %-24s %6d  (rule hits; a unit hit by several rules counts once per rule)' % ('TOTAL', sum(tot.values())))
    print('Distinct units with at least one candidate: %d' % distinct)
    print('Blocks compared: %d; changed: %d; changed units evaluated: %d%s' % (
        blocks, changed_blocks, units, ('; identical files: ' + ', '.join(identical)) if identical else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main())
