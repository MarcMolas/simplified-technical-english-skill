#!/usr/bin/env python3
"""Split large Markdown documents into chunk files at structure boundaries,
for parallel rewriting, and write a manifest that merge.py uses to rebuild
them.

Usage:
  python3 chunk.py SOURCE --to DIR [--max-single N] [--limit N] [--min-soft N] [--exclude NAME ...]
SOURCE is a directory (every *.md under it; hidden directories and names
given with --exclude are skipped) or one Markdown file. DIR must not exist
or must be empty. Output: DIR/<doc-id>/partNN.md and DIR/manifest.tsv, where
doc-id is the relative path without ".md", with "/" written as "__".

What it proves: for every document, the concatenation of its chunk files is
byte-identical to the original. The script checks this after writing and
exits with status 1 if a check fails. It does not judge whether a boundary
is a good place for a writer to start; read the first lines of each chunk.

Rules
  * Words = whitespace-separated tokens (as wc -w).
  * A document of at most --max-single words (default 6000) is one chunk.
  * A larger document is split into chunks of at most --limit words
    (default 5500). Boundaries, in order of preference:
      1. before a line that starts with "## " or "### " (outside code);
      2. only inside a section that is still over the limit: before a
         "#### " heading, or after a blank line (outside code and tables);
      3. only inside a single table that is itself over the limit: between
         two table rows (never between the header, the delimiter row, and
         the first body row).
    Never inside a fenced code block, never inside a line.
  * Among the allowed boundaries, a dynamic program picks the split with the
    most even chunk sizes, a penalty for weaker boundaries, a strong penalty
    for chunks under --min-soft words (default 1500), and a small cost per
    extra chunk.

Manifest columns (tab-separated)
  doc_id, rel_path, part, words, start_line, end_line, first_line_text,
  join_before, starts_mid_table, starts_mid_list
  join_before = none (part 01) | blank (heading or blank-line boundary)
                | tight (between two table rows, or no blank line before it)

Exit codes: 0 all documents verified; 1 a document does not rebuild
byte-identically, a chunk is over the limit, or a code block is not closed;
2 usage error (DIR not empty, SOURCE missing).
"""

import argparse
import math
import os
import re
import sys

MAX_SINGLE = 6000
LIMIT = 5500
MIN_SOFT = 1500


def doc_id(rel_path):
    """'guides/install.md' -> 'guides__install'."""
    return rel_path[:-3].replace('/', '__')


def source_docs(src, exclude=()):
    """Relative paths of the *.md files under src (hidden directories and
    names in exclude skipped), sorted, with '/' as separator."""
    out = []
    for root, dirs, files in os.walk(src):
        dirs[:] = sorted(d for d in dirs if not d.startswith('.') and d not in exclude)
        for name in files:
            if name.endswith('.md'):
                rel = os.path.relpath(os.path.join(root, name), src)
                out.append(rel.replace(os.sep, '/'))
    return sorted(out)


def split_lines(data):
    """Split bytes into lines that keep their b'\\n' (the last may lack it).
    Joining the result gives back the input exactly."""
    lines = data.split(b'\n')
    out = [line + b'\n' for line in lines[:-1]]
    if lines[-1]:
        out.append(lines[-1])
    return out

FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
H23_RE = re.compile(r"^#{2,3} ")
H4_RE = re.compile(r"^#### ")
DELIM_RE = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$")
LIST_RE = re.compile(r"^\s*(?:[-*+]|\d{1,3}[.)])\s+")

# Boundary kinds and their penalties in the DP (cost units: a chunk 1000
# words away from the even target costs 100).
PENALTY = {"h23": 0, "h4": 30, "blank": 50, "row": 80}
PENALTY_MID_LIST = 20      # extra cost for a blank-line boundary inside a list
PENALTY_SMALL = 2000       # chunk under MIN_SOFT words
COST_PER_CHUNK = 40


def words(s):
    return len(s.split())


class ChunkError(Exception):
    pass


class Doc:
    def __init__(self, rel, data):
        self.rel = rel
        self.id = doc_id(rel)
        self.data = data
        self.raw = split_lines(data)
        self.lines = [b.decode("utf-8") for b in self.raw]
        self.n = len(self.lines)
        self.w = [words(b.decode("utf-8")) for b in self.raw]
        self.cum = [0]
        for x in self.w:
            self.cum.append(self.cum[-1] + x)
        self.total = self.cum[-1]
        self._annotate()

    def words_between(self, a, b):
        return self.cum[b] - self.cum[a]

    def _annotate(self):
        n = self.n
        self.in_fence = [False] * n   # fence lines included
        self.fence_open = [False] * n
        fence = None
        for i, line in enumerate(self.lines):
            m = FENCE_RE.match(line)
            if fence is None:
                if m:
                    fence = (m.group(1)[0], len(m.group(1)))
                    self.in_fence[i] = True
                    self.fence_open[i] = True
            else:
                self.in_fence[i] = True
                if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= fence[1] \
                        and line.strip().strip(fence[0]) == "":
                    fence = None
        if fence is not None:
            raise ChunkError("%s: unclosed fenced code block" % self.rel)
        self.blank = [l.strip() == "" for l in self.lines]
        self.table = [(not self.in_fence[i]) and self.lines[i].lstrip().startswith("|")
                      for i in range(n)]
        self.delim = [self.table[i] and bool(DELIM_RE.match(self.lines[i].rstrip("\n")))
                      for i in range(n)]
        self.listy = [(not self.in_fence[i]) and not self.blank[i] and
                      (bool(LIST_RE.match(self.lines[i])) or
                       (self.lines[i][:1] in (" ", "\t") and not self.table[i]))
                      for i in range(n)]
        # table runs: maximal runs of consecutive table lines
        self.table_id = [-1] * n
        self.tables = []  # (start, end_exclusive)
        i = 0
        while i < n:
            if self.table[i]:
                j = i
                while j < n and self.table[j]:
                    j += 1
                for k in range(i, j):
                    self.table_id[k] = len(self.tables)
                self.tables.append((i, j))
                i = j
            else:
                i += 1

    def boundary_kind(self, b):
        """Kind of a split before line index b (0 < b < n), or None."""
        line = self.lines[b]
        if self.in_fence[b] and not self.fence_open[b]:
            return None  # inside a fenced block (or before its closing line)
        if not self.in_fence[b] and H23_RE.match(line):
            return "h23"
        if not self.in_fence[b] and H4_RE.match(line):
            return "h4"
        prev = b - 1
        if self.blank[prev] and not self.in_fence[prev] and not self.blank[b]:
            return "blank"
        if self.table[prev] and self.table[b] and self.table_id[prev] == self.table_id[b]:
            # keep header + delimiter + first body row together
            if self.delim[b] or self.delim[prev]:
                return None
            if b >= 2 and self.delim[b - 2] and self.table_id[b - 2] == self.table_id[b]:
                return None
            return "row"
        return None

    def mid_list(self, b):
        """Best effort: the last non-blank line before b and the first
        non-blank line from b are both list lines."""
        i = b - 1
        while i >= 0 and self.blank[i]:
            i -= 1
        j = b
        while j < self.n and self.blank[j]:
            j += 1
        return i >= 0 and j < self.n and self.listy[i] and self.listy[j]

    def candidates(self):
        """Allowed boundaries with their kind, in the order of preference."""
        kinds = {b: self.boundary_kind(b) for b in range(1, self.n)}
        h23 = [b for b, k in kinds.items() if k == "h23"]
        allowed = {b: "h23" for b in h23}
        edges = [0] + h23 + [self.n]
        for a, z in zip(edges, edges[1:]):
            if self.words_between(a, z) <= LIMIT:
                continue
            level2 = [b for b in range(a + 1, z) if kinds[b] in ("h4", "blank")]
            for b in level2:
                allowed[b] = kinds[b]
            sub = [a] + level2 + [z]
            for p, q in zip(sub, sub[1:]):
                if self.words_between(p, q) <= LIMIT:
                    continue
                # only a single table over the limit may be split between rows
                for (ts, te) in self.tables:
                    if ts >= p and te <= q and self.words_between(ts, te) > LIMIT:
                        for b in range(ts + 1, te):
                            if kinds[b] == "row":
                                allowed[b] = "row"
        return allowed

    def split(self):
        if self.total <= MAX_SINGLE:
            return [0, self.n], {}
        allowed = self.candidates()
        pos = [0] + sorted(allowed) + [self.n]
        m = len(pos)
        kmin = math.ceil(self.total / LIMIT)
        best = None
        for k in range(kmin, kmin + 4):
            target = self.total / k
            INF = float("inf")
            # dp[c][j]: min cost covering lines [0, pos[j]) with c chunks
            dp = [[INF] * m for _ in range(k + 1)]
            back = [[-1] * m for _ in range(k + 1)]
            dp[0][0] = 0.0
            for c in range(1, k + 1):
                for j in range(1, m):
                    best_v, best_i = INF, -1
                    for i in range(j - 1, -1, -1):
                        size = self.cum[pos[j]] - self.cum[pos[i]]
                        if size > LIMIT:
                            break
                        if dp[c - 1][i] == INF:
                            continue
                        cost = dp[c - 1][i] + ((size - target) / 100.0) ** 2
                        if size < MIN_SOFT:
                            cost += PENALTY_SMALL
                        if i > 0:
                            b = pos[i]
                            cost += PENALTY[allowed[b]]
                            if allowed[b] == "blank" and self.mid_list(b):
                                cost += PENALTY_MID_LIST
                        if cost < best_v:
                            best_v, best_i = cost, i
                    dp[c][j], back[c][j] = best_v, best_i
            if dp[k][m - 1] == INF:
                continue
            total_cost = dp[k][m - 1] + COST_PER_CHUNK * k
            if best is None or total_cost < best[0]:
                cuts, j, c = [], m - 1, k
                while j > 0:
                    cuts.append(pos[j])
                    j = back[c][j]
                    c -= 1
                cuts.append(0)
                best = (total_cost, cuts[::-1])
        if best is None:
            raise ChunkError("%s: no split satisfies the %d-word limit" % (self.rel, LIMIT))
        return best[1], allowed


def main(argv=None):
    global MAX_SINGLE, LIMIT, MIN_SOFT
    ap = argparse.ArgumentParser(description="Split Markdown documents into chunks at structure boundaries.",
                                 epilog="Exit 0: verified. Exit 1: a check failed. Exit 2: usage error.")
    ap.add_argument("source", help="directory of Markdown files, or one file")
    ap.add_argument("--to", required=True, help="output directory (must not exist or be empty)")
    ap.add_argument("--max-single", type=int, default=MAX_SINGLE)
    ap.add_argument("--limit", type=int, default=LIMIT)
    ap.add_argument("--min-soft", type=int, default=MIN_SOFT)
    ap.add_argument("--exclude", action="append", default=[], metavar="NAME",
                    help="directory name to skip (repeatable)")
    args = ap.parse_args(argv)
    MAX_SINGLE, LIMIT, MIN_SOFT = args.max_single, args.limit, args.min_soft
    if os.path.isdir(args.source):
        src, docs = args.source, source_docs(args.source, args.exclude)
    elif os.path.isfile(args.source):
        src, docs = os.path.dirname(os.path.abspath(args.source)), [os.path.basename(args.source)]
    else:
        sys.stderr.write("chunk.py: not found: %s\n" % args.source)
        return 2
    out_root = args.to
    if os.path.exists(out_root) and (not os.path.isdir(out_root) or os.listdir(out_root)):
        sys.stderr.write("chunk.py: %s exists and is not an empty directory\n" % out_root)
        return 2
    os.makedirs(out_root, exist_ok=True)

    rows = []
    failures = []
    for rel in docs:
        with open(os.path.join(src, rel), "rb") as fh:
            data = fh.read()
        try:
            d = Doc(rel, data)
            cuts, allowed = d.split()
        except ChunkError as e:
            failures.append(str(e))
            continue
        ddir = os.path.join(out_root, d.id)
        os.makedirs(ddir)
        sizes = []
        for p, (a, z) in enumerate(zip(cuts, cuts[1:]), start=1):
            part = "%02d" % p
            with open(os.path.join(ddir, "part%s.md" % part), "wb") as fh:
                fh.write(b"".join(d.raw[a:z]))
            wc = d.words_between(a, z)
            sizes.append(wc)
            first = next((d.lines[i].strip() for i in range(a, z) if not d.blank[i]), "")
            first = first.replace("\t", " ")[:80]
            if p == 1:
                join, kind, mid_table, mid_list = "none", "start", "no", "no"
            else:
                kind = allowed[a]
                mid_table = "yes" if kind == "row" else "no"
                join = "tight" if (kind == "row" or not d.blank[a - 1]) else "blank"
                mid_list = "yes" if d.mid_list(a) else "no"
            rows.append([d.id, rel, part, str(wc), str(a + 1), str(z), first, join,
                         mid_table, mid_list, kind])
        parts = sorted(f for f in os.listdir(ddir) if f.endswith(".md"))
        joined = b""
        for f in parts:
            with open(os.path.join(ddir, f), "rb") as fh:
                joined += fh.read()
        ok = joined == data
        if not ok:
            failures.append(rel)
        if len(sizes) > 1 and any(x > LIMIT for x in sizes):
            failures.append(rel + " (chunk over limit)")
        print("%-50s %7d words  %2d part(s)  %-30s %s" % (
            rel, d.total, len(sizes), ",".join(str(x) for x in sizes),
            "concatenation OK" if ok else "CONCATENATION MISMATCH"))

    with open(os.path.join(out_root, "manifest.tsv"), "w", encoding="utf-8") as fh:
        fh.write("doc_id\trel_path\tpart\twords\tstart_line\tend_line\tfirst_line_text\t"
                 "join_before\tstarts_mid_table\tstarts_mid_list\n")
        for r in rows:
            fh.write("\t".join(r[:10]) + "\n")
    print("boundary kinds used: " + ", ".join(
        "%s %d" % (k, sum(1 for r in rows if r[10] == k)) for k in ("h23", "h4", "blank", "row")))
    print("%d documents, %d chunks, manifest: %s" % (len(docs), len(rows), os.path.join(out_root, "manifest.tsv")))
    if failures:
        print("FAILED: " + "; ".join(failures), file=sys.stderr)
        return 1
    print("verification: every document rebuilds byte-identically from its chunks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
