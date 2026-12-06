"""Word-level diagnostics shared by metrics.py and lint.py. Standard library
only; import it, do not run it.

Every detector is a pattern match on the plain text of one sentence (see
mdtext.py). It finds CANDIDATES for a second look. None of them parses
grammar, so each one finds correct text too and misses some real cases:

  passive          a form of "be" + up to two adverbs + a past participle
                   (regular "-ed" or a listed irregular form). Adjectives that
                   look like participles ("is required") are found too.
  modal            lowercase may, might, should, could (uppercase requirement
                   keywords such as MAY and SHOULD are not counted).
  vague            words of degree, quantity, or time that hide a value
                   ("several", "soon", "adequate", "as appropriate", "etc.").
  intensifier      words that add emphasis or doubt and no information
                   ("very", "clearly", "basically", "perhaps", "seems").
  filler           phrases that carry nothing ("it should be noted that",
                   "in order to", "the fact that").
  noun_for_verb    a light verb with an action noun ("make a decision",
                   "perform an analysis", "carry out a check").
  initial_pronoun  a sentence that starts with This, It, They, These, or
                   Those followed by a verb (a bare pronoun whose antecedent
                   the reader must find).
  connective       words that carry logic: because, so that, although,
                   unless, therefore, thus, since, while, whereas, but, if,
                   when.
  of / possessive / article   counts of "of", of possessive "'s", and of
                   a / an / the.
  chain            "and" that starts a new clause (followed by a subject word
                   or an auxiliary verb), and semicolons.
"""

import re

from mdtext import TOKEN_RE, is_code

BE = {'am', 'is', 'are', 'was', 'were', 'be', 'been', 'being'}
ADVERBS = {'not', 'also', 'only', 'never', 'always', 'still', 'then', 'thus', 'already', 'now',
           'often', 'usually', 'all', 'both', 'each', 'first', 'therefore', 'hence', 'instead',
           'just', 'so', 'ever', 'once', 'later', 'again', 'either', 'neither', 'further',
           'longer', 'yet', 'thereby', 'merely', 'simply', 'rather', 'even'}
ED_NOT_PARTICIPLE = {'need', 'seed', 'speed', 'feed', 'indeed', 'exceed', 'proceed', 'succeed',
                     'red', 'bed', 'shed', 'hundred', 'embed', 'wed', 'breed', 'greed', 'weed',
                     'deed', 'heed', 'reed', 'creed', 'bleed', 'steed', 'tweed', 'shred', 'sled',
                     'sacred', 'naked', 'wicked', 'kindred', 'ragged', 'rugged', 'jagged',
                     'crooked', 'beloved', 'aged'}
IRREGULAR_PARTICIPLES = set('''
arisen awoken been borne born beaten become begun bent bet bid bitten blown broken brought built
burnt bought caught chosen come cost crept cut dealt done drawn driven drunk dug eaten fallen fed
felt fought found fled flown forbidden forecast forgotten forgiven forgone foreseen frozen given
gone ground grown hung heard hidden hit held hurt kept known laid led left lent let lain lit lost
made meant met mislaid misled mistaken misunderstood overcome overridden overrun overseen
overtaken overthrown paid proven put quit read rebuilt redone remade repaid reset rewritten rid
run said seen sought sold sent set shaken shed shown shrunk shut sung sunk sat slept slid spoken
sped spent spilt spun split spread sprung stood stolen stuck struck strung sworn swept swollen
swung taken taught torn told thought thrown thrust undergone understood undertaken undone upheld
upset woken worn woven won wound withdrawn withheld withstood written bound unbound
'''.split())

VAGUE_WORDS = {'several', 'some', 'various', 'numerous', 'many', 'few', 'soon', 'shortly',
               'recently', 'eventually', 'appropriate', 'appropriately', 'adequate',
               'adequately', 'sufficient', 'sufficiently', 'significant', 'significantly',
               'substantial', 'substantially', 'reasonable', 'reasonably', 'timely', 'regularly',
               'periodically', 'frequently', 'occasionally', 'normally', 'usually', 'typically',
               'generally', 'often', 'sometimes', 'large', 'small', 'fast', 'quickly', 'slow',
               'minimal', 'optimal', 'robust', 'seamless', 'seamlessly', 'etc'}
VAGUE_PHRASES = ['a number of', 'a lot of', 'a few', 'as needed', 'as appropriate', 'as required',
                 'where possible', 'if necessary', 'where appropriate', 'in due course',
                 'and so on', 'and so forth', 'or similar']
INTENSIFIER_WORDS = {'very', 'really', 'extremely', 'highly', 'truly', 'absolutely', 'completely',
                     'totally', 'clearly', 'obviously', 'simply', 'actually', 'quite', 'rather',
                     'somewhat', 'fairly', 'essentially', 'virtually', 'arguably', 'perhaps',
                     'maybe', 'probably', 'seemingly', 'relatively', 'incredibly', 'extraordinarily',
                     'definitely', 'certainly', 'undoubtedly', 'literally', 'hopefully'}
INTENSIFIER_PHRASES = ['seems to', 'seem to', 'appears to', 'appear to', 'tends to', 'tend to',
                       'kind of', 'sort of', 'more or less', 'to some extent', 'in a sense']
FILLER_PHRASES = ['it should be noted that', 'it is important to note that', 'it is worth noting that',
                  'it must be noted that', 'note that', 'please note that', 'in order to',
                  'the fact that', 'due to the fact that', 'basically', 'at this point in time',
                  'at the present time', 'in the event that', 'for the purpose of',
                  'with regard to', 'with respect to', 'in terms of', 'needless to say',
                  'as a matter of fact', 'first and foremost', 'each and every',
                  'it goes without saying that', 'in actual fact']
LIGHT = r'(?:make|makes|made|making|perform|performs|performed|performing|carry out|carries out|' \
        r'carried out|carrying out|conduct|conducts|conducted|conducting|undertake|undertakes|' \
        r'undertook|give|gives|gave|given|provide|provides|provided|take|takes|took|taken|' \
        r'reach|reaches|reached|come to|comes to|came to|have|has|had|do|does|did)'
ACTION_NOUNS = r'(?:decision|choice|assumption|recommendation|reference|adjustment|change|' \
               r'request|payment|comparison|selection|attempt|estimate|measurement|correction|' \
               r'contribution|analysis|check|review|test|evaluation|validation|verification|' \
               r'calculation|installation|configuration|update|upgrade|migration|investigation|' \
               r'assessment|inspection|search|deployment|description|explanation|confirmation|' \
               r'indication|approval|conclusion|agreement|discussion|determination|' \
               r'implementation|modification|replacement|removal|notification|submission)'
NOUN_FOR_VERB_RE = re.compile(r'\b' + LIGHT + r'\s+(?:a|an|the)?\s*(?:\w+\s+)?' + ACTION_NOUNS
                              + r's?\b', re.I)
PRONOUNS_START = {'this', 'it', 'they', 'these', 'those'}
VERBISH = {'is', 'are', 'was', 'were', 'has', 'have', 'had', 'can', 'will', 'would', 'should',
           'may', 'might', 'must', 'does', 'do', 'did', 'cannot', 'could', 'shall', 'means',
           'makes', 'allows', 'ensures', 'requires', 'shows', 'gives', 'uses', 'provides',
           'adds', 'removes', 'sends', 'includes', 'lets', 'keeps', 'needs', 'depends',
           'applies', 'covers', 'happens', 'works', 'runs', 'returns', 'also', 'then', 'only',
           'not', 'never', 'always'}
CONNECTIVES = ['so that', 'because', 'although', 'unless', 'therefore', 'thus', 'since', 'while',
               'whereas', 'but', 'if', 'when']
CONNECTIVE_RE = re.compile(r'\b(?:' + '|'.join(c.replace(' ', r'\s+') for c in CONNECTIVES) + r')\b', re.I)
CLAUSE_START = {'the', 'a', 'an', 'this', 'that', 'these', 'those', 'it', 'they', 'he', 'she',
                'we', 'you', 'i', 'each', 'every', 'all', 'no', 'its', 'their', 'our', 'his',
                'her', 'is', 'are', 'was', 'were', 'can', 'will', 'must', 'may', 'should',
                'does', 'has', 'have', 'then', 'there'}
NOT_POSSESSIVE = {"it's", "that's", "there's", "here's", "what's", "who's", "let's", "he's",
                  "she's", "where's"}


def mask_code(text):
    """Same text with code tokens replaced by filler of the same length."""
    return re.sub(r'`[^`\s]*`', lambda m: '␀' * len(m.group()), text)


def tokens_with_offsets(text):
    return [(m.start(), m.end(), m.group()) for m in TOKEN_RE.finditer(text)]


def is_participle(w):
    w = w.lower()
    if w in IRREGULAR_PARTICIPLES:
        return True
    return len(w) >= 4 and w.endswith('ed') and w not in ED_NOT_PARTICIPLE


def _phrases(text, phrases, cat, hits):
    low = text.lower()
    for p in phrases:
        for m in re.finditer(r'(?<![\w-])' + re.escape(p).replace(r'\ ', r'\s+') + r'(?![\w-])', low):
            hits[cat].append((m.start(), m.end(), text[m.start():m.end()]))


CATEGORIES = ['semicolon', 'passive', 'modal', 'vague', 'intensifier', 'filler', 'noun_for_verb',
              'initial_pronoun', 'connective', 'of', 'possessive', 'article', 'and_clause']


def find(text):
    """dict category -> list of (start, end, matched text) for one sentence."""
    hits = {c: [] for c in CATEGORIES}
    masked = mask_code(text)
    for m in re.finditer(';', masked):
        hits['semicolon'].append((m.start(), m.end(), ';'))
    toks = [t for t in tokens_with_offsets(masked) if '␀' not in t[2]]
    low = [t[2].lower() for t in toks]
    for i, (a, b, w) in enumerate(toks):
        lw = low[i]
        if lw in BE:
            j, skipped = i + 1, 0
            while j < len(toks) and skipped <= 2:
                if is_participle(low[j]):
                    hits['passive'].append((a, toks[j][1], text[a:toks[j][1]]))
                    break
                if low[j] in ADVERBS or (low[j].endswith('ly') and len(low[j]) > 3):
                    j += 1
                    skipped += 1
                    continue
                break
        if w in ('may', 'might', 'should', 'could') or (w in ('May', 'Might', 'Should', 'Could')
                                                         and i == 0):
            nxt = low[i + 1] if i + 1 < len(toks) else ''
            if not (w == 'May' and nxt[:1].isdigit()):
                hits['modal'].append((a, b, w))
        if lw in VAGUE_WORDS:
            hits['vague'].append((a, b, w))
        if lw in INTENSIFIER_WORDS:
            hits['intensifier'].append((a, b, w))
        if lw == 'of':
            hits['of'].append((a, b, w))
        if lw in ('a', 'an', 'the'):
            hits['article'].append((a, b, w))
        if re.search(r"['’]s$", lw) and lw.replace('’', "'") not in NOT_POSSESSIVE:
            hits['possessive'].append((a, b, w))
        if lw == 'and' and i + 1 < len(toks) and low[i + 1] in CLAUSE_START:
            hits['and_clause'].append((a, b, w))
    _phrases(masked, VAGUE_PHRASES, 'vague', hits)
    _phrases(masked, INTENSIFIER_PHRASES, 'intensifier', hits)
    _phrases(masked, FILLER_PHRASES, 'filler', hits)
    for m in NOUN_FOR_VERB_RE.finditer(masked):
        hits['noun_for_verb'].append((m.start(), m.end(), text[m.start():m.end()]))
    for m in CONNECTIVE_RE.finditer(masked):
        hits['connective'].append((m.start(), m.end(), text[m.start():m.end()]))
    lead = re.match(r'^[\s(\[*"“]*(This|It|They|These|Those)\s+([A-Za-z]+)', text)
    if lead:
        nxt = lead.group(2)
        pron = lead.group(1).lower()
        verbish = nxt in VERBISH or nxt.endswith('ed')
        if pron == 'this':
            verbish = verbish or (nxt.endswith('s') and not nxt.endswith(('ss', 'us', 'is')))
        if nxt.islower() and (pron in ('it', 'they') or verbish):
            hits['initial_pronoun'].append((lead.start(1), lead.end(2), lead.group(1) + ' ' + nxt))
    return hits


# ---------------------------------------------------------------------------
# Coherence above the sentence (candidates)
# ---------------------------------------------------------------------------

LINK_STOP = set('''that this with from have which when their there these those each also into only
other than then they will does were been such must shall some more most very what where your about
after before under over within without between because while being both either neither same first
second would could should might here upon made make makes done used uses using many much every them
itself through although since unless until whose whom whether thus therefore however only'''.split())
LINK_START = {'this', 'that', 'these', 'those', 'it', 'its', 'they', 'their', 'them', 'such', 'he',
              'she', 'his', 'her', 'both', 'each', 'here', 'there', 'latter', 'former', 'another'}
CONNECT_RE = re.compile(
    r'^(?:\W*\w+\W+){0,4}?\W*(?:however|therefore|thus|so|because|but|also|then|instead|moreover|'
    r'furthermore|additionally|consequently|hence|accordingly|similarly|likewise|otherwise|still|yet|'
    r'first|second|third|finally|next|meanwhile|although|though|while|whereas|if|when|unless|since|'
    r'for example|for instance|in addition|as a result|in contrast|by contrast|in particular|'
    r'on the other hand|that is|in this case|in that case|for this reason)\b', re.I)
SUFFIXES = ('ations', 'ation', 'ments', 'ment', 'ings', 'ing', 'ities', 'ity', 'ies', 'ied', 'ers',
            'er', 'es', 'ed', 'ly', 's')


def stem(w):
    w = w.lower()
    for suf in SUFFIXES:
        if w.endswith(suf) and len(w) - len(suf) >= 4:
            w = w[:-len(suf)]
            break
    return w[:5]


def content_stems(text):
    out = set()
    for t in TOKEN_RE.findall(text):
        if is_code(t):
            out.add(t.lower())
            continue
        for part in re.split(r'[-–]', t):
            if len(part) >= 4 and part.isalpha() and part.lower() not in LINK_STOP:
                out.add(stem(part))
    return out


def linked(prev, cur):
    """True when cur shares a content word (stem) with prev, starts with a
    pronoun or a demonstrative, or has a connecting word near its start."""
    first = re.findall(r"[A-Za-z']+", cur[:40].lower())
    if first and first[0] in LINK_START or (len(first) > 1 and first[0] == 'the' and first[1] in ('latter', 'former', 'same')):
        return True
    if CONNECT_RE.match(cur):
        return True
    return bool(content_stems(prev) & content_stems(cur))


def paragraphs(doc):
    """{para_id: [Sentence]} for paragraph and quote units, fragments excluded."""
    out = {}
    for s in doc.sentences:
        if s.para_id >= 0 and not s.fragment:
            out.setdefault(s.para_id, []).append(s)
    return out


def unlinked(doc, min_sentences=3):
    """[(sentence, previous sentence)] in paragraphs of min_sentences or more."""
    res = []
    for ss in paragraphs(doc).values():
        if len(ss) < min_sentences:
            continue
        for prev, cur in zip(ss, ss[1:]):
            if not linked(prev.text, cur.text):
                res.append((cur, prev))
    return res


def cohesion(doc):
    """(linked, total) over the non-first sentences of paragraphs of 2+ sentences."""
    n = k = 0
    for ss in paragraphs(doc).values():
        for prev, cur in zip(ss, ss[1:]):
            n += 1
            k += linked(prev.text, cur.text)
    return k, n


HEAD_NUM_RE = re.compile(r'^\s*(?:§\s*)?(\d+(?:\.\d+)*)[.)]?\s')
REF_RE = re.compile(r'(?<![\w.-])(?:[Ss]ections?|§)\s?(\d+(?:\.\d+)*)')
# "below" as a preposition ("below 1%", "below the floor") is not a forward reference:
# skip it when a number, a sign, or a determiner follows.
LATER_RE = re.compile(r'\b(?:below(?!\s+(?:[-+~<>$\u20ac\u00a3]?\d|(?:the|a|an|its|their|this|that|these|those|'
                      r'our|your|zero|any|each|every|half|one|two|three|ten)\b))|'
                      r'later in this (?:document|section|chapter)|in a later section|further on)\b', re.I)
POINTER_RE = re.compile(r'\b(?:describes?|described|details?|detailed|defines?|defined|explains?|explained|'
                        r'covers?|covered|see|refer to|gives?|lists?|listed|shows?|shown|discuss\w*)\b', re.I)
DOC_BEFORE_RE = re.compile(r'(?:[A-Za-z]+-?\d+[\w.-]*|\S+\.md|`[^`]*`|\bof)\s*$')


def section_numbers(doc):
    """{section index: tuple of ints or None} from numbered headings."""
    nums, cur = {0: None}, None
    for b in doc.blocks:
        if b.kind == 'heading':
            m = HEAD_NUM_RE.match(b.text + ' ')
            if m:
                cur = tuple(int(x) for x in m.group(1).split('.'))
            nums[b.section] = cur
    return nums


def forward_refs(doc):
    """[(sentence, start, end, text, current, target, pointer)]: references to a
    later section of the same document."""
    nums = section_numbers(doc)
    res = []
    for s in doc.sentences:
        cur = nums.get(s.section)
        masked = mask_code(s.text)
        pointer = bool(POINTER_RE.search(masked))
        for m in REF_RE.finditer(masked):
            head = masked[:m.start()]
            clause = re.split(r'[;(\[]', head)[-1]
            if DOC_BEFORE_RE.search(head) or re.search(r'\b[A-Z][A-Za-z]*-\d+\b|\.md\b', clause):
                continue      # a section of another document
            tgt = tuple(int(x) for x in m.group(1).split('.'))
            if cur is not None and tgt > cur and tgt[:len(cur)] != cur[:len(tgt)]:
                res.append((s, m.start(), m.end(), m.group(), cur, tgt, pointer))
        for m in LATER_RE.finditer(masked):
            res.append((s, m.start(), m.end(), m.group(), cur, None, pointer))
    return res


ABBR_RE = re.compile(r'(?<![\w`-])([A-Z][A-Z0-9]{1,5})s?(?![\w`-])')
RFC_KEYWORDS = {'MUST', 'SHALL', 'SHOULD', 'MAY', 'NOT', 'REQUIRED', 'RECOMMENDED', 'OPTIONAL'}


def abbreviation_definitions(text):
    """Abbreviations that this sentence defines (expands)."""
    out = set()
    for m in re.finditer(r'(\w[\w-]*(?:\s+[\w-]+){1,7})\s*\(\s*([A-Z][A-Z0-9]{1,5})s?\s*\)', text):
        out.add(m.group(2))
    for m in re.finditer(r'\b([A-Z][A-Z0-9]{1,5})s?\s*\(\s*([A-Za-z][\w-]*(?:\s+[\w-]+){1,7})\s*\)', text):
        out.add(m.group(1))
    for m in re.finditer(r'\b([A-Z][A-Z0-9]{1,5}),\s+(?:the|a|an)\s+[^,]{3,60},', text):
        out.add(m.group(1))
    return out


def abbreviations_before_definition(doc):
    """[(abbr, first-use sentence, defining sentence)] when the expansion comes later."""
    first, defined = {}, {}
    for i, s in enumerate(doc.sentences):
        masked = mask_code(s.text)
        for d in abbreviation_definitions(masked):
            defined.setdefault(d, (i, s))
        for m in ABBR_RE.finditer(masked):
            a = m.group(1)
            if a in RFC_KEYWORDS or not re.search(r'[A-Z]{2}', a):
                continue
            first.setdefault(a, (i, s))
    return [(a, first[a][1], defined[a][1]) for a in sorted(first)
            if a in defined and defined[a][0] > first[a][0]]


def terms_before_definition(doc, terms):
    """[(term, first-use sentence, defining sentence)] for glossary terms whose
    defining sentence comes after their first use."""
    res = []
    for term in terms:
        t = r'\s+'.join(re.escape(w) for w in term.split())
        use = re.compile(r'(?<![\w-])' + t + r'(?![\w-])', re.I)
        dfn = re.compile(r'^\W*(?:(?:the|a|an)\s+)?' + t + r'\s+(?:is|are|means|mean|is called|refers to|denotes)\b'
                         r'|\b(?:called|named|known as)\s+(?:(?:the|a|an)\s+)?["“*]?' + t + r'(?![\w-])', re.I)
        first = dpos = None
        for i, s in enumerate(doc.sentences):
            if first is None and use.search(s.text):
                first = (i, s)
            if dpos is None and dfn.search(s.text):
                dpos = (i, s)
            if first is not None and dpos is not None:
                break
        if first and dpos and dpos[0] > first[0]:
            res.append((term, first[1], dpos[1]))
    return res
