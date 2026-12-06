# Meaning protection: M1 to M7

The M rules apply to every rewrite: any change to existing text, from one word to a full document set. They are strict. A rewrite changes how the text says something, never what it says. Only the owner can change what a text means; when the owner supplies a fact or a decision, apply it and cite it in the finding. A fact or a decision of the owner counts only when it is recorded: in the facts file ([the owner's facts](#the-owners-facts)), in the approved glossary, or in the house rules.

When an M rule conflicts with a [precision rule](precision-rules.md) (the original is ambiguous, and P3 asks for one referent), the M rule wins: keep the ambiguity and record an open question. When an M rule conflicts with a [coherence rule](coherence-rules.md) or a [legibility rule](legibility-rules.md), the M rule wins.

This file has the M rules by depth of a rewrite, the seven rules, how to handle ambiguity and open questions, how to record and apply the owner's facts, the protocol of the independent check, and the large document set workflow in detail. The checks for each rule are in the [review checklist](review-checklist.md).

---

## The M rules by depth

The owner chooses the depth of a rewrite: how far the writer can go beyond the words of each sentence. There are three depths: **edit**, **restructure**, and **cold-reader rewrite**. If the owner does not choose, use edit and say so. Each depth permits what the depth above it in the table permits, and more.

| Depth | The writer can change | The writer cannot change |
|---|---|---|
| edit | Words inside sentences; punctuation; splitting and joining sentences; inside a table cell or list item, a chain of independent statements becomes sentences in the same cell, when each already has its subject and verb and no word is added | The order of sentences and paragraphs; no sentence is added |
| restructure | Everything of edit, and: the order of sentences in a paragraph and of paragraphs in a section; splitting and merging paragraphs; an orientation sentence at the start of a section, a paragraph, a table, or a list; a frame for an enumeration; a definition or gloss moved to the first use, or added from the glossary, from the same document set, or from a term fact; inside a cell or item, the order of its segments, sentences or labelled segments, and a label that names what the text already makes explicit ("Status:", "Since:", "Condition:"); [cell mode](coherence-rules.md#cell-mode) for a cell or item with more than one statement, with a subject repeated from the same cell and a fragment completed within the limits of [M3](#completing-a-fragment); a list written in running text becomes a vertical list where the house rules permit new lists | Headings, their order, and section numbers; numbered items and their numbers; table rows and columns; identifiers; content does not move to another section; nothing is removed |
| cold-reader rewrite | Everything of restructure, and: an introduction or an overview, a glossary section, content moved between sections, sections reordered | Nothing of this row before the owner approves an outline: the sections in their new order, one line each, and what moves where |

These rules hold at every depth:

- **An order that carries meaning is protected:** the steps of a procedure, an order of precedence, a chronological record, a numbered list of requirements, also inside a cell. Reorder only what has no such meaning. If you cannot tell, do not reorder, and record a question.
- **An orientation sentence, a frame, a label, and a gloss add no content.** They announce, name, or repeat what the block or the document set already states: no new fact, claim, value, condition, actor, or cause. Each one is listed in the delivery with its source (the statements that it announces, or the glossary entry or section that it comes from), so that the reviewer can check it. With the [completion of a fragment](#completing-a-fragment), these are the defined exceptions to M3. Connecting words stay under M3: add one only for a relation that the original states.
- **After a reorder, check what the new order implies.** Moving a sentence can suggest a time order or a cause that the original does not state, and can change what a pronoun or a definite noun phrase ("the release", "the move") points to. Read the reordered block against M3 and P3.
- **M2 is checked by section from restructure depth up:** each statement of the original is found somewhere in the same section of the rewrite.
- **The independent check (M7) is required from restructure depth up,** for every kind of text.
- **Length.** The length line reports the ratio twice: with everything, and without the added orientation sentences, frames, labels, and glosses. The growth signal (more than about 10%) applies to the second figure. In cell mode, the line also reports the words that repeated leads and subjects add, apart from the orientation words.

---

## M1 Protected content stays identical

**Rule.** These keep their form in a rewrite: code blocks; inline code and identifiers; placeholders in commands and examples (`<token>`, `<USERNAME>`); numbers and units; dates; versions; references and requirement identifiers; requirement keywords; quoted text and text of record; defined terms and fixed names; links; and the headings, tables, and lists to which other text refers. No protected item is dropped, changed, or invented.

M1 protects each item's form and presence, not its count. When a split needs it, the new sentence repeats the requirement keyword, the lead, the defined term, the identifier, or the inline code span, so that the new sentence keeps its force (M4) and its referent (P3).

**Why it matters.** Other text, other documents, tests, and contracts point to these items. A changed number is a changed fact, and a changed heading breaks every link to it. A model fills in a placeholder as readily as it invents a number, and a filled placeholder turns a template into a wrong instruction.

> Original: The client MUST send `If-Match` with the ETag of the last `GET` response (see §4.2).

> Weak rewrite: The client must send the If-Match header with the ETag of the most recent GET response (see section 4.2).

> Precise rewrite: The original stays as it is. It has one idea, one actor, and one keyword with a clear scope.

The weak rewrite lowered the keyword, removed the code formatting of two identifiers, and changed the form of a reference that a script or a reader can search for.

**A split that repeats a protected item.**

> Original: The client MUST validate the token on each request and, when the token expires, request a new one from `/oauth/token` before it retries.

> Precise rewrite: The client MUST validate the token on each request. When the token expires, the client MUST request a new token from `/oauth/token` before it retries.

The two verbs have different conditions, so the split is right (L1). The second sentence repeats the subject and the keyword, so that the second obligation keeps its force; without the repeated "MUST", it would read as a description. `integrity.py` reports the repeated keyword as information, not as a failure.

**What the script does.** `integrity.py` reports an item of the original that the rewrite does not have at all as a failure, an item that only the rewrite has as a failure, fewer occurrences as a warning, and more occurrences as information. A difference that the owner authorized (a rename under the glossary, a corrected value) goes into a file for `--expected` (`+ TOKEN`, `- TOKEN`, `~ OLD => NEW`), and the script reports it as authorized. The script finds project reference tokens only with their pattern (`--ref-pattern`) and does not check placeholders outside code spans; compare those by hand.

The checks for M1 are in the [review checklist](review-checklist.md#m1-protected-content-stays-identical).

---

## M2 Drop nothing

**Rule.** Every statement, condition, exception, qualifier, and reference of the original is in the rewrite. At edit depth, each one is in the same block. From restructure depth up, each one is in the same section, because sentences and paragraphs can move within it.

**Why it matters.** A dropped exception turns a rule into a broader rule. A dropped qualifier ("at least", "where lawful", "if any") changes what passes a test. A rewrite that is more than about 25% shorter than its original needs this rule checked block by block.

> Original: Unless the account is frozen, a refund of up to EUR 500 is issued automatically within 2 business days.

> Weak rewrite: A refund of up to EUR 500 is issued automatically. The refund takes up to 2 business days.

> Precise rewrite: A refund of up to EUR 500 is issued automatically within 2 business days, unless the account is frozen.

The weak rewrite dropped the exception. A frozen account now gets an automatic refund. ("Up to EUR 500" stays in the precise rewrite: whether the bound is included is a question for the owner, not for the writer.)

The checks for M2 are in the [review checklist](review-checklist.md#m2-drop-nothing).

---

## M3 Add nothing

**Rule.** Add no actor, cause, time order, restriction, obligation, permission, example, or value that neither the original nor a recorded owner decision states. Typical added words: then, thus, because, only, must, can, always. Three small changes add meaning in the same way: a changed article ("a" for "the", or the reverse), a changed grammatical number (singular for plural, or the reverse), and a moved negation ("does not require X to" for "requires X not to"). The defined exceptions are an orientation sentence, a frame, a label, or a gloss at restructure depth or above, which announces or repeats what the document set already states and is listed with its source ([the M rules by depth](#the-m-rules-by-depth)), and the [completion of a fragment](#completing-a-fragment) within its limits. A correction among the owner's facts is recorded and still not applied ([the owner's facts](#the-owners-facts)).

A relation that a chain of clauses leaves unstated stays unstated: a split adds no "because", "therefore", "then", or "so that" unless the original states the relation. A count in a frame ("three conditions", "Changes (four):") is a value: a wrong count is an added wrong figure, and a frame gives a count only under the test of [C6](coherence-rules.md#c6-frame-lists-sequences-and-dense-items).

**Why it matters.** Short sentences invite connecting words, and each connecting word states a relation. When the original does not state that relation, the rewrite has added a fact.

> Original: When the occlusion alarm sounds, the pump stops and the display shows the line number.

> Weak rewrite: When the occlusion alarm sounds, the pump stops. Then the display shows the line number.

> Precise rewrite: The original stays as it is.

"Then" adds a time order. The original does not say whether the display changes before, after, or at the same moment as the pump stops, and a test written from the weak rewrite checks an order that the device does not promise.

The table of words that a rewrite adds, with what each one adds and when it is correct, is in the [trap list](near-synonym-traps.md#words-that-a-rewrite-adds). The checks for M3 are in the [review checklist](review-checklist.md#m3-add-nothing).

### Completing a fragment

A fragment with one reading stays a fragment ([P7](precision-rules.md#p7-complete-statements)), unless a split leaves it without its subject. Then, at restructure depth and above, the writer completes it within these limits:

- The completion uses only words of the same cell or item, or words of a reading fact that names that point ([the owner's facts](#the-owners-facts)). The subject is the antecedent's own noun. In a table, it can be the row name when the column header or the cell makes the row's subject the only candidate. A verb is added only when the cell's lead, its column header, or the same sentence fixes the tense and the status.
- It never turns a decision, a plan, or a target into a fact, and never adds a place, a time, a cause, or a scope.
- When the verb cannot be fixed, the fragment keeps a lead instead of a verb ("Status: parked.").

The independent check reads each completion under M3.

> Original (a roadmap cell): Parquet export planned for 2027-01, depends on the storage upgrade (RM-41); CSV export unchanged.

> Weak rewrite: The Parquet export ships in 2027-01. It depends on the storage upgrade (RM-41). The CSV export stays unchanged until then.

> Precise rewrite: Parquet export planned for 2027-01. The Parquet export depends on the storage upgrade (RM-41). CSV export unchanged.

The split left "depends on the storage upgrade" without its subject, so the subject comes back from the same cell, in its own words. "Parquet export planned for 2027-01" and "CSV export unchanged" keep their subjects and have one reading, so they stay fragments. The weak rewrite turned a plan into a fact ("ships") and added a time that the cell does not state ("until then").

---

## M4 Keep the force and the status

**Rule.** Every statement keeps its force and its status ([P4](precision-rules.md#p4-exact-force)), and every lead keeps its scope. A lead is the words at the start of a group that govern the statements after them: a status label ("Specified; in production since 2026-03-17:"), a dated lead ("Decided on 2026-05-04:"), a topic lead with a colon ("Exports:"), a scope phrase ("For the EU region only:"), or a requirement keyword. A lead governs up to the next lead of the same level or the end of its sentence, cell, or item, as the original's punctuation shows. An element that governs its group from the end is treated as a lead ([below](#an-element-that-governs-from-the-end)). In a contract, a standard, or a binding policy, "shall", "must", and "will" stay exactly as the document uses them, unless the house rules direct a change.

**Why it matters.** A recommendation that becomes an obligation adds work and cost; a requirement that becomes a fact is never tested; a status that changes misleads every reader who plans with it.

> Original: Operators should rotate the key every 90 days.

> Weak rewrite: Operators must rotate the key every 90 days.

> Original: Encryption at rest is specified for version 2.

> Weak rewrite: Version 2 encrypts data at rest.

The first rewrite turned a recommendation into an obligation. The second turned a specified feature into a fact about the product.

**A keyword that loses its scope in a split.**

> Original: The client MUST validate the signature and the timestamp before it accepts the message.

> Weak rewrite: The client MUST validate the signature. The client checks the timestamp before it accepts the message.

> Precise rewrite: The original stays as it is.

In the weak rewrite, the timestamp check is no longer an obligation, and the order "before it accepts" now governs only the second check.

**A colon that explains is not a lead.** Read the words before the colon as a sentence on their own. If they are a complete sentence, and the words after the colon explain, name, or list what that sentence already says ("The release has one blocker: the security review is still open."), the colon explains: it governs the rest of its own sentence and nothing after it. If the words before the colon are a label, a status, a date, a topic, or a scope phrase, which the words after it need in order to be complete statements, the colon closes a lead.

**A split inside the scope of a lead.** No statement ends up outside the lead that governed it, and none ends up inside a lead that did not govern it. When a split divides the statements that one lead governs, use one of three forms:

1. Each new sentence repeats the lead.
2. The governed group stays in one sentence.
3. The lead becomes a sentence of its own that names what follows; the governed statements follow it, and the group is closed before the next lead starts. Use this form only where the block makes the end of the group visible, by the next lead or by the end of the cell or item, and say in the delivery which one closes it.

**Choosing a form.** For a group of three or more statements, prefer form 3, or a lead moved to the front ([an element that governs from the end](#an-element-that-governs-from-the-end)). For a short group, prefer form 2. Use form 1 only for two statements, or where the other forms fail: form 3 needs a visible end of the group, and form 2 a group that reads as one sentence. A lead repeated three or more times in one cell is a signal to regroup.

A change of punctuation after a lead is a change of scope. A semicolon that becomes a full stop, or a comma that becomes a semicolon, is checked as a split: the word-level difference shows one changed character and hides a moved boundary.

> Original: Decided on 2026-05-04: the export moves to the new cluster; the registry stays read-only until the move ends; open: the date of the move.

> Precise rewrite (form 3): Decided on 2026-05-04, for the export and the registry. The export moves to the new cluster. The registry stays read-only until the move ends. Open: the date of the move.

The lead names what it governs, and the next lead ("Open:") closes the group, so the date of the move does not read as decided. The words "for the export and the registry" are orientation, listed with their source.

**Nested leads.** In "Specified; in production since 2026-03-17: a; built and switched off: b", the outer lead ("Specified") governs both groups, and each inner lead governs only its own group and refines the outer status. Write each inner group as a sentence that starts with the outer lead and its own inner lead (form 1: "Specified; in production since 2026-03-17: a. Specified; built and switched off: b."), or keep the whole nesting in one sentence (form 2). Form 3 fits the outer lead only when its sentence names every inner group. Where an inner lead replaces the outer status instead of refining it ("Planned; in beta since 2026-10-06: the export API"), do not put the two statuses side by side in a new sentence: the inner group gets its own lead alone, if the original's structure permits that reading, or the nesting stays in one sentence as worded.

**A boundary with two readings.** When the original's punctuation permits two readings of where a lead's scope ends, do not split across that boundary: keep the group that holds it in one sentence, exactly as worded, and record an open question with the two readings (M5). Segment the rest of the cell or item as usual; one uncertain boundary does not hold back the rest.

The checks for M4 are in the [review checklist](review-checklist.md#m4-keep-the-force-and-the-status).

### An element that governs from the end

A closing reference that supports several statements, a trailing status ("…; all switched off"), and a trailing scope phrase ("in the core", "by decision 12") govern their group backward. Treat such an element as a lead that governs backward. A split keeps it with every statement that it supports, in one of these ways:

- The group stays in one sentence (form 2).
- The element moves to the front as the lead of the group, in the same words and with no new claim, when the cell shows which statements it supports; then form 2 or form 3 applies.
- The element is repeated with each statement, only when the original shows that it supports each one.

If it is uncertain which statements the element supports, that is a boundary with two readings.

> Original (a decision cell): The export moves to the new cluster and the registry stays read-only until the move ends (DR-14).

> Weak rewrite: The export moves to the new cluster. The registry stays read-only until the move ends (DR-14).

> Precise rewrite: The original stays as it is, with an open question: "Does DR-14 support both statements, or only the second?"

The weak rewrite cut DR-14 from the first statement. Nothing in the cell shows whether the reference supports one statement or both, so the group stays in one sentence. A reading fact that settles it permits the split.

---

## M5 Do not resolve an ambiguity by a guess

**Rule.** If the original has two readings, keep a wording that is as open as the original, and record an open question for the owner. The list of open questions is a deliverable; it often has more value than the rewrite.

A source that states the fact settles a reading, and applying it is not a guess: the owner's answer, one of the owner's primary sources, or another place in the same document set. Record it as an owner's fact ([the owner's facts](#the-owners-facts)). A source that only makes one reading more likely, a pattern, or a convention settles nothing. Two sources that state different facts are a contradiction ([below](#ambiguity-and-open-questions)).

**Why it matters.** A writer who picks a reading turns a question that the owner could answer into a decision that nobody made. The open question can show a real contradiction or a gap in the design.

> Original: The supervisor approves the change and notifies the requester's manager, who must confirm it within 24 hours.

> Weak rewrite: The supervisor approves the change and notifies the requester's manager. The manager must confirm the change within 24 hours.

> Precise rewrite: The original stays as it is, with an open question: "'it' can be the change or the notification. Does the manager confirm the change, or confirm receipt of the notification?"

The checks for M5 are in the [review checklist](review-checklist.md#m5-do-not-resolve-an-ambiguity-by-a-guess).

---

## M6 Do not rename

**Rule.** Do not rename without the owner's authority. Keep the name that the original uses at that place, unless the owner-approved glossary maps that name to its glossary name. A mapping that is only a candidate, or that is not in the glossary, changes nothing: keep the name and record a term question. List each rename under the glossary for `integrity.py` as an authorized difference (`~ OLD => NEW` in the `--expected` file). What counts as a mapping, and why a dated record keeps the name of its date, is in [P1](precision-rules.md#p1-one-name-for-one-thing).

**Why it matters.** Two names that look like synonyms can name two things that the owner keeps apart on purpose. Merging them is a decision about the design, and only the owner can make it. Once the owner has made it in the approved glossary, keeping the old name breaks P1.

> Original: Section 2 says "ledger account"; section 5 says "GL account".

> Weak rewrite (no approved mapping): "Ledger account" in both sections.

> Precise rewrite (no approved mapping): Each section keeps its name. Term question: "Are 'ledger account' (section 2) and 'GL account' (section 5) one thing? If yes, which name goes into the glossary?"

> Precise rewrite (the approved glossary maps "GL account" to "ledger account"): "Ledger account" in both sections, and `~ GL account => ledger account` in the `--expected` file.

The checks for M6 are in the [review checklist](review-checklist.md#m6-do-not-rename).

---

## M7 An independent check

**Rule.** Text where a change of meaning has a cost (normative, contractual, safety, or regulatory text, and claims made to investors or customers), and every text rewritten at restructure depth or above, is compared with its original, block by block, by a reviewer who did not write the rewrite. The reviewer corrects each change of meaning that the writer introduced and reports it with its rule, its kind (dropped, added, actor, force, logic, term, protected, English), and its severity from the severity table of SKILL.md.

**Why it matters.** The writer of a rewrite reads what was meant, not what was written, and does not see a change of meaning that a second reader sees at once.

The procedure is the [protocol of the independent check](#the-independent-check-block-by-block). The checks for M7 are in the [review checklist](review-checklist.md#m7-an-independent-check).

---

## Ambiguity and open questions

**How to recognize an ambiguity.** Write the two readings as two separate sentences. If a reader would act differently on each, the original is ambiguous. The usual sources are a pronoun with two antecedents (P3), a "may" or a "will" with two forces (P4), the scope of "only", "not", "and", or "or" (P5), a condition between two statements (P5), and a word with two senses (P6).

**How to keep it open.** Keep the original wording at the point of ambiguity. You can still split the sentence elsewhere, as long as the split does not cut the ambiguous link. Do not add a word that picks a reading.

**How to write an open question.** An open question is of one of two kinds: an ambiguity (the original has two readings) or a missing fact (the original, or the facts for new text, leave out a value, an actor, a status, or a definition). Number each question, give its severity and its kind, and fill in the template of its kind. These templates are the same in SKILL.md and in the worked example.

Ambiguity:

1. The location: document, section, and block.
2. The original, quoted.
3. The readings, each as a full sentence.
4. What depends on the answer.
5. The wording for each reading, ready to apply.

Missing fact:

1. The location: document, section, and block.
2. The original, quoted.
3. The fact that is needed, and what depends on it.
4. The wording with a marked placeholder for the answer.

> Q3 (major, ambiguity). Section 4.3, paragraph 1: "when the secret is rotated, it remains valid for 24 hours". Reading A: the previous secret stays valid for 24 hours after the rotation. Reading B: the new secret is valid for 24 hours only. Depends on it: receivers must accept two secrets during an overlap (A), or must expect a new rotation every 24 hours (B). Wording for A: "When the secret is rotated, the previous secret remains valid for 24 hours." Wording for B: "A new secret is valid for 24 hours after the rotation."

> Q4 (major, missing fact). Section 4.3, paragraph 1: "failed deliveries are retried several times". Needed: the number of retries, or the setting that holds it and its default; without it, receivers cannot tell when the retries end. Wording: "Failed deliveries are retried [number] times with exponential backoff."

**Contradictions between documents.** When two documents of a set say different things, record both locations and both statements in one open question. Do not choose; the more recent or the more detailed document is not always the correct one.

**Term questions.** A term question is a question about a name: two names for one thing, one name for two things, or an abbreviation without an expansion (P1, P6, M6). Term questions are delivered with the glossary additions, because their answers change the glossary.

**One place for each question.** A finding that became an open question is one row of the findings table, with the number of the question; its readings, its detail, and its wording are only in the question.

**Order and delivery.** Order the open questions by severity, critical first. Deliver them with every rewrite and every review, even when the text itself is not yet accepted. An answer to a question becomes an owner's fact (next section).

---

## The owner's facts

An owner's fact is an answer to an open question or a term question, recorded with its number, its kind, and its source. Only the owner can change what a text means; the facts file is how the owner's answers reach the text in a form that a reviewer can check.

**Where the answers come from.** Before a question goes to the owner, look for its answer in the owner's primary sources, when the owner gives access to them: the decision records, the specification that the text cites, the code, the changelog, and the version history. A source must state the fact; a pattern or a convention is not a source ([M5](#m5-do-not-resolve-an-ambiguity-by-a-guess)). Record the path of the source and the quote that states the fact. A question that no source settles goes to the owner. The facts file goes to the owner with the delivery, and the owner can correct any fact in it.

**Three kinds of fact.**

| Kind | What it states | What a rewrite does with it |
|---|---|---|
| reading | Which of two readings the original has: the scope of a lead or a reference, a referent, a boundary | Applies it: the statement goes under the lead that governs it, the group can be split, the noun can be repeated, and a word of the fact itself can complete a fragment ([completing a fragment](#completing-a-fragment)). A reading adds no statement that the original does not make. |
| term | The meaning of a term or the expansion of an abbreviation | Can add it as a gloss, in the words of the fact ([a gloss inside a cell](coherence-rules.md#cell-mode)) |
| correction | The original is out of date or wrong | Does not apply it: the original's statement stays as worded, and the delivery lists the correction for the owner, who changes the source. A rewrite changes how the text says something, never what it says. |

**The facts file.** One entry for each fact: its number (F1, F2, …), the open question that it answers, the unit (document, section, and block; in a table, the row and the column), its kind, the fact in the fewest words that state it, and its source (the path and the quote, or "owner's answer" with its date). [Passage F of the worked example](example-rewrite.md#passage-f-a-second-pass-with-the-owners-facts) has a facts file.

**A fact settles the one point it names.** It licenses no other change in the same block. Where the same question arises at another place in the set, the same fact applies there, and each finding cites it.

**Applying the facts.**

1. Run the rewrite of each affected block again with the facts. A second pass with facts is normal, not a failure.
2. Cite the fact's number in each finding that applies it ("F3").
3. Add each protected item that a fact brings into the text (a date, a reference, a name) to the `--expected` file, under a comment line with the fact's number (`# F2`, then `+ RM-52`).
4. Update the glossary when a fact changes or defines a name.
5. List each correction in the delivery, apart from the open questions.
6. Get each changed block read under [the independent check](#the-independent-check-block-by-block).

---

## The independent check, block by block

**Who.** A reviewer who did not write the rewrite. The reviewer corrects the rewrite and reports. The reviewer does not rewrite text that has no defect.

**Inputs.** The pairs of original and rewritten blocks (`sidebyside.py` writes them), the glossary, the house rules, the facts file, the `--expected` file of authorized differences, and the writer's findings and open questions.

**What a pair is.** `sidebyside.py` pairs sections at their headings, and inside a section pairs code blocks, table rows, and list items in order; the paragraphs between them form a prose group. Inside a prose group or a list item, it aligns the sentences: a run of unchanged sentences is one pair marked "unchanged", and each changed stretch is its own pair, with a word-level difference under it. When the rewrite splits or joins sentences, the changed stretch holds all the resulting sentences. A sentence that occurs unchanged at another place in the same section is marked "moved out" and "moved in", and the moves of a section are listed at its top.

**A restructured text.** From restructure depth up, the pairs of one section are read together, starting from the list of moves at its top, because statements can move between blocks of a section. The reviewer also checks what an edit does not produce:

- M2 by section: each statement of the original section is somewhere in the rewritten section.
- Each orientation sentence, frame, label, and gloss against the source that the writer listed: it announces, names, or repeats that source, and adds no fact, claim, value, condition, actor, or cause.
- Each count in a frame against what it counts: the original states the count, or each counted item is one thing of the class that the frame names (C6, M3).
- What each reorder implies: no new time order or cause, and each pronoun still points to its noun (M3, P3).
- In each cell or item in cell mode, each change of punctuation after a lead, read as a split: each statement is still under the lead that governed it, and under no other (M4).
- Each completed fragment under M3: its words come from the same cell or from a reading fact, and it turns no decision or plan into a fact ([completing a fragment](#completing-a-fragment)).
- Each element that governs from the end of its group: it is still with every statement that it supports, and with no other.

**Changes from an owner's fact.** At every depth, the reviewer reads each change that cites a fact against the facts file: the change does what the fact says and no more, and no correction was applied ([the owner's facts](#the-owners-facts)).

**For each pair, ask eight questions.** Each question is one kind of change of meaning.

| Kind | Question | Rules |
|---|---|---|
| dropped | Is every statement, condition, exception, qualifier, example, and reference of the original in the rewrite? | M2 |
| added | Does the rewrite state an actor, a cause, a time order, a restriction, an obligation, a permission, an example, or a value that neither the original nor a recorded owner decision states? | M3 |
| actor | Does each action have the same actor? After a split, does each pronoun point to the same thing as in the original? If the original is ambiguous, is the rewrite as open? | P2, P3, M5 |
| force | Does each statement keep its kind and its status, each keyword its subject and its scope, and each lead its scope? | P4, M4 |
| logic | Are "and", "or", "not", "only", "all", "each", the bounds, the comparisons, and the order of conditions the same? Are the articles, the grammatical number, and the place of each negation the same? | P5, M2, M3 |
| term | Is each defined term, fixed name, status word, and parameter name the same as in the original at that place, apart from renames that the approved glossary maps? Did a near-synonym replace a precise word? | P1, P6, M6 |
| protected | Does the rewrite drop, change, or invent an item that M1 protects, in a way that neither the original nor a recorded owner decision states? | M1 |
| English | Is the rewrite correct English that a reader can follow? | P7, L rules |

**Severity.** This table and the note under it are the ones in SKILL.md, word for word.

| Severity | Meaning |
|---|---|
| critical | The change or the defect alters whether an action is required, forbidden, or permitted, who acts, a value, a security property, or a right. A dropped or added condition or exception that changes one of these is critical, and so is an added wrong figure that a reader acts on. |
| major | A bound that is not stated; a term or a status that is not defined or is used in two senses; a factual claim without support; a qualifier lost or added that does not change what a reader must do; a wrong count in a frame that no reader acts on. |
| minor | A legibility defect, redundant wording, or a connecting word that does not alter what a careful reader does. |

For a defect of the original, grade an ambiguity by the worst reading that the text permits. A contradiction between two statements about an actor, a value, an obligation, or a status is critical.

**How to correct.**

- Correct every change of meaning that the writer introduced. If you cannot tell which wording is right, restore the original wording.
- Make the smallest change that restores the meaning, usually one word or one clause.
- If the original is ambiguous and the rewrite resolved it, restore a wording that keeps both readings, even if the sentence becomes longer. Add the open question.
- When a split needs it, repeat the keyword or the lead, the defined term, the identifier, or the inline code span in the new sentence (M1).
- Do not change the headings or the structure of tables and lists.
- After the corrections, run `integrity.py` again, with the `--expected` file. It must pass.

**Report format.**

```
# Independent check: <document> <chunk>

## Result
- Pairs read: N of N.
- Changes of meaning that the writer introduced: N (critical N, major N, minor N), all corrected.
- New open questions for the owner (in the original): N.
- integrity.py after corrections: pass, or fail with the reason.

## Changes of meaning
| # | Pair | Severity | Rule (kind) | Original | Rewrite before | Correction |
(for example: 3 | 41 | critical | M3 (added) | ... | ... | ...)

## New open questions for the owner (in the original)
(ambiguities and defects of the original that the reviewer found,
 in the templates of "Ambiguity and open questions")

## Patterns
(at most five lines: changes that repeat, for the sweep and for the writers)
```

Quote at most 30 words in a cell. List every change of meaning, including the ones that you corrected at once. If you did not read every pair, say how many you read. Do not claim a check that you did not run.

---

## Workflow for a large document set

This workflow is for a document set that two or more writers rewrite under a coordinator: the person or agent who plans the work, assigns the chunks, and integrates the results. The steps are in order: each one prevents a failure that the later steps cannot repair, and no text changes after the last reviewer has read it. The scripts are aids: they find candidates and prove that protected content is unchanged; they do not judge meaning. Their usage and what each one proves are in [`scripts/README.md`](../scripts/README.md).

### 1. Build the glossary first, and get it approved

- **What to do.** Collect the documents' own defined terms (definition sections, terms in bold at first use, tables of terms), product names, interface labels, parameter names, abbreviations, and status words. Write one row for each thing, in the columns Term, Definition, Do not use, and Context, with a status (candidate or approved); the scripts read "Term" and "Do not use", and accept "Names to use" and "Never" as aliases. With the glossary, the owner chooses the depth of the rewrite ([the M rules by depth](#the-m-rules-by-depth)) and states the reader and the prerequisites. Get the owner's approval of the glossary and the depth before any rewrite starts. Each approved mapping from a name not to use to its glossary name becomes a line in the `--expected` file.
- **Why.** One name for one thing is the most useful vocabulary rule of a set. Writers who start without the glossary create variants, and each variant must later be found and corrected in every chunk.
- **Script.** None finds the candidates; read for pairs of names with the same head noun. Once the glossary exists, `lint.py --glossary` reports each name that the glossary says not to use, and `lint.py --known` takes the list of abbreviations that need no expansion.

### 2. Find the house rules, and treat them as protected

- **What to do.** Find the style guide, the status words, the spelling directive, the requirement keyword convention, the fixed sentences of record, and the names not to use. Give them to every writer as protected content.
- **Why.** The controlled vocabulary that a set already has fits its subject better than any external list. A rewrite that "corrects" a house rule breaks every document that relies on it.
- **Script.** `integrity.py` protects what it can match (keywords, code, numbers, references, headings, quoted strings); give it the pattern of the set's reference tokens with `--ref-pattern`. Write the status words and the fixed names as a project rule file in the format of `traps.tsv`. Pass it to `sweep.py` with `--rules`, together with `--rules traps.tsv` (a list of `--rules` files replaces the default), or together with `--with-logic`, which adds `traps.tsv` and `traps-logic.tsv`.

### 3. Run a pilot on two documents of different types

- **What to do.** Run `metrics.py` on the originals for the baseline. Then take two documents of different text types, for example a specification and a white paper, through every step below. The coordinator and the owner read the result. Add each new failure to the instructions for the writers before the rest starts.
- **Why.** The first rewrites show the failures that the instructions did not foresee. A correction after the pilot changes one set of instructions; a correction after the whole set changes every chunk.
- **Script.** `metrics.py` for the baseline; the scripts of each later step on the two pilot documents.

### 4. Split large documents only at structure boundaries

- **What to do.** Split at headings. Where a section is still too large for one writer, split at a blank line between blocks, and inside a long table only between rows. Never split inside a paragraph, a list item, a code block, or a table row. Read the first lines of each chunk. Record the order of the chunks.
- **Why.** A split inside a structure breaks the structure that M1 protects and the references that point into it. A table split between rows leaves rows without their header; give the writer the header with the chunk.
- **Script.** `chunk.py` splits in that order (headings, then blank lines, then table rows), proves that the chunks rebuild the original byte for byte, and writes a manifest for `merge.py`.

### 5. Give each writer the context of the neighbors

- **What to do.** Give each writer the heading outline of the whole document, the glossary, and the chunks before and after the assigned chunk, to read only. A writer checks each cross-reference against the outline and records a question instead of a guess.
- **Why.** A writer who sees one chunk cannot tell a correct reference to another chunk from a wrong one, and either reports false errors or "corrects" correct references.
- **Script.** None. Take the outline from the headings of the original; the manifest of `chunk.py` gives the order of the chunks.

### 6. Rewrite each chunk

- **What to do.** Each writer runs the discourse pass on the assigned chunk ([coherence rules](coherence-rules.md#the-discourse-pass)), rewrites it at the chosen depth under M1 to M6, and records the findings, the open questions, the added orientation sentences with their sources, and, from restructure depth up, the paragraph map.
- **Why.** The findings and the open questions are the input of every later step.
- **Script.** `lint.py` on the rewrite, for diagnostics.

### 7. Check every chunk mechanically for protected content

- **What to do.** Run `integrity.py` on each chunk, original against rewrite, with the `--expected` file and, with `--names`, the project's names in prose, and fix every failure. A failure stays only with a recorded reason. A warning (fewer occurrences of an item, a section more than 1.25 times or less than 0.75 times its original) is a signal to read that place, not a failure.
- **Why.** A script can check protected content completely, so no reviewer needs to spend attention on it. `integrity.py` catches structural slips: a dropped or invented number, a lost reference, a changed keyword, a broken table.
- **Script.** `integrity.py`.

### 8. Sweep the whole set for near-synonym traps and added words

- **What to do.** Run `sweep.py` with `traps.tsv` and the project rule files over the whole set, and add `--with-logic` (the broad rules of `traps-logic.tsv` on words of logic, bounds, and exceptions) where a change of meaning has a cost. The writers check every entry of the worklists for their chunks, make the smallest correction, and record it. When a decision about a word changes, apply it to every chunk already done.
- **Why.** Word-level shifts repeat across a set, because each writer meets the same tempting replacement. The sweep comes before the independent check, so that the reviewer reads the corrected text.
- **Script.** `sweep.py`, `traps.tsv`, and the project rule files. How to read the entries is in the [trap list](near-synonym-traps.md#how-to-use-the-list-in-a-sweep).

### 9. Check each chunk side by side, by a reviewer who did not write it

- **What to do.** Write the pairs of each chunk with `sidebyside.py`. A reviewer who did not write the chunk reads every pair under the [protocol of the independent check](#the-independent-check-block-by-block), corrects the rewrite, and reports.
- **Why.** Writers miss their own changes of meaning. The independent check is the step that finds changes of force, actor, and logic, which no script detects.
- **Script.** `sidebyside.py`, then `integrity.py` after the corrections. The pair numbers of `sidebyside.py` and `sweep.py` are the same.

### 10. Run the cold-read check

- **What to do.** From restructure depth up, give each rewritten section, with only the stated prerequisites, to a reviewer who has not seen the document, its subject, or the paragraph map, and compare the answers with the paragraph map ([the cold-read check](coherence-rules.md#the-cold-read-check)). Correct the text for each mismatch.
- **Why.** The independent check proves that the meaning is the same; only a reader who knows nothing but the text can show whether it is understood at the first reading.
- **Script.** None. `lint.py` lists candidates for terms used before they are defined, forward references, and sentences with no link to the one before.

### 11. Settle the open questions with the owner's facts

- **What to do.** Look for the answers in the owner's primary sources first, where the owner gives access. Send the remaining open questions of all chunks to the owner, grouped so that one question that arises in two or more chunks is asked once. Record each answer as an owner's fact, and apply the facts in every chunk where the question arises, as [the owner's facts](#the-owners-facts) describes.
- **Why.** An answer applied in one chunk and not in another makes two names or two rules for one thing.
- **Script.** `integrity.py` on the changed chunks.

### 12. Get each later change read again

- **What to do.** Give each pair that changed after the independent check (a correction after the cold read, a change from an owner's fact, a late sweep decision) to a reviewer who did not make the change.
- **Why.** A correction is a rewrite too, and the M rules apply to it. Text that no reviewer read after its last change has had no independent check.
- **Script.** `sidebyside.py` for the changed pairs.

### 13. Rebuild the documents and check them again

- **What to do.** Rebuild each document with `merge.py`, and run `integrity.py` on each rebuilt document, original against rewrite, with the `--expected` file.
- **Why.** A missing chunk or a wrong join shows only in the whole document.
- **Script.** `merge.py`, then `integrity.py`.

### 14. Measure before and after, length ratio first

- **What to do.** Run `metrics.py --compare` for each document and for the set: the length ratio first, then the distribution of sentence lengths, the cohesion figure, the cell lengths, and the diagnostics. Report the ratio with everything and without the added orientation sentences, frames, labels, and glosses. When a document is more than about 10% longer than its original by the second figure, find the cause and state it. When it is more than about 25% shorter, check block by block that nothing was dropped (M2). Do not pad or cut text to move the ratio. `integrity.py` uses the same signals by default: a warning when a document is more than 1.10 times or less than 0.75 times its original. Report readability scores as measures of word and sentence length only.
- **Why.** Growth is the fastest signal of over-splitting, repeated nouns, and "of" chains. A readability score that rises says that sentences got shorter, not that the text got clearer.
- **Script.** `metrics.py --compare`.

### 15. Report what was checked and what was not

- **What to do.** Report, for each document: the checks that ran and their results (the depth, integrity passes, pairs read of the total, sweep entries checked and changed, sections that had the cold read, changes read again after the independent check), the checks that did not run, the open questions and where they are, and the glossary candidates that wait for approval.
- **Why.** The owner decides on the basis of the report. A check that is reported but did not run is worse than a check that is reported as missing.
- **Script.** None. The numbers come from the outputs of the scripts and the reports of the independent check.
