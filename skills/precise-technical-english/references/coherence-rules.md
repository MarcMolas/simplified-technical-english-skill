# Coherence rules: C1 to C6

This file covers the level above the sentence: how a document, a section, and a paragraph tell the reader what they are about, introduce each thing before they use it, and follow one thread. The goal is that a reader who knows only the stated prerequisites and the text read so far understands each paragraph at the first reading, without going back and without reading ahead.

The file has the six C rules, cell mode, how they apply at each depth of a rewrite, the discourse pass that applies them, the paragraph map, and the cold-read check that tests the result. The checks for each rule are in the [review checklist](review-checklist.md#2-coherence).

**How the C rules rank.** P and M rules come before C rules: an orientation sentence never buys precision with a guess, and a reorder never changes meaning. C rules come before L rules: words that orient the reader are not waste (L3 does not count against them), and a correct order matters more than a sentence shape. A C rule is applied only as far as the depth of the rewrite permits; beyond that depth, it becomes a finding with a proposed order.

**Words used in this file.** An *orientation sentence* says what a section, a paragraph, a table, or a list is about. A *frame* announces an enumeration with its count or its organizing idea. A *label* names a segment of a cell or an item ("Status:", "Since:"). A *lead* is the words at the start of a group that govern the statements after them, or an element at the end of a group that governs it backward ([M4](meaning-protection.md#m4-keep-the-force-and-the-status)). A *gloss* is a short definition at the first use of a term. The *prerequisites* are what the reader is assumed to know before reading; the owner states them, or the writer assumes them and says so. In a rewrite, none of these four additions may add content: see [the depth of a rewrite](#coherence-and-the-depth-of-a-rewrite).

---

## C1 Announce, then explain

**Rule.** Each document, section, and paragraph opens by saying what it is about: its subject and its point (what the reader takes from it). In a white paper the opening states the claim. In a specification section it says what the section specifies, and for whom when the document states its audience. In a procedure it gives the goal and when to use it. A table or a long list has a lead-in that says what its rows or items are, when its heading and its header row do not already say it; a lead-in that repeats the column headers is padding (L3). An opening promises only what the block delivers.

**Why it matters.** A reader who knows the point reads each sentence as a step toward it. A reader who does not must hold every sentence in memory until the point arrives, and often reads the block twice.

> Weak: **5. Retention.** Audit records older than 400 days are moved to cold storage. Cold storage is read-only. Deletion requires the approval of the data protection officer. The move runs each night at 02:00 UTC.

> Coherent: **5. Retention.** This section specifies how long audit records stay in the main store, where they go after that, and who can delete them. Audit records older than 400 days are moved to cold storage each night at 02:00 UTC. Cold storage is read-only. Deletion requires the approval of the data protection officer.

The orientation sentence announces the three statements that follow and adds no fact; its source is those statements. The time of the move now stands next to the move (C3). Both changes need restructure depth.

The checks for C1 are in the [review checklist](review-checklist.md#c1-announce-then-explain).

---

## C2 Introduce before use

**Rule.** Each term, actor, abbreviation, component, and concept is introduced (named, and said what it is) at or before its first use, or is a stated prerequisite. A reference forward is marked as one ("section 6 describes …"), and the reader can go on without following it. No sentence depends on something that the text says only later.

**Why it matters.** A term used before its introduction makes the reader guess, and the guess shapes how the reader reads the introduction when it comes.

> Weak: The consumer moves a message to the DLQ after five failed attempts. A dead-letter queue (DLQ) holds messages that no consumer could process, so that an operator can inspect them.

> Coherent: A dead-letter queue (DLQ) holds messages that no consumer could process, so that an operator can inspect them. The consumer moves a message to the DLQ after five failed attempts.

> Weak: The retry limit from section 6 applies here.

> Coherent: The retry limit applies here: a message is retried at most five times (section 6 describes the retry policy).

In the second pair, the reader gets the fact that the sentence depends on, and the forward reference is marked as one. In a rewrite, "at most five times" must be stated in the document set; otherwise the forward reference stays and becomes an open question.

The checks for C2 are in the [review checklist](review-checklist.md#c2-introduce-before-use).

---

## C3 One thread, in an order the reader can follow

**Rule.** A paragraph has one topic, and its sentences follow one order principle that fits the content: time (events, steps); problem, cause, solution, limit (argument); general to specific, or whole to parts (description); condition, action, result (rules). Two threads are not interleaved: one is finished before the next starts. The sections of a document follow the order that a new reader needs.

**Why it matters.** Interleaved threads make each one look incomplete, and the reader must sort the sentences before understanding them.

> Weak: The installer copies the binaries to `/opt/agent`. A license key is required for more than 50 hosts. The installer then registers the service with systemd. Keys are issued by the vendor portal. Finally, the installer starts the service.

> Coherent: The installer copies the binaries to `/opt/agent`, then registers the service with systemd, and finally starts the service. A license key is required for more than 50 hosts; keys are issued by the vendor portal.

Two threads, installation and licensing, now come one after the other. The installation steps keep their order and their "then" and "finally", because the order of steps carries meaning (see [the depth of a rewrite](#coherence-and-the-depth-of-a-rewrite)). At restructure depth, the licensing sentences can become their own paragraph.

The checks for C3 are in the [review checklist](review-checklist.md#c3-one-thread-in-an-order-the-reader-can-follow).

---

## C4 From the known to the new

**Rule.** Each sentence starts from something already established (the topic, a term just introduced) and puts the new information toward its end. A sentence that opens with something unknown makes the reader hold it without context.

**Why it matters.** The start of a sentence tells the reader what it is about; the end is where the reader expects the news. A sentence in the reverse order makes the reader hold the news until the topic arrives.

> Weak: Each node runs a replica of the log. A term of 30 seconds, renewed by heartbeats, is held by one node, the leader.

> Coherent: Each node runs a replica of the log. One node, the leader, holds a term of 30 seconds and renews the term with heartbeats.

The second sentence now opens with "node", which the first sentence established, and ends with the new facts.

The checks for C4 are in the [review checklist](review-checklist.md#c4-from-the-known-to-the-new).

---

## C5 Link each sentence to what came before

**Rule.** The link between a sentence and the one before it is visible: a repeated key term, a pronoun with one referent (P3), or a connecting word that states a true relation (L2). A sentence with no link to its paragraph is linked, moved to where it belongs, or given its own paragraph. It is never deleted (M2).

**Why it matters.** A paragraph without links reads as a collection of sentences: the reader cannot tell which sentence explains which.

> Weak: The session cache keeps session data for 15 minutes. Sessions are created at login. The office network uses IPv6. When the cache is full, the oldest session is evicted.

> Coherent: The session cache keeps session data for 15 minutes. Sessions are created at login. When the cache is full, the oldest session is evicted.
>
> The office network uses IPv6.

The second and the third sentence link to the first through "session" and "cache". The sentence about IPv6 shares nothing with the paragraph; at restructure depth it becomes its own paragraph in the same section, and only a cold-reader rewrite can move it to the section where it belongs. At edit depth, it stays in place and becomes a C5 finding with a proposed order.

The checks for C5 are in the [review checklist](review-checklist.md#c5-link-each-sentence-to-what-came-before).

---

## C6 Frame lists, sequences, and dense items

**Rule.** An enumeration is announced with its count or its organizing idea ("three conditions", "in order"), its items are parallel (P7), and it is closed before a new thread starts. A frame gives a count only when the original states that count, or when each counted item is one thing of the class that the frame names and the grouping is not an open question; otherwise the frame names the organizing idea without a count. A count is a value (M1, M3): a wrong count is an added wrong figure. A long table cell or list item gives its information in the fixed order of its kind ([text types](text-types.md#roadmap-status-report-changelog-decision-record)) and separates its segments; in a rewrite at restructure depth and above, a cell or item with more than one statement goes through [cell mode](#cell-mode).

**Why it matters.** A frame tells the reader how many items to expect and how they relate. A dense cell without order makes every reader search the whole cell for the one segment they need.

> Weak: A node joins the cluster if it has the cluster key, its clock is within 2 s of the leader's clock, and its version is 4.2 or later, and then it downloads the latest snapshot.

> Coherent: A node joins the cluster if three conditions hold:
>
> - It has the cluster key.
> - Its clock is within 2 s of the leader's clock.
> - Its version is 4.2 or later.
>
> After it joins, the node downloads the latest snapshot.

The frame "if three conditions hold" announces the count, and each item is one condition. The list is closed before the next statement. "After it joins" renders the original's "then". A dense status cell is in [passage D of the worked example](example-rewrite.md#passage-d-a-dense-status-cell).

> Original (a changelog cell): the limit was raised to 50 GiB; the flag `cache.v1` was removed; no job read it; the queue was renamed.

> Weak frame: Changes (four): the limit was raised to 50 GiB; the flag `cache.v1` was removed; no job read it; the queue was renamed.

> Coherent frame: Changes: the limit was raised to 50 GiB; the flag `cache.v1` was removed; no job read it; the queue was renamed.

The weak frame counts segments, not changes: "no job read it" is a statement about the flag, not a change, so "four" is an added wrong figure. The frame without a count names the idea and leaves the grouping as the original gives it.

The checks for C6 are in the [review checklist](review-checklist.md#c6-frame-lists-sequences-and-dense-items).

---

## Cell mode

Cell mode is the procedure for a dense table cell or list item in a rewrite. It applies C6, L1, and M4 together. It takes the one thing that a full sentence-by-sentence rewrite does well, one statement in each sentence with its subject, in an order the reader can follow, and keeps what the M rules protect: the terms, the tenses, the status words, the force, the references, and the content.

**When it applies.** In a rewrite at restructure depth or above, to a table cell or a list item that holds more than one statement. Signals of such a cell: more than about 40 words, a chain of semicolons, nested parentheses. Cell mode does not apply to a data cell (a value, a number, an identifier, a name, a short phrase), to a cell with one statement, or to a cell whose exact text other documents cite, such as a row name in the first column. At edit depth, the rule of the [depth table](meaning-protection.md#the-m-rules-by-depth) holds: a chain becomes sentences in the same cell when no word is added.

**The procedure.**

1. **Mark each lead and the end of its scope:** the next lead of the same level, or the end of its sentence or of the cell, as the original's punctuation shows. Mark each element that governs its group from the end, and each colon that only explains. Mark each boundary where the original's punctuation permits two readings ([M4](meaning-protection.md#m4-keep-the-force-and-the-status)).
2. **Write one statement in each sentence, inside the cell.** The cell stays one cell on one line. Each independent statement becomes its own sentence, with its subject in that sentence. When a split separates a statement from its subject, the new sentence repeats the subject from the same cell, in the original's own noun, never a synonym. A repeated subject or lead is not added content; the length line counts it as repetition. A list of parallel noun phrases under one lead is one statement with an enumeration, and stays a list.
3. **Keep each statement under its lead,** with the form of M4 that fits the group ([choosing a form](meaning-protection.md#m4-keep-the-force-and-the-status)). Read each change of punctuation after a lead as a split. Do not split across a boundary with two readings: keep that group in one sentence as worded, record the open question, and segment the rest of the cell.
4. **Put the sentences in the fixed order of the cell's kind** ([text types](text-types.md#roadmap-status-report-changelog-decision-record)). An order that carries meaning (a chronology, a sequence of steps, a priority) is kept. A sentence moves together with its lead, and never into the scope of a lead that did not govern it.
5. **Keep each fragment that has one reading** (P7). A fragment that a split leaves without its subject is completed only within the limits of [completing a fragment](meaning-protection.md#completing-a-fragment), or keeps its lead.
6. **Add no connecting word.** A relation that the chain left unstated stays unstated ([M3](meaning-protection.md#m3-add-nothing)).
7. **Read the cell signals** of the [diagnostics](../SKILL.md#diagnostics-not-limits), and state the cause of each signal that stays.

A cell left unchanged because one boundary is uncertain is a failure: the uncertainty covers one group, not the cell. An open question of the cell can often be settled from the owner's sources; then the cell gets a second pass with the facts ([the owner's facts](meaning-protection.md#the-owners-facts)). [Passage E of the worked example](example-rewrite.md#passage-e-cell-mode) shows a status cell and a history cell in cell mode, and [passage F](example-rewrite.md#passage-f-a-second-pass-with-the-owners-facts) a second pass.

**Labels in a cell.** A label names what the cell already makes explicit ("Status:", "Since:"). A statement's own verb can become its label ("is specified" becomes "Specified:") when the label governs exactly what the verb governed, and no more.

**A gloss inside a cell.** A gloss goes at the term's first use in the cell. It is short, it uses the words of its source (the glossary, the same document set, or a term fact), and it brings in no term that is not defined. A gloss that needs more than a short phrase belongs in a glossary: the writer proposes the entry, and the cell keeps the term.

---

## Coherence and the depth of a rewrite

The owner chooses one of three depths: edit, restructure, or cold-reader rewrite. If the owner does not choose, use edit and say so. The table of what each depth permits is in SKILL.md and in [meaning protection](meaning-protection.md#the-m-rules-by-depth). For the C rules:

- **Edit.** Fix what can be fixed inside a sentence (C4, a pronoun or a repeated term for C5). Record each other C problem as a finding with a proposed order.
- **Restructure.** Reorder sentences and paragraphs within a section, split and merge paragraphs, add an orientation sentence, a frame, a label, or a gloss, and take a dense cell or item through cell mode.
- **Cold-reader rewrite.** Restructure, and also add an introduction, an overview, or a glossary section, and move content between sections, after the owner approves an outline.

The limits that hold at every depth are in [meaning protection](meaning-protection.md#the-m-rules-by-depth): an order that carries meaning (steps, precedence, chronology, numbered requirements) is protected, also inside a cell; an orientation sentence, a frame, a label, and a gloss add no content and are listed with their sources; and each reorder is read for what it implies.

---

## The discourse pass

The discourse pass is the first working step of every workflow: writing new text, a rewrite, and a review. It comes before the sentence pass.

1. **State the reader and the prerequisites.** Ask the owner; without an answer, assume them and say what you assumed.
2. **Write the point of each section and each paragraph in one line:** what it is about and what the reader takes from it. If you cannot state the point in one line, the paragraph has two topics or none: a C3 finding.
3. **Check the order of the points.** Mark each thing used before it is introduced (C2), each dependence on later text, and each place where two threads are interleaved (C3).
4. **Act as the depth permits.** At edit depth, record the findings and propose an order; fix only what can be fixed inside a sentence. At restructure depth, reorder, frame, and add orientation within the limits. At cold-reader depth, write the outline, get the owner's approval, then apply it.
5. **Then run the sentence pass** (P, then L), and then the M checks.

---

## The paragraph map

The paragraph map is a deliverable from restructure depth up, and a working note at edit depth. It has one line for each paragraph: its number, its point, and what changed in its order. Keep it compact.

| # | Point | Order change |
|---|---|---|
| 5.1 | Audit records move to read-only cold storage after 400 days, and only the data protection officer can approve a deletion | Orientation sentence added (source: 5.1, sentences 1 to 4); the time of the move joined to the move |

---

## The cold-read check

The cold-read check tests the result. It is required from restructure depth up, and recommended for any text for new readers.

1. A reviewer who has not seen the document, its subject, or the paragraph map reads each section once, in order, with only the stated prerequisites.
2. Without looking back, the reviewer writes: what the section is about; its point in two sentences; each term, actor, or abbreviation that was not introduced; each place where the reviewer had to stop or read again, and why.
3. The writer compares the answers with the paragraph map. A mismatch is a C finding, and the text is corrected, not the reviewer.

With agents, the reviewer is a subagent that receives only the text and the prerequisites. A correction made after the cold read is a change after the independent check: a reviewer reads it again (M7).
