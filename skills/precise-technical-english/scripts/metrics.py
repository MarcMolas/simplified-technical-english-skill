#!/usr/bin/env python3
"""Measure Markdown documents, or compare originals with their rewrites.

Usage:
  python3 metrics.py PATH [PATH ...] [--json OUT.json] [--md OUT.md]
  python3 metrics.py --compare ORIG NEW [--json OUT.json] [--md OUT.md]

PATH is a file or a directory (searched recursively for *.md; hidden
directories are skipped). In compare mode ORIG and NEW are two files, or two
directories whose files are paired by relative path; the output starts with
the table "Length ratio and connectives", then gives original, rewrite, and
delta for every measure, per document and for the whole set.

What it measures
  Size          raw words (as wc -w), prose words (see below), characters,
                headings, tables, table rows, code blocks, list items,
                paragraphs.
  Sentences     words per sentence: count, mean, median, 90th percentile,
                maximum, share over 35 words, share under 8 words. Table
                cells and list items without final punctuation are fragments
                and are counted apart.
  Paragraphs    mean and maximum sentences per paragraph.
  Readability   Flesch Reading Ease, Flesch-Kincaid Grade, Gunning Fog, SMOG,
                Coleman-Liau, Automated Readability Index, on prose sentences.
                Syllables are estimated (vowel groups). THESE FORMULAS
                MEASURE SENTENCE LENGTH AND WORD LENGTH ONLY, NOT CLARITY.
  Vocabulary    distinct word forms; type-token ratio as the mean over
                consecutive 1,000-word windows (the whole text when shorter).
  Coherence     the share of non-first sentences of paragraphs that have a
                visible link to the sentence before (a shared content word,
                a starting pronoun or demonstrative, or a connecting word);
                the counts of used-before-defined abbreviations and of
                forward references (candidates, as in lint.py).
  Table cells   count, mean, 90th percentile, and maximum words per cell,
                share of cells over 80 words, share of the prose words that
                are in cells; a note when more than half of the prose words
                are in cells (the sentence statistics then describe less
                than half of the document).
  Diagnostics   per 1,000 prose words, as candidates (see diagnostics.py):
                semicolons, passive candidates, lowercase "may", lowercase
                "should", vague words, intensifiers and hedges,
                sentence-initial bare pronouns, logical connectives (one
                figure), "of", possessive "'s", articles.
Words are whitespace tokens after Markdown clean-up; an inline code span is
one word; code blocks and headings are not prose words.

What it does not prove: nothing here measures meaning, precision, or
correctness. A better score does not mean a better text. The diagnostics
are pattern counts and include false hits.

Exit codes: 0 done; 2 usage error or a path that does not exist.
"""

import argparse
import datetime
import json
import math
import os
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import mdtext  # noqa: E402
import diagnostics  # noqa: E402

NOTE = ('Diagnostics are pattern counts (candidates). Readability formulas measure sentence '
        'and word length only, not clarity.')
DIAG = ['semicolon', 'passive', 'may', 'should', 'vague', 'intensifier', 'initial_pronoun',
        'connective', 'of', 'possessive', 'article']


def collect(doc):
    b = doc.blocks
    raw = {
        'raw_words': len(doc.text.split()), 'chars': len(doc.text),
        'headings': sum(1 for x in b if x.kind == 'heading'),
        'tables': sum(1 for x in b if x.kind == 'table'),
        'table_rows': sum(1 for x in b if x.kind == 'table' for r in x.rows if not r.delimiter),
        'code_blocks': sum(1 for x in b if x.kind == 'code'),
        'list_items': sum(1 for x in b if x.kind == 'item'),
        'paragraphs': sum(1 for u in doc.units if u.kind in ('para', 'quote')),
        'prose_words': sum(mdtext.count_words(u.text) for u in doc.units),
        'sent': [], 'frag': [], 'para': [], 'words': [],
        'rd_w': 0, 'rd_s': 0, 'rd_syl': 0, 'rd_poly': 0, 'rd_let': 0,
        'diag': {k: 0 for k in DIAG}, 'ttr': [], 'ttr_whole': None,
        'cells': [mdtext.count_words(u.text) for u in doc.units if u.kind == 'cell'],
    }
    k, n = diagnostics.cohesion(doc)
    raw['coh_linked'], raw['coh_pairs'] = k, n
    raw['ubd'] = len(diagnostics.abbreviations_before_definition(doc))
    raw['fwd'] = len(diagnostics.forward_refs(doc))
    per_para = {}
    for u in doc.units:
        raw['words'] += [t.lower() for t in mdtext.plain_tokens(u.text) if mdtext.is_wordlike(t)]
    for s in doc.sentences:
        h = diagnostics.find(s.text)
        for k in ('semicolon', 'passive', 'vague', 'intensifier', 'connective', 'of', 'possessive',
                  'article'):
            raw['diag'][k] += len(h[k])
        raw['diag']['may'] += sum(1 for x in h['modal'] if x[2] == 'may')
        raw['diag']['should'] += sum(1 for x in h['modal'] if x[2] == 'should')
        raw['diag']['initial_pronoun'] += len(h['initial_pronoun'])
        if s.fragment:
            raw['frag'].append(s.words)
            continue
        raw['sent'].append(s.words)
        if s.para_id >= 0:
            per_para[s.para_id] = per_para.get(s.para_id, 0) + 1
        toks = mdtext.plain_tokens(s.text)
        raw['rd_s'] += 1
        raw['rd_w'] += len(toks)
        for t in toks:
            sy = mdtext.syllables(t)
            raw['rd_syl'] += sy
            raw['rd_poly'] += sy >= 3
            raw['rd_let'] += 5 if mdtext.is_code(t) else sum(ch.isalnum() for ch in t)
    raw['para'] = list(per_para.values())
    w = raw['words']
    if len(w) >= 1000:
        raw['ttr'] = [len(set(w[i:i + 1000])) / 1000 for i in range(0, len(w) - 999, 1000)]
    elif w:
        raw['ttr_whole'] = len(set(w)) / len(w)
    return raw


def pool(raws):
    out = None
    for r in raws:
        if out is None:
            out = json.loads(json.dumps(r))
            out['ttr_whole'] = [r['ttr_whole']] if r['ttr_whole'] is not None else []
            continue
        for k, v in r.items():
            if k == 'diag':
                for kk in v:
                    out[k][kk] += v[kk]
            elif k == 'ttr_whole':
                if v is not None:
                    out[k].append(v)
            elif isinstance(v, list):
                out[k] += v
            else:
                out[k] += v
    if out is not None:
        tw = out['ttr_whole']
        out['ttr_whole'] = statistics.mean(tw) if (tw and not out['ttr']) else None
    return out


def pct(v, p):
    if not v:
        return 0.0
    v = sorted(v)
    k = (len(v) - 1) * p / 100
    f, c = math.floor(k), math.ceil(k)
    return v[f] + (v[c] - v[f]) * (k - f)


def r1(x):
    return round(float(x), 1)


def summarize(raw):
    sl, n = raw['sent'], len(raw['sent'])
    pw = raw['prose_words'] or 1
    W, S = raw['rd_w'], raw['rd_s']
    out = {
        'size': {k: raw[k] for k in ('raw_words', 'prose_words', 'chars', 'headings', 'tables',
                                     'table_rows', 'code_blocks', 'list_items', 'paragraphs')},
        'sentences': {
            'count': n, 'mean': r1(statistics.mean(sl)) if sl else 0.0,
            'median': r1(statistics.median(sl)) if sl else 0.0, 'p90': r1(pct(sl, 90)),
            'max': max(sl) if sl else 0,
            'over35_pct': r1(100 * sum(x > 35 for x in sl) / n) if n else 0.0,
            'under8_pct': r1(100 * sum(x < 8 for x in sl) / n) if n else 0.0,
            'fragments': len(raw['frag']),
        },
        'paragraphs': {'mean_sentences': r1(statistics.mean(raw['para'])) if raw['para'] else 0.0,
                       'max_sentences': max(raw['para']) if raw['para'] else 0},
    }
    if W and S:
        wps, spw = W / S, raw['rd_syl'] / W
        out['readability'] = {
            'flesch_reading_ease': r1(206.835 - 1.015 * wps - 84.6 * spw),
            'flesch_kincaid_grade': r1(0.39 * wps + 11.8 * spw - 15.59),
            'gunning_fog': r1(0.4 * (wps + 100 * raw['rd_poly'] / W)),
            'smog': r1(1.0430 * math.sqrt(raw['rd_poly'] * 30 / S) + 3.1291),
            'coleman_liau': r1(0.0588 * 100 * raw['rd_let'] / W - 0.296 * 100 * S / W - 15.8),
            'ari': r1(4.71 * raw['rd_let'] / W + 0.5 * wps - 21.43)}
    else:
        out['readability'] = {k: 0.0 for k in ('flesch_reading_ease', 'flesch_kincaid_grade',
                                               'gunning_fog', 'smog', 'coleman_liau', 'ari')}
    w = raw['words']
    ttr = statistics.mean(raw['ttr']) if raw['ttr'] else (raw['ttr_whole'] or 0.0)
    out['vocabulary'] = {'distinct_forms': len(set(w)), 'ttr_1000': round(ttr, 3),
                         'ttr_basis': ('mean of %d windows of 1,000 words' % len(raw['ttr'])
                                       if raw['ttr'] else 'whole text (under 1,000 words)')}
    cl = raw['cells']
    out['coherence'] = {
        'linked_share': r1(100 * raw['coh_linked'] / raw['coh_pairs']) if raw['coh_pairs'] else 0.0,
        'linked': raw['coh_linked'], 'sentence_pairs': raw['coh_pairs'],
        'used_before_defined': raw['ubd'], 'forward_references': raw['fwd'],
        '_note': 'linked_share: share of the non-first sentences of paragraphs that have a visible link '
                 '(a shared content word, a starting pronoun or demonstrative, or a connecting word) to '
                 'the sentence before; candidates counted as in lint.py'}
    out['cells'] = {
        'count': len(cl), 'mean': r1(statistics.mean(cl)) if cl else 0.0, 'p90': r1(pct(cl, 90)),
        'max': max(cl) if cl else 0, 'over80_pct': r1(100 * sum(x > 80 for x in cl) / len(cl)) if cl else 0.0,
        'share_of_prose_words': r1(100 * sum(cl) / pw) if cl else 0.0}
    out['diagnostics'] = {'_note': NOTE, 'counts': dict(raw['diag']),
                          'per_1000_prose_words': {k: r1(1000 * v / pw) for k, v in raw['diag'].items()}}
    return out


def rate(k):
    return lambda m: m['diagnostics']['per_1000_prose_words'][k]


MAIN = [('Words', lambda m: m['size']['raw_words']), ('Prose w', lambda m: m['size']['prose_words']),
        ('Sent', lambda m: m['sentences']['count']), ('Mean', lambda m: m['sentences']['mean']),
        ('Med', lambda m: m['sentences']['median']), ('P90', lambda m: m['sentences']['p90']),
        ('Max', lambda m: m['sentences']['max']), ('%>35', lambda m: m['sentences']['over35_pct']),
        ('%<8', lambda m: m['sentences']['under8_pct']), ('Frag', lambda m: m['sentences']['fragments']),
        ('S/Para', lambda m: m['paragraphs']['mean_sentences']),
        ('MaxS/P', lambda m: m['paragraphs']['max_sentences'])]
READ = [('FRE', lambda m: m['readability']['flesch_reading_ease']),
        ('FKGL', lambda m: m['readability']['flesch_kincaid_grade']),
        ('Fog', lambda m: m['readability']['gunning_fog']), ('SMOG', lambda m: m['readability']['smog']),
        ('CLI', lambda m: m['readability']['coleman_liau']), ('ARI', lambda m: m['readability']['ari'])]
SIZE = [('Chars', lambda m: m['size']['chars']), ('Head', lambda m: m['size']['headings']),
        ('Tables', lambda m: m['size']['tables']), ('Rows', lambda m: m['size']['table_rows']),
        ('Code', lambda m: m['size']['code_blocks']), ('Items', lambda m: m['size']['list_items']),
        ('Paras', lambda m: m['size']['paragraphs']), ('Forms', lambda m: m['vocabulary']['distinct_forms']),
        ('TTR1k', lambda m: m['vocabulary']['ttr_1000'], '%.3f')]
COH = [('Linked%', lambda m: m['coherence']['linked_share']),
       ('Pairs', lambda m: m['coherence']['sentence_pairs']),
       ('UsedBefDef', lambda m: m['coherence']['used_before_defined']),
       ('FwdRef', lambda m: m['coherence']['forward_references']),
       ('Cells', lambda m: m['cells']['count']), ('CellMean', lambda m: m['cells']['mean']),
       ('CellP90', lambda m: m['cells']['p90']), ('CellMax', lambda m: m['cells']['max']),
       ('%Cell>80', lambda m: m['cells']['over80_pct']), ('%WordsInCells', lambda m: m['cells']['share_of_prose_words'])]
COH_TITLE = ('Coherence and table cells (Linked%: non-first sentences of paragraphs with a link to the '
             'sentence before; cell statistics in words, apart from the sentence statistics)')


def cell_notes(named):
    out = []
    for name, m in named:
        if m['cells']['share_of_prose_words'] > 50:
            out.append('Note: %s: %.1f%% of the prose words are in table cells; sentence statistics describe '
                       'less than half of this document.' % (name, m['cells']['share_of_prose_words']))
    return out


DIAGC = [(';', rate('semicolon')), ('pass', rate('passive')), ('may', rate('may')),
         ('should', rate('should')), ('vague', rate('vague')), ('int/hedge', rate('intensifier')),
         ('pron1', rate('initial_pronoun')), ('connect', rate('connective')), ('of', rate('of')),
         ("'s", rate('possessive')), ('artic', rate('article'))]


def fmt(v, f=None):
    if f and isinstance(v, float):
        return f % v
    if isinstance(v, float):
        return '%.1f' % v if abs(v) < 1000 else '%.0f' % v
    return str(v)


def render(rows, cols, md, title, namew=52):
    heads = ['Document'] + [c[0] for c in cols]
    table = []
    for name, vals in rows:
        table.append([name] + [fmt(v, c[2] if len(c) > 2 else None) for c, v in zip(cols, vals)])
    out = [('### ' if md else '== ') + title + ('' if md else ' =='), '']
    if md:
        out.append('| ' + ' | '.join(heads) + ' |')
        out.append('|' + '|'.join(['---'] + ['---:'] * len(cols)) + '|')
        out += ['| ' + ' | '.join(r) + ' |' for r in table]
    else:
        wd = [max(len(heads[i]), *(len(r[i]) for r in table)) for i in range(len(heads))]
        wd[0] = min(wd[0], namew)
        out.append('  '.join(h.ljust(wd[0]) if i == 0 else h.rjust(wd[i]) for i, h in enumerate(heads)))
        for r in table:
            nm = r[0] if len(r[0]) <= wd[0] else r[0][:wd[0] - 1] + '…'
            out.append('  '.join([nm.ljust(wd[0])] + [r[i].rjust(wd[i]) for i in range(1, len(r))]))
    out.append('')
    return '\n'.join(out)


def vals(cols, m):
    return [c[1](m) for c in cols]


def report_single(docs, corpus, md):
    rows = [(n, m) for n, m in docs.items()] + [('SET (%d files)' % len(docs), corpus)]
    parts = ['# Metrics\n' if md else '', 'NOTE: ' + NOTE + '\n']
    for title, cols in (('Sentences (words per sentence) and paragraphs', MAIN),
                        ('Readability (sentence and word length only)', READ),
                        ('Size and vocabulary', SIZE),
                        ('Diagnostics per 1,000 prose words (candidates)', DIAGC),
                        (COH_TITLE, COH)):
        parts.append(render([(n, vals(cols, m)) for n, m in rows], cols, md, title))
    parts += cell_notes(rows)
    return '\n'.join(parts)


def delta(cols, a, b):
    out = []
    for c in cols:
        d = c[1](b) - c[1](a)
        out.append(round(d, 3) if isinstance(d, float) else d)
    return out


LR_COLS = [('Orig words', None), ('New words', None), ('Ratio', None, '%.3f'), ('Flag', None),
           ('Conn/1k orig', None), ('Conn/1k new', None), ('Conn delta', None)]
RATIO_HIGH, RATIO_LOW = 1.10, 0.75
LR_NOTE = ('The length ratio is a signal, not a target: a ratio above %.2f or below %.2f is flagged '
           '"look" so that a person finds the cause (over-splitting, repeated nouns, dropped content). '
           'Do not pad or cut text to move the ratio.' % (RATIO_HIGH, RATIO_LOW))


def lr_row(a, b):
    wa, wb = a['size']['prose_words'], b['size']['prose_words']
    ca = a['diagnostics']['per_1000_prose_words']['connective']
    cb = b['diagnostics']['per_1000_prose_words']['connective']
    r = (wb / wa) if wa else 0.0
    flag = 'look' if (r > RATIO_HIGH or r < RATIO_LOW) else ''
    return [wa, wb, r, flag, ca, cb, round(cb - ca, 1)]


def report_compare(pairs, ca, cb, md, unpaired):
    parts = ['# Metrics: original and rewrite\n' if md else '', 'NOTE: ' + NOTE + '\n']
    rows = [(n, lr_row(a, b)) for n, (a, b) in pairs.items()] + [('SET', lr_row(ca, cb))]
    parts.append(LR_NOTE + '\n')
    parts.append(render(rows, LR_COLS, md, 'Length ratio and connectives (prose words; ratio = new / orig)'))
    allp = list(pairs.items()) + [('SET', (ca, cb))]
    for title, cols in (('Sentences and paragraphs', MAIN), ('Readability (sentence and word length only)', READ),
                        ('Size and vocabulary', SIZE),
                        ('Diagnostics per 1,000 prose words (candidates)', DIAGC),
                        (COH_TITLE, COH)):
        rows = []
        for n, (a, b) in allp:
            rows += [('orig  ' + n, vals(cols, a)), ('new   ' + n, vals(cols, b)),
                     ('delta ' + n, delta(cols, a, b))]
        parts.append(render(rows, cols, md, title, namew=60))
    parts += cell_notes([('orig ' + n, a) for n, (a, b) in allp] + [('new ' + n, b) for n, (a, b) in allp])
    if unpaired:
        parts.append('Unpaired files: ' + ', '.join(unpaired) + '\n')
    return '\n'.join(parts)


def gather(path):
    if os.path.isdir(path):
        return {rel: os.path.join(path, rel) for rel in mdtext.md_files(path)}
    if os.path.isfile(path):
        return {os.path.basename(path): path}
    sys.stderr.write('metrics.py: not found: %s\n' % path)
    sys.exit(2)


def write(path, text):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)


def main(argv=None):
    ap = argparse.ArgumentParser(description='Measure Markdown documents, or compare originals with rewrites.',
                                 epilog=NOTE)
    ap.add_argument('paths', nargs='*', help='files or directories')
    ap.add_argument('--compare', nargs=2, metavar=('ORIG', 'NEW'),
                    help='two files, or two directories paired by relative path')
    ap.add_argument('--json', metavar='OUT.json')
    ap.add_argument('--md', metavar='OUT.md')
    a = ap.parse_args(argv)
    meta = {'generated': datetime.date.today().isoformat(), 'note': NOTE}
    if a.compare:
        if a.paths:
            ap.error('--compare takes two paths and no others')
        fa, fb = gather(a.compare[0]), gather(a.compare[1])
        if os.path.isfile(a.compare[0]) and os.path.isfile(a.compare[1]):
            fb = {list(fa)[0]: a.compare[1]}
        common = sorted(set(fa) & set(fb))
        if not common:
            sys.stderr.write('metrics.py: no files to pair\n')
            return 2
        ra, rb, pairs = [], [], {}
        for rel in common:
            x, y = collect(mdtext.load(fa[rel])), collect(mdtext.load(fb[rel]))
            ra.append(x)
            rb.append(y)
            pairs[rel] = (summarize(x), summarize(y))
        ca, cb = summarize(pool(ra)), summarize(pool(rb))
        unpaired = sorted(set(fa) ^ set(fb))
        print(report_compare(pairs, ca, cb, False, unpaired))
        if a.md:
            write(a.md, report_compare(pairs, ca, cb, True, unpaired))
        if a.json:
            meta.update({'mode': 'compare', 'pairs': {k: {'original': x, 'rewrite': y,
                                                          'length_ratio': lr_row(x, y)[2],
                                                          'length_ratio_flag': lr_row(x, y)[3]}
                                                      for k, (x, y) in pairs.items()},
                         'set': {'original': ca, 'rewrite': cb, 'length_ratio': lr_row(ca, cb)[2],
                                 'length_ratio_flag': lr_row(ca, cb)[3]},
                         'length_ratio_note': LR_NOTE,
                         'unpaired': unpaired})
            write(a.json, json.dumps(meta, indent=1, ensure_ascii=False))
        return 0
    if not a.paths:
        ap.error('give at least one path, or --compare ORIG NEW')
    files = {}
    for p in a.paths:
        files.update(gather(p))
    raws, docs = [], {}
    for label, p in files.items():
        r = collect(mdtext.load(p))
        raws.append(r)
        docs[label] = summarize(r)
    corpus = summarize(pool(raws))
    print(report_single(docs, corpus, False))
    if a.md:
        write(a.md, report_single(docs, corpus, True))
    if a.json:
        meta.update({'mode': 'single', 'documents': docs, 'set': corpus})
        write(a.json, json.dumps(meta, indent=1, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
