#!/usr/bin/env python3
"""List places in a Markdown file that deserve a second look.

Usage:
  python3 lint.py FILE.md [--glossary PATH] [--known PATH] [--long N] [--max N]

Every item is a CANDIDATE. None of these is an error by itself: the script
matches patterns and does not read meaning. It proves nothing about the
precision of the text, and it misses problems that no pattern shows (a
wrong term, a lost condition, an invented actor). Code blocks, inline code,
and headings are never checked.

Categories, in the order printed:
  long-sentence      over N words (default 35; --long N)
  chain              a sentence with three or more semicolons, or with three
                     or more "and" that start a new clause (four clauses)
  staccato           five or more consecutive sentences under 10 words in one
                     paragraph, list item, or table cell
  initial-pronoun    a sentence that starts with This, It, They, These, or
                     Those followed by a verb
  ambiguous-modal    lowercase may, might, should, could (uppercase
                     requirement keywords are exempt)
  vague              several, some, soon, etc., appropriate, adequate,
                     significant, as needed, and the like
  intensifier-hedge  very, clearly, simply, perhaps, seems to, and the like
  filler             it should be noted that, in order to, the fact that,
                     basically, and the like
  noun-for-verb      make a decision, perform an analysis, carry out a check,
                     and the like
  acronym            an all-capitals token of 2 to 6 letters whose first
                     occurrence has no expansion in parentheses just before
                     or after it; standard identifiers that technical
                     readers know (HTTP, TLS, JSON, API, UTC, ...), a token
                     that is part of a name of the glossary or of --known,
                     and a token with a parenthesized or quoted expansion
                     within 12 words are skipped. A candidate for a term
                     question, not an error.
  also-if            "also if", "also when", or ", also the", which often
                     stand for "even if", "even when", or "including the"
                     (a common calque)
  used-before-defined
                     an abbreviation whose expansion ("long form (ABBR)",
                     "ABBR (long form)", "ABBR, the long form,") comes later
                     in the file than its first use; with --glossary, a
                     glossary term used before the sentence that defines it
                     ("X is", "X means", "called X")
  forward-reference  a reference to a later section of the same document
                     ("Section 6" under section 4, "below", "later in this
                     document"); all are listed, marked "pointer" when the
                     sentence says that it points ("describes", "see") and
                     "unmarked" otherwise. The script cannot tell whether a
                     sentence needs the later content: that is for the reader.
  unlinked-sentence  in a paragraph of three or more sentences, a sentence
                     (not the first) that shares no content word (by stem)
                     with the sentence before it, does not start with a
                     pronoun or a demonstrative, and has no connecting word
                     near its start
  mixed-spelling     both spellings of one stem in the file: -ise/-ize,
                     -yse/-yze, -our/-or, -re/-er
  term-variant       with --glossary: a name from the not-to-use column of
                     the glossary table
--glossary PATH: a Markdown table with a term column ("Term", "Names to
use", or "Name"; several names in one cell separated by ";") and a
not-to-use column ("Do not use", "Never", or "Names not to use"). A
not-to-use cell is split at ";" and "," outside quotation marks; a part
that is a sentence with conditions (it contains words such as "for",
"except", "unless", "when", "as", or, outside quotation marks, has more
than 3 words between commas) is not
matched and is listed once at the end, "check by hand". Without a usable
table the script prints which headers it found and exits with 2. The names
of the glossary and of --known are also skipped by the acronym category.
  passive            passive candidates, for information only (a passive is
                     correct when the actor is unknown or irrelevant)
--max N limits the items printed per category (default 40); the counts at the
end are always complete.

Exit codes: 0 done (candidates or none); 2 usage error, unreadable file, or a
glossary without a usable table.
"""

import argparse
import os
import re
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import mdtext  # noqa: E402
import diagnostics  # noqa: E402

HEADER = 'Candidates for a second look. None of these is an error by itself.'
CATS = [
    ('long-sentence', 'Sentences over {long} words'),
    ('chain', 'Chains: 3+ semicolons or 4+ "and"-joined clauses in one sentence'),
    ('staccato', 'Runs of 5+ sentences under 10 words'),
    ('initial-pronoun', 'Sentences that start with a bare pronoun'),
    ('ambiguous-modal', 'Lowercase may, might, should, could'),
    ('vague', 'Vague words of quantity, degree, or time'),
    ('intensifier-hedge', 'Intensifiers and hedges'),
    ('filler', 'Filler phrases'),
    ('noun-for-verb', 'A light verb with an action noun'),
    ('acronym', 'Acronyms without an expansion at first use (candidates for a term question, not errors)'),
    ('also-if', '"also if", "also when", ", also the" (often meant: even if, even when, including the)'),
    ('used-before-defined', 'Abbreviations or glossary terms used before their expansion or definition'),
    ('forward-reference', 'References to a later section (all are listed; "pointer" = marked as a pointer the '
                          'reader can skip; the others may need content that comes later)'),
    ('unlinked-sentence', 'Sentences with no visible link to the sentence before (paragraphs of 3+ sentences)'),
    ('mixed-spelling', 'Two spellings of one stem in the file'),
    ('term-variant', 'Names that the glossary says not to use'),
    ('passive', 'Passive candidates (information only)'),
]
ACRONYM_OK = set('''
API APIs URL URLs URI URIs URN HTTP HTTPS HTTP2 TLS SSL DTLS TCP UDP IP IPv QUIC DNS DHCP NTP SSH SFTP
FTP SMTP IMAP POP MIME VPN LAN WAN NAT MAC ARP VLAN BGP OSPF MTU QoS ICMP SNMP LDAP SAML OAuth OIDC SSO
MFA JWT JWS JWE JSON XML YAML TOML HTML CSS SVG PNG JPEG GIF PDF CSV TSV UTF ASCII REST RPC gRPC SOAP
GraphQL SQL NoSQL ACID CRUD ORM CLI GUI SDK IDE CI CD VM VMs OS UI UX ID IDs UUID GUID CPU CPUs GPU
GPUs RAM ROM SSD HDD NVMe USB BIOS UEFI IO IoT DMA IRQ AES RSA SHA HMAC MD ECDSA ECDH PKI CA CAs CRL
OCSP CSR PEM DER TOTP OTP PIN PII GDPR HIPAA PCI DSS SOC ISO IEC IEEE IETF RFC RFCs W3C NIST FIPS ANSI
ASCII OWASP CVE CVSS SLA SLO SLI KPI RTO RPO TTL MTBF MTTR UTC GMT ETA FAQ README TODO AI ML LLM NLP
OK US UK EU UN AM PM KB MB GB TB PB KiB MiB GiB TiB Hz kHz MHz GHz AC DC PC TV
'''.split())
RFC_WORDS = {'MUST', 'SHALL', 'SHOULD', 'MAY', 'NOT', 'REQUIRED', 'RECOMMENDED', 'OPTIONAL'}
ROMAN = re.compile(r'^(?=[IVXLC]+$)M*(C[MD]|D?C{0,3})(X[CL]|L?X{0,3})(I[XV]|V?I{0,3})$')
ACRO_RE = re.compile(r'(?<![\w`-])([A-Z]{2,6})s?(?![\w`-])')
SPELL_FAMILIES = [
    ('-ise/-ize', re.compile(r'^([a-z]{3,})i([sz])(e|es|ed|ing|ation|ations|er|ers)$')),
    ('-yse/-yze', re.compile(r'^([a-z]{2,})y([sz])(e|es|ed|ing|er|ers)$')),
    ('-our/-or', re.compile(r'^(colo|favo|behavio|hono|labo|neighbo|rumo|humo|harbo|vigo|flavo|'
                            r'endeavo|armo|savo|odo|rigo|vapo|cando|clamo|splendo|ardo|tumo|valo|'
                            r'parlo|fervo)(u?)r(s|ed|ing|able|ite|ites|al)?$')),
    ('-re/-er', re.compile(r'^(cent|met|lit|theat|fib|calib|sab|spect|somb|meag|lust|kilomet|'
                           r'millimet|centimet)(re|er)(s|d|ed)?$')),
]


def expansion_near(text, a, b, n=12):
    """True when a parenthesized or quoted text of two words or more is within n
    words before or after text[a:b]."""
    before = text[:a].split()
    after = text[b:].split()
    window = ' '.join(before[-n:]) + ' \u2400 ' + ' '.join(after[:n])
    return bool(re.search(r'\(\s*[A-Za-z][\w-]*(?:\s+[\w-]+)+\s*\)|["\u201c][A-Za-z][\w-]*(?:\s+[\w-]+)+["\u201d]',
                          window))


def text_of(t, a, b):
    return t[a:b]


def read_known(path):
    """One acronym or name per line; blank lines and # comments are skipped."""
    with open(path, encoding='utf-8') as f:
        return {l.strip() for l in f if l.strip() and not l.strip().startswith('#')}


TERM_HEADERS = ('term', 'names to use', 'name')
NOTUSE_HEADERS = ('do not use', 'never', 'names not to use')
COND_RE = re.compile(r'\b(?:for|except|unless|when|as|if|outside|only|without|in any|said of|in|on|by|any)\b', re.I)


class GlossaryError(Exception):
    pass


class Glossary:
    """Names and not-to-use names from the Markdown glossary table(s) whose
    header has a term column (Term, Names to use, Name) and a not-to-use
    column (Do not use, Never, Names not to use)."""

    def __init__(self, path):
        with open(path, encoding='utf-8') as f:
            lines = f.read().split('\n')
        self.variants, self.names, self.conditional, headers = {}, [], [], []
        head, usable = None, 0
        for line in lines:
            if not line.strip().startswith('|'):
                head = None
                continue
            if mdtext.DELIM_ROW_RE.match(line):
                continue
            cells = [c.strip() for c in mdtext.split_cells(line)]
            if head is None:
                low = [re.sub(r'\s*\(.*\)\s*$', '', c.lower()).strip() for c in cells]
                headers.append(' | '.join(cells))
                ti = next((i for i, c in enumerate(low) if c in TERM_HEADERS), -1)
                di = next((i for i, c in enumerate(low) if c in NOTUSE_HEADERS), -1)
                head = (ti, di)
                usable += ti >= 0
                continue
            ti, di = head
            if ti < 0 or ti >= len(cells):
                continue
            names = [re.sub(r'[`*"\u201c\u201d]', '', n).strip() for n in cells[ti].split(';')]
            names = [n for n in names if n and n not in ('-', '\u2014') and len(n.split()) <= 6]
            if not names:
                continue
            preferred = names[0]
            self.names += names
            if di < 0 or di >= len(cells):
                continue
            for seg in self.segments(cells[di]):
                if seg is None:
                    continue
                kind, v = seg
                if kind == 'name':
                    if v.lower() not in (n.lower() for n in names):
                        self.variants[v.lower()] = preferred
                elif v not in self.conditional:
                    self.conditional.append(v)
        if not usable:
            raise GlossaryError(
                'no usable table in %s. Headers found: %s. Accepted: a term column named %s, and a '
                'not-to-use column named %s.' % (path, '; '.join(headers) or 'none',
                                                  ' or '.join('"%s"' % h.title() for h in TERM_HEADERS),
                                                  ' or '.join('"%s"' % h.capitalize() for h in NOTUSE_HEADERS)))

    @staticmethod
    def segments(cell):
        """('name', text) for a simple name, ('conditional', text) for a part
        that is a sentence with conditions."""
        out, chunks, cur, inq = [], [], '', False
        for ch in cell:          # split at ";" outside quotation marks
            if ch == '"':
                inq = not inq
            elif ch == '\u201c':
                inq = True
            elif ch == '\u201d':
                inq = False
            if ch == ';' and not inq:
                chunks.append(cur)
                cur = ''
            else:
                cur += ch
        chunks.append(cur)
        qrx = re.compile(r'"([^"]+)"|\u201c([^\u201d]+)\u201d')
        for c in chunks:
            c = re.sub(r'[`*]', '', c).strip()
            if not c or c in ('-', '\u2014'):
                continue
            quoted = [m.group(1) or m.group(2) for m in qrx.finditer(c)]
            if quoted:
                rest = qrx.sub(' ', c)
                if re.fullmatch(r'[\s,]*(?:(?:or|and|nor)[\s,]+)*[\s,]*', rest) or \
                        re.fullmatch(r'(?:[\s,]|\bor\b|\band\b|\bnor\b)*', rest):
                    out += [('name', q.strip()) for q in quoted if q.strip()]
                else:
                    out.append(('conditional', c))
                continue
            parts = [x.strip() for x in c.split(',') if x.strip()]
            if all(len(x.split()) <= 3 and not COND_RE.search(x) for x in parts):
                out += [('name', x) for x in parts]
            else:
                out.append(('conditional', c))
        return out


ALSO_RE = re.compile(r'\balso\s+(?:if|when)\b|(?:^|[,;(]\s*)(also\s+the)\b', re.I)


def lint(doc, long_n=35, glossary=None, known=()):
    variants = glossary.variants if glossary else None
    names = list(known) + (glossary.names if glossary else [])
    name_words = {w for n in names for w in re.findall(r'[A-Z][A-Z0-9]{1,5}', n)}
    items = defaultdict(list)

    def add(cat, s, a, b, label, key=0):
        items[cat].append((key, s.line, '%s | %s' % (label, mdtext.snippet(s.text, a, b, 160))))
    unit_sents = defaultdict(list)
    acr_seen = {}
    spell = defaultdict(lambda: defaultdict(list))   # (family, stem) -> variant -> [(line, word)]
    vre = None
    if variants:
        vre = re.compile(r'(?<![\w-])(' + '|'.join(re.escape(v) for v in sorted(variants, key=len, reverse=True))
                         + r')(?![\w-])', re.I)
    for idx, s in enumerate(doc.sentences):
        h = diagnostics.find(s.text)
        if not s.fragment and s.words > long_n:
            items['long-sentence'].append((s.words, s.line, '[%d words] %s' % (s.words, mdtext.truncate(s.text))))
        nand = len(h['and_clause'])
        if len(h['semicolon']) >= 3 or nand >= 3:
            items['chain'].append((max(len(h['semicolon']), nand), s.line, '[%d semicolons, %d "and" clauses] %s' % (
                len(h['semicolon']), nand, mdtext.truncate(s.text))))
        unit_sents[s.unit].append(s)
        for x in h['initial_pronoun']:
            add('initial-pronoun', s, x[0], x[1], x[2])
        for x in h['modal']:
            add('ambiguous-modal', s, x[0], x[1], x[2])
        for x in h['vague']:
            add('vague', s, x[0], x[1], x[2])
        for x in h['intensifier']:
            add('intensifier-hedge', s, x[0], x[1], x[2])
        for x in h['filler']:
            add('filler', s, x[0], x[1], x[2])
        for x in h['noun_for_verb']:
            add('noun-for-verb', s, x[0], x[1], x[2])
        for x in h['passive']:
            add('passive', s, x[0], x[1], x[2])
        masked = diagnostics.mask_code(s.text)
        for m in ACRO_RE.finditer(masked):
            ac = m.group(1)
            if ac in acr_seen or ac in ACRONYM_OK or ac in known or ac in name_words or ac in RFC_WORDS \
                    or ROMAN.match(ac):
                continue
            if expansion_near(masked, m.start(), m.end()):
                acr_seen[ac] = True
                continue
            before = masked[max(0, m.start() - 1):m.start()]
            after = masked[m.end():m.end() + 2]
            expanded = (before == '(' and masked[m.end():m.end() + 1] == ')') or after.startswith(' (') \
                or after.startswith('(')
            acr_seen[ac] = True
            if not expanded:
                add('acronym', s, m.start(1), m.end(1), ac)
        for a, b, w in diagnostics.tokens_with_offsets(masked):
            lw = w.lower()
            for fam, rx in SPELL_FAMILIES:
                mm = rx.match(lw)
                if mm:
                    spell[(fam, mm.group(1))][mm.group(2)].append((s.line, w))
        for m in ALSO_RE.finditer(masked):
            a0 = m.start(1) if m.group(1) else m.start()
            add('also-if', s, a0, m.end(), text_of(s.text, a0, m.end()))
        if vre is not None:
            for m in vre.finditer(masked):
                add('term-variant', s, m.start(), m.end(), '%s -> %s' % (m.group(1), variants[m.group(1).lower()]))
    for key, ss in unit_sents.items():
        run = []
        for s in ss + [None]:
            if s is not None and not s.fragment and s.words < 10:
                run.append(s)
                continue
            if len(run) >= 5:
                items['staccato'].append((len(run), run[0].line, '[%d sentences under 10 words] %s' % (
                    len(run), mdtext.truncate(' '.join(x.text for x in run)))))
            run = []
    for ab, first, dfn in diagnostics.abbreviations_before_definition(doc):
        items['used-before-defined'].append((0, first.line, '%s: first use L%d, expansion at L%d | %s' % (
            ab, first.line, dfn.line, mdtext.truncate(first.text, 120))))
    if glossary:
        terms = [n for n in glossary.names if len(n.split()) <= 4]
        for t, first, dfn in diagnostics.terms_before_definition(doc, terms):
            items['used-before-defined'].append((0, first.line, '%s: first use L%d, defined at L%d | %s' % (
                t, first.line, dfn.line, mdtext.truncate(first.text, 120))))
    for s, a0, b0, txt, cur, tgt, pointer in diagnostics.forward_refs(doc):
        where = 'current section %s' % ('.'.join(map(str, cur)) if cur else '(unnumbered)')
        items['forward-reference'].append((0, s.line, '%s [%s; %s] | %s' % (
            txt, where, 'pointer' if pointer else 'unmarked', mdtext.snippet(s.text, a0, b0, 140))))
    for cur, prev in diagnostics.unlinked(doc):
        items['unlinked-sentence'].append((0, cur.line, '%s  <- after: %s' % (
            mdtext.truncate(cur.text, 110), mdtext.truncate(prev.text, 70))))
    for (fam, stem), variants_ in sorted(spell.items()):
        if len(variants_) > 1:
            descr = '; '.join('%s at line %s' % (vs[0][1], ', '.join(str(l) for l, _ in vs[:5]))
                              for v, vs in sorted(variants_.items()))
            first = min(l for vs in variants_.values() for l, _ in vs)
            items['mixed-spelling'].append((0, first, '%s: %s' % (fam, descr)))
    for c in ('long-sentence', 'chain', 'staccato'):
        items[c].sort(key=lambda x: (-x[0], x[1]))
    for c, _ in CATS:
        if c not in ('long-sentence', 'chain', 'staccato'):
            items[c].sort(key=lambda x: x[1])
    return items


def main(argv=None):
    ap = argparse.ArgumentParser(description='Candidates for a second look in one Markdown file.',
                                 epilog=HEADER)
    ap.add_argument('file')
    ap.add_argument('--glossary', metavar='PATH',
                    help='Markdown glossary: a table with a term column (Term, Names to use, Name) and a '
                         'not-to-use column (Do not use, Never, Names not to use)')
    ap.add_argument('--known', metavar='PATH', help='project acronyms and names, one per line, not to flag')
    ap.add_argument('--long', type=int, default=35, metavar='N', help='long-sentence threshold (default 35)')
    ap.add_argument('--max', type=int, default=40, metavar='N', help='items printed per category (default 40)')
    a = ap.parse_args(argv)
    try:
        doc = mdtext.load(a.file)
        glossary = Glossary(a.glossary) if a.glossary else None
        known = read_known(a.known) if a.known else set()
    except (OSError, GlossaryError) as e:
        sys.stderr.write('lint.py: WARNING: %s\n' % e)
        return 2
    variants = glossary.variants if glossary else None
    items = lint(doc, a.long, glossary, known)
    print(HEADER)
    print('File: %s' % a.file)
    print()
    for c, title in CATS:
        if c == 'term-variant' and variants is None:
            continue
        lst = items[c]
        print('== %s: %s (%d)' % (c, title.format(long=a.long), len(lst)))
        for _, ln, text in lst[:a.max]:
            print('  L%-5d %s' % (ln, text))
        if len(lst) > a.max:
            print('  ... %d more (use --max)' % (len(lst) - a.max))
        print()
    print('== Counts per category (complete)')
    for c, _ in CATS:
        if c == 'term-variant' and variants is None:
            print('  %-20s n/a (needs --glossary)' % c)
        else:
            print('  %-20s %d' % (c, len(items[c])))
    if glossary and glossary.conditional:
        print()
        print('== Conditional entries of the glossary, check by hand (not matched): %d' % len(glossary.conditional))
        for c in glossary.conditional[:a.max]:
            print('  - %s' % mdtext.truncate(c, 150))
        if len(glossary.conditional) > a.max:
            print('  ... %d more (use --max)' % (len(glossary.conditional) - a.max))
    return 0


if __name__ == '__main__':
    sys.exit(main())
