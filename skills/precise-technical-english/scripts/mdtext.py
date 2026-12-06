"""Shared Markdown parsing, sentence splitting, and word counting for the
Precise Technical English scripts. Standard library only; import it, do not
run it.

What it does
------------
parse_blocks(text) splits Markdown into blocks:
  code     fenced code block (``` or ~~~); never prose
  heading  ATX heading (# to ######)
  table    a run of lines that start with "|" (a file can start in the middle
           of a table, so a delimiter row is not required)
  item     one list item with its continuation lines; touching items share
           a list_id
  quote    a blockquote, read as a paragraph
  meta     one "**Label:** text" line in the block under the H1 (before the
           first level-2 heading)
  para     a paragraph
  hr, linkdef, html   thematic break, link definition, HTML comment

inline_to_plain() removes inline Markdown. Each inline code span becomes ONE
token (its text between backticks, inner spaces replaced by a middle dot).

split_sentences() splits plain text at ".", "!", "?", or an ellipsis when the
mark is followed by white space (so "v3.11", "3.5", "Section 5.4", and
"file.md" never split), the next word starts like a sentence (a capital
letter, a digit, an opening mark, or an identifier such as "x86"), the word
before is not a known abbreviation (e.g., i.e., vs., "etc." before a
lowercase word, "No." or "Fig." before a number, "Dr."), and the mark is not
inside a pair of parentheses. List items and table cells are separate units,
so a colon before a list ends its sentence.

A piece of a table cell, a list item, or a metadata value that does not end
with . ! ? : or an ellipsis is a "fragment" (Sentence.fragment), so that
statistics can keep fragments apart from sentences.

count_words() counts the whitespace-separated tokens of the plain text that
contain a letter or a digit. An inline code span is one word. List markers
and step numbers ("2.", "(a)") at the start of a unit are not words.

What it does not do
-------------------
It is not a full CommonMark parser: setext headings, indented code blocks,
HTML blocks other than comments, and nested block quotes are read as
paragraphs. A file that starts inside a fenced code block is misread.
Sentence splitting is heuristic: an abbreviation it does not know can end a
sentence too early, and a sentence without final punctuation runs into the
next one.
"""

import re
from dataclasses import dataclass, field

# ---------------------------------------------------------------------------
# Block parsing
# ---------------------------------------------------------------------------

FENCE_RE = re.compile(r'^( {0,3})(`{3,}|~{3,})(.*)$')
HEADING_RE = re.compile(r'^ {0,3}(#{1,6})(?:[ \t]+(.*?))?(?:[ \t]+#+)?[ \t]*$')
HR_RE = re.compile(r'^ {0,3}([-*_])(?:[ \t]*\1){2,}[ \t]*$')
LIST_RE = re.compile(r'^([ \t]*)([-*+]|\d{1,9}[.)])([ \t]+)(.*)$')
TABLE_RE = re.compile(r'^\s*\|')
QUOTE_RE = re.compile(r'^ {0,3}>[ ]?(.*)$')
META_RE = re.compile(r'^\*\*[^*\n]{1,60}?(?::\*\*|\*\*:)(?:\s|$)')
LINKDEF_RE = re.compile(r'^ {0,3}\[[^\]]+\]:\s*\S+')
DELIM_ROW_RE = re.compile(r'^\s*\|?\s*:?-{1,}:?\s*(\|\s*:?-{1,}:?\s*)*\|?\s*$')


@dataclass
class Block:
    kind: str
    start: int                    # 1-based first line
    end: int                      # 1-based last line
    lines: list = field(default_factory=list)   # raw lines of the block
    level: int = 0                # heading level, or list item indent
    text: str = ''                # heading text / item text (raw inline md)
    info: str = ''                # code fence info string
    content: str = ''             # code block content (between fences)
    list_id: int = -1
    marker: str = ''
    rows: list = field(default_factory=list)    # table: list of Row
    section: int = 0              # index of the heading-delimited section
    item_lines: list = field(default_factory=list)  # [(lineno, raw inline text)]


@dataclass
class Row:
    line: int
    cells: list
    delimiter: bool


def split_cells(line):
    """Split a table row into cells. Pipes inside code spans or escaped
    pipes do not split."""
    s = line.strip()
    if s.startswith('|'):
        s = s[1:]
    cells, cur, i, n = [], [], 0, len(s)
    while i < n:
        ch = s[i]
        if ch == '\\' and i + 1 < n:
            cur.append(s[i:i + 2])
            i += 2
            continue
        if ch == '`':
            m = re.match(r'`+', s[i:])
            run = m.group(0)
            close = s.find(run, i + len(run))
            # require exact run length on close
            while close != -1 and close + len(run) < n and s[close + len(run)] == '`':
                close = s.find(run, close + len(run) + 1)
            if close != -1:
                cur.append(s[i:close + len(run)])
                i = close + len(run)
                continue
            cur.append(run)
            i += len(run)
            continue
        if ch == '|':
            cells.append(''.join(cur).strip())
            cur = []
            i += 1
            continue
        cur.append(ch)
        i += 1
    tail = ''.join(cur).strip()
    if tail or not line.rstrip().endswith('|'):
        cells.append(tail)
    return cells


def _is_block_start(line):
    return (FENCE_RE.match(line) or HEADING_RE.match(line) and line.lstrip().startswith('#')
            or TABLE_RE.match(line) or QUOTE_RE.match(line) or HR_RE.match(line)
            or LIST_RE.match(line))


def parse_blocks(text):
    lines = text.split('\n')
    n = len(lines)
    blocks = []
    i = 0
    list_id = -1
    last_item_end = -10
    seen_h2 = False
    section = 0
    while i < n:
        line = lines[i]
        m = FENCE_RE.match(line)
        if m:
            fence = m.group(2)
            ch, ln = fence[0], len(fence)
            close_re = re.compile(r'^ {0,3}' + re.escape(ch) + '{' + str(ln) + r',}[ \t]*$')
            j = i + 1
            while j < n and not close_re.match(lines[j]):
                j += 1
            end = min(j, n - 1)
            b = Block('code', i + 1, end + 1, lines[i:end + 1], info=m.group(3).strip(),
                      content='\n'.join(lines[i + 1:j]), section=section)
            blocks.append(b)
            i = end + 1
            continue
        if not line.strip():
            i += 1
            continue
        if line.lstrip().startswith('<!--'):
            j = i
            while j < n and '-->' not in lines[j]:
                j += 1
            end = min(j, n - 1)
            blocks.append(Block('html', i + 1, end + 1, lines[i:end + 1], section=section))
            i = end + 1
            continue
        if line.lstrip().startswith('#'):
            m = HEADING_RE.match(line)
            if m:
                level = len(m.group(1))
                if level >= 2:
                    seen_h2 = True
                section += 1
                blocks.append(Block('heading', i + 1, i + 1, [line], level=level,
                                    text=(m.group(2) or '').strip(), section=section))
                i += 1
                continue
        if HR_RE.match(line):
            blocks.append(Block('hr', i + 1, i + 1, [line], section=section))
            i += 1
            continue
        if TABLE_RE.match(line):
            j = i
            rows = []
            while j < n and TABLE_RE.match(lines[j]):
                rows.append(Row(j + 1, split_cells(lines[j]), bool(DELIM_ROW_RE.match(lines[j]))))
                j += 1
            blocks.append(Block('table', i + 1, j, lines[i:j], rows=rows, section=section))
            i = j
            continue
        if QUOTE_RE.match(line):
            j = i
            while j < n and QUOTE_RE.match(lines[j]):
                j += 1
            b = Block('quote', i + 1, j, lines[i:j], section=section)
            b.item_lines = [(k + 1, QUOTE_RE.match(lines[k]).group(1)) for k in range(i, j)
                            if QUOTE_RE.match(lines[k]).group(1).strip()]
            blocks.append(b)
            i = j
            continue
        m = LIST_RE.match(line)
        if m:
            indent = len(m.group(1).expandtabs(4))
            content_indent = indent + len(m.group(2)) + len(m.group(3).expandtabs(4))
            if i - last_item_end > 1:
                # separated by something other than blank lines?
                gap = lines[last_item_end:i] if last_item_end >= 0 else ['x']
                if last_item_end < 0 or any(g.strip() for g in gap):
                    list_id += 1
            item_lines = [(i + 1, m.group(4))]
            j = i + 1
            while j < n:
                nxt = lines[j]
                if not nxt.strip():
                    # blank: continue only if the next non-blank line is an
                    # indented continuation (not a new item)
                    k = j
                    while k < n and not lines[k].strip():
                        k += 1
                    if (k < n and not LIST_RE.match(lines[k]) and not FENCE_RE.match(lines[k])
                            and len(lines[k]) - len(lines[k].lstrip()) >= max(2, content_indent)):
                        j = k
                        continue
                    break
                if LIST_RE.match(nxt) or FENCE_RE.match(nxt) or TABLE_RE.match(nxt) \
                        or QUOTE_RE.match(nxt) or HR_RE.match(nxt) \
                        or (nxt.lstrip().startswith('#') and HEADING_RE.match(nxt)):
                    break
                item_lines.append((j + 1, nxt.strip()))
                j += 1
            b = Block('item', i + 1, j, lines[i:j], level=indent, marker=m.group(2),
                      text=' '.join(t for _, t in item_lines), list_id=list_id, section=section)
            b.item_lines = item_lines
            blocks.append(b)
            last_item_end = j - 1
            # trailing blank lines are allowed between items of one list
            i = j
            continue
        if LINKDEF_RE.match(line):
            blocks.append(Block('linkdef', i + 1, i + 1, [line], section=section))
            i += 1
            continue
        if not seen_h2 and META_RE.match(line):
            j = i
            while j < n and META_RE.match(lines[j]):
                b = Block('meta', j + 1, j + 1, [lines[j]], text=lines[j], section=section)
                b.item_lines = [(j + 1, lines[j])]
                blocks.append(b)
                j += 1
            i = j
            continue
        # paragraph
        j = i + 1
        while j < n and lines[j].strip() and not _is_block_start(lines[j]) \
                and not lines[j].lstrip().startswith('<!--'):
            j += 1
        b = Block('para', i + 1, j, lines[i:j], section=section)
        b.item_lines = [(k + 1, lines[k].strip()) for k in range(i, j)]
        blocks.append(b)
        i = j
    return blocks


# ---------------------------------------------------------------------------
# Inline Markdown
# ---------------------------------------------------------------------------

def find_code_spans(s):
    """Return list of (start, end, content) for inline code spans."""
    spans = []
    i, n = 0, len(s)
    while i < n:
        if s[i] == '\\' and i + 1 < n and s[i + 1] == '`':
            i += 2
            continue
        if s[i] == '`':
            m = re.match(r'`+', s[i:])
            run = len(m.group(0))
            j = i + run
            found = -1
            while j < n:
                if s[j] == '`':
                    m2 = re.match(r'`+', s[j:])
                    if len(m2.group(0)) == run:
                        found = j
                        break
                    j += len(m2.group(0))
                else:
                    j += 1
            if found == -1:
                i += run
                continue
            content = s[i + run:found]
            if content.startswith(' ') and content.endswith(' ') and content.strip():
                content = content[1:-1]
            spans.append((i, found + run, content))
            i = found + run
            continue
        i += 1
    return spans


def code_token(content):
    c = re.sub(r'\s+', '·', content.strip()) or '·'
    return '`' + c.replace('`', '') + '`'


LINK_RE = re.compile(r'!?\[([^\]]*)\]\((?:<[^>]*>|[^)\s]*)(?:\s+"[^"]*")?\)')
REFLINK_RE = re.compile(r'\[([^\]]+)\]\[[^\]]*\]')
AUTOLINK_RE = re.compile(r'<((?:https?|mailto|ftp):[^>\s]+)>')
TAG_RE = re.compile(r'</?[A-Za-z][A-Za-z0-9-]*(?:\s[^<>]*)?/?>')
ESC_RE = re.compile(r'\\([\\`*_{}\[\]()#+\-.!|>~<"\'])')
BOLD_RE = re.compile(r'(\*\*|__)(?=\S)(.+?)(?<=\S)\1')
ITAL_STAR_RE = re.compile(r'(?<![\w*\\])\*(?=[^\s*])(.+?)(?<=[^\s*\\])\*(?![\w*])')
ITAL_UND_RE = re.compile(r'(?<![\w\\])_(?=[^\s_])(.+?)(?<=[^\s_])_(?!\w)')
STRIKE_RE = re.compile(r'~~(?=\S)(.+?)(?<=\S)~~')


def inline_to_plain(s, mark_bold=False):
    """Markdown inline text -> plain text. Code spans become one token each."""
    spans = find_code_spans(s)
    holders = []
    out, last = [], 0
    for a, b, content in spans:
        out.append(s[last:a])
        out.append('%d' % len(holders))
        holders.append(code_token(content))
        last = b
    out.append(s[last:])
    t = ''.join(out)
    t = LINK_RE.sub(r'\1', t)
    t = REFLINK_RE.sub(r'\1', t)
    t = AUTOLINK_RE.sub(r'\1', t)
    t = re.sub(r'<br\s*/?>', ' ', t, flags=re.I)
    t = TAG_RE.sub('', t)
    for _ in range(2):
        t = BOLD_RE.sub('\ue010\\2\ue011' if mark_bold else r'\2', t)
    t = STRIKE_RE.sub(r'\1', t)
    t = ITAL_STAR_RE.sub(r'\1', t)
    t = ITAL_UND_RE.sub(r'\1', t)
    t = ESC_RE.sub(r'\1', t)
    t = re.sub('(\\d+)', lambda m: holders[int(m.group(1))], t)
    return t


def strip_code_tokens(plain):
    """Remove code tokens from plain text (for punctuation checks)."""
    return re.sub(r'`[^`\s]*`', ' ', plain)


# ---------------------------------------------------------------------------
# Sentence splitting
# ---------------------------------------------------------------------------

ABBR_NOBREAK = {'e.g.', 'i.e.', 'cf.', 'vs.', 'viz.', 'approx.', 'incl.', 'al.', 'resp.',
                'w.r.t.', 'esp.', 'ca.', 'a.k.a.', 'aka.'}
ABBR_BEFORE_NUM = {'no.', 'nos.', 'art.', 'arts.', 'fig.', 'figs.', 'p.', 'pp.', 'sec.', 'ch.',
                   'vol.', 'para.', 'paras.', 'rev.', 'ver.', 'eq.', 'ref.', 'tab.', 'step.'}
TITLES = {'mr.', 'mrs.', 'ms.', 'dr.', 'prof.', 'st.', 'jr.', 'sr.', 'inc.', 'ltd.', 'co.',
          'corp.', 'bros.'}
CLOSERS = ')]"\'”’*_'
OPENERS = '([{"\'`“‘§*$€£#<>~≤≥'


def paren_depths(text):
    """Depth of matched parentheses at each index (unmatched parens ignored)."""
    stack, pairs = [], []
    for i, ch in enumerate(text):
        if ch == '(':
            stack.append(i)
        elif ch == ')' and stack:
            pairs.append((stack.pop(), i))
    depth = [0] * (len(text) + 1)
    delta = [0] * (len(text) + 2)
    for a, b in pairs:
        delta[a + 1] += 1     # inside starts after "("
        delta[b + 1] -= 1     # position after ")" is outside
    d = 0
    for i in range(len(text) + 1):
        d += delta[i]
        depth[i] = d
    return depth, pairs


def _next_word_ok(word):
    if not word:
        return True
    c = word[0]
    if c.isupper() or c.isdigit() or c in OPENERS:
        return True
    # identifier-like lowercase start: x86, eBPF, iSCSI, zk-SNARK
    if re.search(r'\d', word) or re.search(r'[a-z][A-Z]', word):
        return True
    return False


def split_sentences(text):
    """Return list of (start_offset, sentence_text)."""
    if not text.strip():
        return []
    depth, _ = paren_depths(text)
    n = len(text)
    cuts = []
    for m in re.finditer(r'(?:\.\.\.|[.!?…])+', text):
        j = m.end()
        while j < n and text[j] in CLOSERS:
            j += 1
        if j < n and not text[j].isspace():
            continue
        if depth[m.start()] > 0 and depth[j] > 0:
            continue
        # previous token (with the mark)
        k = m.start()
        while k > 0 and not text[k - 1].isspace():
            k -= 1
        prev = text[k:m.end()].lstrip('([{"\'“‘*_').lower()
        # next token
        q = j
        while q < n and text[q].isspace():
            q += 1
        nxt = text[q:].split(None, 1)[0] if q < n else ''
        if m.group(0) == '.':
            if prev in ABBR_NOBREAK or re.fullmatch(r'(?:[a-z]\.){2,}', prev):
                continue
            if prev in ABBR_BEFORE_NUM and nxt[:1].isdigit() or prev in ABBR_BEFORE_NUM and nxt[:1] == '§':
                continue
            if prev in TITLES and nxt[:1].isupper():
                continue
            if re.fullmatch(r'[a-z]\.', prev) and text[k:k + 1].isupper() and nxt[:1].isupper():
                # an initial ("D. Boneh", ", X. Boyen") unless a word such as
                # "grade" or "Phase" comes before it
                b4 = text[:k].rstrip()
                pw = b4.split()[-1] if b4.split() else ''
                if not pw or pw.endswith((',', '.', ';')) or pw.lower() in ('and', '&', 'by', 'with'):
                    continue
            if prev == 'etc.' and not (nxt[:1].isupper()):
                continue
        if q < n and not _next_word_ok(nxt):
            continue
        cuts.append(j)
    out, start = [], 0
    for c in cuts:
        seg = text[start:c]
        if seg.strip():
            off = start + (len(seg) - len(seg.lstrip()))
            out.append((off, seg.strip()))
        start = c
    seg = text[start:]
    if seg.strip():
        out.append((start + (len(seg) - len(seg.lstrip())), seg.strip()))
    return out


# ---------------------------------------------------------------------------
# Word counting
# ---------------------------------------------------------------------------

def _has_word(tok):
    return any(ch.isalnum() for ch in tok) or tok.startswith('`')


def count_words(text):
    """Words of plain text: whitespace tokens with a letter or a digit; an
    inline code span (one token after inline_to_plain) is one word."""
    return sum(1 for t in text.split() if _has_word(t))


TOKEN_RE = re.compile(r"`[^`\s]*`|[A-Za-z0-9À-ɏ]+(?:['’.\-–][A-Za-z0-9À-ɏ]+)*")


def plain_tokens(sentence):
    """All word tokens, in order, including code tokens (start with `)."""
    return TOKEN_RE.findall(sentence)


def is_code(tok):
    return tok.startswith('`')


def is_wordlike(tok):
    """Alphabetic word (no digits, not code)."""
    return not is_code(tok) and not re.search(r'\d', tok) and re.search(r'[A-Za-z]', tok) is not None


def syllables(word):
    """Heuristic syllable count: vowel groups after removing a silent final
    e / -es / -ed; hyphenated words are the sum of their parts; numbers,
    code tokens, and words of 3 letters or fewer count as 1."""
    if is_code(word) or re.search(r'\d', word):
        return 1
    parts = re.split(r'[-–]', word)
    if len(parts) > 1:
        return sum(syllables(p) for p in parts if p) or 1
    w = re.sub(r'[^a-z]', '', word.lower())
    if not w:
        return 1
    if len(w) <= 3:
        return 1
    w = re.sub(r'(?:[^laeiouy]es|[^laeiouy]ed|[^laeiouy]e)$', '', w)
    w = re.sub(r'^y', '', w)
    groups = re.findall(r'[aeiouy]{1,2}', w)
    return max(1, len(groups))


# ---------------------------------------------------------------------------
# Units and sentences
# ---------------------------------------------------------------------------

@dataclass
class Sentence:
    text: str
    line: int
    kind: str           # para, quote, item, cell, meta
    words: int          # count_words()
    fragment: bool
    para_id: int        # paragraph index for para/quote, else -1
    section: int
    bold: list = field(default_factory=list)   # [(start, end)] bold spans in text
    unit: int = -1      # index of the unit (paragraph, item, cell, meta line)


TERMINAL_RE = re.compile(r'(?:\.\.\.|[.!?:…])[)\]"\'”’*_]*$')


ENUM_RE = re.compile(r'^(?:\d{1,3}[a-z]?[.)]|\(\d{1,3}[a-z]?\)|\([a-z]\))\s+(?=\S)')


def strip_enum(text):
    """Remove a leading step or paragraph number ("2.", "2b.", "(3)", "(a)"):
    it is not a word of the sentence."""
    return ENUM_RE.sub('', text, count=1)


def plain_bold(raw, enum=True):
    """inline_to_plain() of raw, stripped (and without a leading enumerator),
    plus the [(start, end)] intervals of bold text in the result."""
    t = inline_to_plain(raw, mark_bold=True)
    out, iv, stack = [], [], []
    for ch in t:
        if ch == '\ue010':
            stack.append(len(out))
        elif ch == '\ue011':
            if stack:
                a = stack.pop()
                if not stack:
                    iv.append((a, len(out)))
        else:
            out.append(ch)
    s = ''.join(out)
    shift = len(s) - len(s.lstrip())
    s = s.strip()
    if enum:
        s2 = strip_enum(s)
        shift += len(s) - len(s2)
        s = s2
    iv = [(max(a - shift, 0), min(b - shift, len(s))) for a, b in iv if b - shift > 0]
    return s, iv


def _unit_plain(item_lines, bold_out=None):
    """Join per-line plain text; return text and [(offset, line)]. Bold
    intervals (unit offsets) are appended to bold_out when given."""
    parts, offsets, pos = [], [], 0
    for ln, raw in item_lines:
        p, iv = plain_bold(raw)
        if not p:
            continue
        if parts:
            pos += 1
        offsets.append((pos, ln))
        if bold_out is not None:
            bold_out.extend((a + pos, b + pos) for a, b in iv)
        parts.append(p)
        pos += len(p)
    return ' '.join(parts), offsets


def _line_at(offsets, off):
    ln = offsets[0][1] if offsets else 0
    for o, l in offsets:
        if o <= off:
            ln = l
        else:
            break
    return ln


@dataclass
class Unit:
    kind: str
    line: int
    text: str           # plain text
    offsets: list
    para_id: int
    section: int
    block: object
    bold: list = field(default_factory=list)


META_LABEL_RE = re.compile(r'^\*\*([^*]+?)(?::\*\*|\*\*:)\s*')


def prose_units(blocks):
    """Yield Unit objects for all prose (para, quote, item, cell, meta).
    Headings are not units."""
    units = []
    para_id = 0
    for b in blocks:
        if b.kind in ('para', 'quote'):
            bold = []
            text, offs = _unit_plain(b.item_lines, bold)
            if text:
                units.append(Unit(b.kind, b.start, text, offs, para_id, b.section, b, bold))
                para_id += 1
        elif b.kind == 'item':
            bold = []
            text, offs = _unit_plain(b.item_lines, bold)
            if text:
                units.append(Unit('item', b.start, text, offs, -1, b.section, b, bold))
        elif b.kind == 'meta':
            raw = META_LABEL_RE.sub('', b.lines[0], count=1)
            text, bold = plain_bold(raw, enum=False)
            if text:
                units.append(Unit('meta', b.start, text, [(0, b.start)], -1, b.section, b, bold))
        elif b.kind == 'table':
            for row in b.rows:
                if row.delimiter:
                    continue
                for c in row.cells:
                    text, bold = plain_bold(c)
                    if text and _has_word(text):
                        units.append(Unit('cell', row.line, text, [(0, row.line)], -1, b.section, b, bold))
    return units


def unit_sentences(u):
    pieces = split_sentences(u.text)
    out = []
    for off, s in pieces:
        n = count_words(s)
        if n == 0:
            continue
        if u.kind in ('para', 'quote'):
            # a piece that is only a parenthesis with no final mark, such as a
            # trailing "(`file.md`)", is a fragment
            frag = bool(re.fullmatch(r'\([^()]*\)', s))
        else:
            frag = not TERMINAL_RE.search(s)
        bold = [(max(a - off, 0), min(b - off, len(s))) for a, b in u.bold
                if b > off and a < off + len(s)]
        out.append(Sentence(s, _line_at(u.offsets, off), u.kind, n, frag, u.para_id, u.section, bold))
    return out


@dataclass
class Doc:
    path: str
    text: str
    blocks: list
    units: list
    sentences: list     # all pieces, fragments included


def analyze_text(text, path=''):
    blocks = parse_blocks(text)
    units = prose_units(blocks)
    sents = []
    for i, u in enumerate(units):
        for x in unit_sentences(u):
            x.unit = i
            sents.append(x)
    return Doc(path, text, blocks, units, sents)


def load(path):
    with open(path, encoding='utf-8') as f:
        return analyze_text(f.read(), path)


def md_files(root, exclude=()):
    """All *.md under root, recursively, as sorted relative paths. Hidden
    directories and directories named in exclude are skipped."""
    import os
    out = []
    for dp, dns, fns in os.walk(root):
        dns[:] = sorted(d for d in dns if not d.startswith('.') and d not in exclude)
        for fn in fns:
            if fn.endswith('.md'):
                out.append(os.path.relpath(os.path.join(dp, fn), root))
    return sorted(out)


def truncate(s, n=160):
    s = re.sub(r'\s+', ' ', s).strip()
    return s if len(s) <= n else s[:n - 1] + '…'


def snippet(s, start, end, n=160):
    """Window of about n chars around s[start:end], hit marked >>…<<."""
    s2 = s[:start] + '>>' + s[start:end] + '<<' + s[end:]
    start2, end2 = start, end + 4
    if len(s2) <= n:
        return s2
    room = max(0, n - (end2 - start2))
    a = max(0, start2 - room // 2)
    b = min(len(s2), a + n)
    a = max(0, b - n)
    return ('…' if a > 0 else '') + s2[a:b] + ('…' if b < len(s2) else '')
