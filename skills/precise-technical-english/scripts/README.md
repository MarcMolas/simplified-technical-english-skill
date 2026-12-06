# Scripts for a large document set

These scripts support the workflow for a large document set in Precise Technical English. They
use the Python 3 standard library only and read Markdown. Every path is an argument; no script
writes anywhere else.

The scripts find candidates and prove that protected content is unchanged. They do not judge
meaning. A rewrite can pass every check and still drop a condition, add an obligation, or use
the wrong term. The independent check, by a reader who did not write the rewrite, and the
owner's answers to the open questions decide.

Two helper modules are imported by the scripts and are not run on their own: `mdtext.py`
(Markdown blocks, sentence splitting, word counting) and `diagnostics.py` (the word-level and
coherence patterns of `metrics.py` and `lint.py`). A word is a whitespace-separated token
after Markdown clean-up; an inline code span is one word.

## The depth of a rewrite and the scripts

The owner chooses the depth: edit, restructure, or cold-reader rewrite. Three scripts behave
differently when the rewrite changes the order of the text:

- `sidebyside.py` shows a sentence that moved inside its section as "moved out" and "moved in",
  not as removed and added. At the depth edit, a move is itself a finding.
- `integrity.py` rates the length of each section. At the depth cold-reader rewrite, content
  that moved between sections makes the section ratios warn; read them against the outline
  that the owner approved. The document ratio stays meaningful at every depth.
- `sweep.py` evaluates its rules on the changed units only. A sentence that only moved is not
  evaluated; the independent check reads what the new order implies.

## chunk.py

Splits large documents into chunks at structure boundaries (headings first, then blank lines,
then table rows) and writes a manifest for `merge.py`.

```
python3 chunk.py SOURCE --to DIR [--max-single N] [--limit N] [--min-soft N] [--exclude NAME]
```

Proves: the chunks of each document concatenate to the original byte for byte (checked after
writing; exit 1 if not). Does not prove: that a boundary is a good place for a writer to start.

```
python3 chunk.py docs/ --to work/chunks
# docs/install.md      8120 words   2 part(s)  4010,4110   concatenation OK
# verification: every document rebuilds byte-identically from its chunks
```

## merge.py

Rebuilds each document from its rewritten chunks in the order of the manifest.

```
python3 merge.py --manifest MANIFEST --parts DIR --to DIR [doc-id ...]
python3 merge.py --self-test --manifest MANIFEST --src SOURCE
```

Proves: the chunks are joined in the planned order; the self-test shows that unchanged chunks
rebuild the originals apart from blank lines at the joins. Does not prove: anything about the
content of the rewrite (run `integrity.py` on the merged documents). Exit 1 when a chunk is
missing.

```
python3 merge.py --manifest work/chunks/manifest.tsv --parts work/rewrite --to work/merged
# install          merged (2 part(s)) -> work/merged/install.md
# guides__upgrade  incomplete: missing part02.md
```

## integrity.py

Compares a rewrite with its original and checks the protected content.

- Exact checks (FAIL): code blocks, headings, table shapes, links, quoted strings of two words
  or more, and the metadata block under the H1.
- Item checks for inline code spans, numbers, reference tokens and identifiers, uppercase
  requirement keywords, and, with `--names FILE`, the names of the project (terms, status
  words, fixed names; one per line, multi-word names allowed; tracked in prose,
  case-insensitive, whole words). A shorthand list of references ("ID-25, 26, 349", "REQ-4
  and 7") counts as each reference in full (ID-25, ID-26, ID-349), so a rewrite that writes
  them in full keeps them:
  - an item of the original that is not in the rewrite (dropped) is a FAIL;
  - an item of the rewrite that is not in the original (added) is a FAIL;
  - an item with fewer occurrences in the rewrite is a WARN, because it can be a dropped
    statement;
  - an item with more occurrences is an INFO line ("repeated", counted once per item). A
    writer who splits a compound requirement can repeat its keyword, its identifier, or its
    inline code.
- Warnings: list item counts, bold and italic spans (FAIL with `--strict-emphasis`), and
  length. The document length warns above `--max-ratio` (default 1.10), a section above
  `--max-section-ratio` (default 1.25), and both below `--min-ratio` (default 0.75). Growth
  suggests over-splitting and repeated nouns; a large shrink suggests dropped content. A
  section with no prose in the original that gains prose (an orientation sentence under a
  heading) is not rated; an INFO line names it, so that the reviewer reads what was added.
- `--expected FILE` lists differences that the owner has authorized, one per line:
  `+ TOKEN` (the rewrite adds it), `- TOKEN` (the rewrite removes it), or `~ OLD => NEW`. A
  matching FAIL or WARN is reported as "authorized" in its own section. A line that matches no
  item is compared with the plain words of the prose, so that an authorized rename that
  happened is never reported as unused. A line that matches nothing is reported as unused.
  Lines that start with "#" are comments: put the number of the owner's fact above the
  lines that it authorizes (`# F2`, then `+ RM-52`).

```
python3 integrity.py ORIGINAL REWRITTEN [--expected FILE] [--names FILE] [--ref-pattern REGEX] [--strict-emphasis] [--max-ratio R] [--max-section-ratio R] [--min-ratio R] [--quiet]
```

Proves: the listed tokens, names, and structures are the same in the original and the rewrite
(files, or directories paired by relative path), apart from the differences the owner
authorized. Does not prove: that the meaning is the same. A number written as a word is
reported as dropped. Exit 0 when there is no FAIL, 1 when there is one, 2 for a usage error.

```
python3 integrity.py docs/api.md rewrite/api.md --expected owner-answers.txt --names names.txt --quiet
# Authorized differences (--expected):
#        9b. Names (--names): dropped name 'session store' x1 (original line 47) [line 3: ~ session store => token store]
# INTEGRITY: PASS (0 warnings, 1 repeated, 2 authorized)
```

## sidebyside.py

Writes a review file for the independent check. Each part of the original is followed by its
rewrite, in small pairs:

- Sections pair at their headings. In a section, code blocks, tables (row by row), and lists
  (item by item) pair in order; the paragraphs between them form a prose group.
- Inside a prose group or a list item, the sentences are aligned. A run of unchanged sentences
  is one pair marked "unchanged", printed in short form (`--full` prints it all). Each changed
  stretch is its own pair; a changed pair longer than `--max-words` (default 250) is split
  further at sentence boundaries where the alignment allows it.
- A sentence that occurs unchanged at another place in the same section of the rewrite is
  "moved": it appears as "moved out" and "moved in", each with the number of the other, and
  the moves of a section are listed at its top.
- After each changed pair, a "DIFF" line shows the word-level difference with `[-removed-]`
  and `{+added+}`.

Pair numbers are stable within a run. `DIR/NAME.compare.md` is written for each file pair.

```
python3 sidebyside.py --orig ORIGINAL --new REWRITTEN --to DIR [--max-words N] [--full]
```

Proves: nothing. It arranges the text for a reader who did not write the rewrite. The
alignment is mechanical: a sentence that changed by one word is "changed", not "moved".

```
python3 sidebyside.py --orig docs --new rewrite --to review
# api.md   pairs   88  changed   21  unchanged   65  moved   2  warnings 0 -> review/api.compare.md
# DIFF: … the client {+must+} send the token …
```

## sweep.py, traps.tsv, and traps-logic.tsv

The sweep builds worklists from a trap list. A forward rule finds a precise word of the
original that the rewrite has fewer times (it may have become a near-synonym: "due" written as
"must", "covers" as "includes", "may" as "can"). A reverse rule finds a word that the rewrite
adds more often than the original licenses it: then, thus, because, only, must, can, always,
never, all, when, will, and the tempting replacements of the forward rules. Each rule has a
note that states the difference.

The rules are evaluated on changed units, not on whole blocks. The pairing is that of
`sidebyside.py` (same pair numbers with the same `--max-words`): a unit is a stretch of changed
sentences of the rewrite together with the original sentences that it replaces. An unchanged
occurrence elsewhere in a long paragraph can therefore neither hide a dropped word nor license
an added one. Each worklist states how many blocks were compared, how many changed, and how
many units were evaluated, so that "no candidates" can be read correctly; an identical rewrite
is reported as identical.

- `traps.tsv` is the default: near-synonym substitutions and added words.
- `traps-logic.tsv` holds broad rules on very common words of logic: if, while, any, each,
  only, unless and except, negations, bounds (at least, more than, between, up to), at least
  one, if and only if, before, and until. Use them (`--with-logic`) for text where a change of
  meaning has a cost: specifications, contracts, policies, safety text. The independent check
  reads the same things pair by pair in the side-by-side file.
- `--rules FILE` can be given more than once; the files add up. Project rule files use the same
  format: `id`, `direction`, `pattern`, `counter`, `note`, tab-separated; lines that start
  with "#" are comments.
- `--to` is always a directory (created if missing); `DIR/NAME.worklist.md` is written for
  every file pair, also when it has no candidate.

At the end of a run the sweep prints the candidates per rule, most first, and the totals, so
that a coordinator sees which rule produces the volume.

```
python3 sweep.py --orig ORIGINAL --new REWRITTEN --to DIR [--with-logic] [--rules RULES.tsv ...] [--max-words N]
```

Proves: nothing. Each entry is a candidate; many are correct rewrites, and a change of a word
that no rule names is not found.

```
python3 sweep.py --orig docs --new rewrite --to sweep
#   must-added          2
#   only-added          1
# Blocks compared: 13; changed: 7; changed units evaluated: 10
```

## metrics.py

Measures documents: sizes; words per sentence (count, mean, median, 90th percentile, maximum,
share over 35 words, share under 8 words); sentences per paragraph; readability formulas;
vocabulary; diagnostics per 1,000 prose words (semicolons, passive candidates, lowercase
"may" and "should", vague words, intensifiers and hedges, sentence-initial pronouns, logical
connectives, "of", possessive "'s", articles); a cohesion figure (the share of non-first
sentences of a paragraph that have a visible link to the sentence before: a shared content
word, a starting pronoun or demonstrative, or a connecting word) with the counts of
used-before-defined abbreviations and forward references; and the length of table cells apart
from the sentences (count, mean, 90th percentile, maximum, share over 80 words). When more
than half of the prose words of a document are in table cells, a note says that the sentence
statistics describe less than half of it.

`--compare` pairs originals with rewrites and starts with the table "Length ratio and
connectives". A ratio above 1.10 or below 0.75 is flagged "look". The ratio is a signal, not a
target: find its cause, and do not pad or cut text to move it.

```
python3 metrics.py PATH [PATH ...] [--json OUT.json] [--md OUT.md]
python3 metrics.py --compare ORIG NEW [--json OUT.json] [--md OUT.md]
```

Proves: nothing about quality. The readability formulas measure sentence length and word
length only; a text can score better and say less. A visible link between two sentences does
not prove that the paragraph is coherent. The figures are signals for a second look, never
targets.

```
python3 metrics.py --compare docs rewrite --md metrics.md
# Document  Orig words  New words  Ratio  Flag  Conn/1k orig  Conn/1k new  Conn delta
# SET            12040      13890  1.154  look           9.4         10.1         0.7
```

## lint.py

Lists candidates for a second look in one file: long sentences (over 35 words by default),
chains of clauses, runs of very short sentences, sentence-initial pronouns, lowercase modal
verbs, vague words, intensifiers and hedges, filler phrases, nouns made from verbs, acronyms
without an expansion, "also if" and "also when" where "even if" or "even when" is meant,
coherence candidates (below), mixed spellings of one stem, names that the glossary says not
to use, and passive candidates (information only).

Coherence candidates:

- `used-before-defined`: an abbreviation whose expansion comes later in the file than its first
  use; with `--glossary`, a glossary term used before the sentence that defines it.
- `forward-reference`: a reference to a later section of the same document ("Section 6" under
  section 4, "below"). "Below" followed by a number, a sign, or a determiner ("below 1%",
  "below the floor") is a preposition and is not listed. All are listed, marked "pointer" when the sentence says that it points
  ("describes", "see") and "unmarked" otherwise; whether the sentence needs the later content
  is for the reader to judge.
- `unlinked-sentence`: in a paragraph of three or more sentences, a sentence that shares no
  content word with the sentence before it, does not start with a pronoun or a demonstrative,
  and has no connecting word near its start.

The acronym category is a list of term questions, not of errors. It skips standard identifiers
that technical readers know (HTTP, TLS, JSON, API, UTC, and others), tokens that are part of a
name in the glossary or in `--known PATH` (one name per line), and tokens with a parenthesized
or quoted expansion within 12 words.

`--glossary PATH` reads a Markdown table with a term column ("Term", "Names to use", or
"Name"; several names in one cell separated by ";") and a not-to-use column ("Do not use",
"Never", or "Names not to use"). A not-to-use entry that is a sentence with conditions ("for",
"except", "unless", "when", "as", or a long unquoted phrase) is not matched; it is listed once
at the end under "check by hand". Without a usable table the script prints the headers it
found and the accepted ones, and exits with 2.

```
python3 lint.py FILE.md [--glossary GLOSSARY.md] [--known KNOWN.txt] [--long N] [--max N]
```

Proves: nothing. None of these items is an error by itself. Exit 0 when the file was read, 2
when it or the glossary could not be used.

```
python3 lint.py rewrite/api.md --glossary glossary.md --known acronyms.txt --max 5
# == used-before-defined: ... (1)
#   L11    SLO: first use L11, expansion at L70 | The targets are stated as an SLO in Section 7.
```

## Known limits

- `integrity.py` expands a shorthand list only for whole numbers after a prefix with a hyphen
  ("REQ-4, 7"); a list of dotted numbers ("SEC-3.1, 3.2") is compared as written. It cannot
  authorize what an orientation sentence repeats from elsewhere in the set: add those items
  to the `--expected` file.
- No script shows a move inside a table cell or a change of punctuation after a lead. The
  independent check reads each cell in cell mode for both.
- `lint.py` judges first use and acronyms within one file; on a chunk, a term defined in an
  earlier chunk is reported as used before its definition.

## Order of use in a large document set

1. `metrics.py` on the originals: the baseline.
2. `chunk.py` on the originals, if a document is too large for one writer; read the first
   lines of each chunk.
3. Rewrite each chunk at the depth that the owner chose. After each one: `integrity.py`
   (original chunk against its rewrite, with `--expected` for the owner's authorized changes
   and `--names` for the project's names) and `lint.py` on the rewrite.
4. `sweep.py` over the whole set, with the trap list and any project rules; add
   `--with-logic` for text where a change of meaning has a cost. The writer checks every
   entry and corrects the rewrite.
5. `sidebyside.py` for each chunk, for the independent check by a reviewer who did not write
   the rewrite. Then the cold-read check where the depth requires it, and the owner's
   answers; a reviewer reads again any change made after the independent check.
6. `merge.py` to rebuild the documents, then `integrity.py` on the whole documents.
7. `metrics.py --compare` on the originals and the rewrites: the length ratio first, then the
   sentence distribution, the connectives, the cohesion figure, and the cell lengths. Report
   what was checked and what was not.
