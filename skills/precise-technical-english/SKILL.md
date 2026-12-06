---
name: precise-technical-english
description: "Write, rewrite, and review technical English that a reader who knows only the stated prerequisites understands at the first reading. Strict about precision, coherent above the sentence, balanced about legibility, with no word list and no numeric limit as a rule. A rewrite keeps the meaning at the depth the owner chooses (edit, restructure, or cold-reader rewrite), and each ambiguity becomes an open question. Findings cite rule identifiers. Use for precise technical English, clear and precise technical writing, make this unambiguous, tighten this spec, review for ambiguity, restructure this document, rewrite this white paper, specification, RFC, runbook, or README, controlled language, plain technical English, readers with English as a second language, and translation-ready text. It is not an ASD-STE100 compliance tool."
license: MIT
metadata:
  version: "1.0.0"
---

# Precise Technical English

Precise Technical English is a way to write and review technical text so that each sentence has one reading, and the reader gets that reading the first time, in as few words as the content needs. Its goal above the sentence: a reader who knows only the stated prerequisites and the text read so far understands each paragraph at the first reading, without going back and without reading ahead.

The method is strict about precision, asks for coherence above the sentence, and uses judgment about legibility. It has no fixed word list and no numeric limit as a rule; numbers are diagnostics, never targets.

**Status of this skill.** Precise Technical English is an independent method. It takes one meaning for each word and one name for each thing from controlled languages such as ASD-STE100 Simplified Technical English, plain sentences from plain-language guidelines, keyword force from RFC 2119 and RFC 8174, and requirement patterns from EARS. It does not use the rules or the dictionary of ASD-STE100 and claims no compliance with any standard; where a contract requires ASD-STE100, use the standard with a trained person. "ASD-STE100" is a registered trademark of ASD. All text that this skill produces is AI-assisted, and a person who knows the subject must review it before use.

## Terms used in this skill

This table defines the words that the rest of the skill uses in a fixed sense.

| Term | Meaning |
|---|---|
| Original | The existing text before a rewrite |
| Rewrite | Any change to existing text, from one word to a document set; also the changed text |
| Depth | How far a rewrite can go: edit, restructure, or cold-reader rewrite; the owner chooses |
| Block | A heading, paragraph, list item, table row, or code block |
| Owner | The person responsible for the content, who answers open questions and approves the glossary and the depth |
| Writer | The person or agent who writes new text or a rewrite |
| Reviewer | A person or agent who reads text that someone else wrote and reports findings |
| Prerequisites | What the reader is assumed to know; stated by the owner, or assumed and said |
| Glossary | The set's names with their definitions, including status words, abbreviations, and names not to use |
| House rules | The set's own conventions: style guide, status words, spelling, keyword convention, fixed sentences |
| Protected content | What M1 lists; its form and presence stay in a rewrite |
| Orientation sentence | A sentence that says what a block is about. With a frame (the count or idea of an enumeration), a label ("Status:"), and a gloss (a short definition at first use), an addition a rewrite permits; it adds no content |
| Lead | The words at the start of a group that govern the statements after them: a status label, a dated lead ("Decided on <date>:"), a topic lead with a colon, a scope phrase ("For <X> only:"), or a requirement keyword; also an element at the end of a group that governs it backward, such as a closing reference ([M4](references/meaning-protection.md#an-element-that-governs-from-the-end)) |
| Cell mode | The procedure for a table cell or list item that holds more than one statement, from restructure depth up ([cell mode](references/coherence-rules.md#cell-mode)) |
| Discourse pass | The first step: the point of each section and paragraph in one line, and their order checked |
| Paragraph map | One line for each paragraph: its point, and what changed in its order |
| Cold-read check | A reading by a reviewer who knows only the prerequisites and the text |
| Finding | One problem, with its rule identifier and severity |
| Open question | A question only the owner can answer: an ambiguity with its readings, or a missing fact |
| Owner's fact | An answer to an open question or a term question, from the owner or from a source of the owner that states it, recorded with its number, kind (reading, term, or correction), and source ([the owner's facts](references/meaning-protection.md#the-owners-facts)) |
| Term question | A question about a name or an unexpanded abbreviation; delivered with the glossary additions |
| Near-synonym trap | A word pair that looks interchangeable and is not; see the [trap list](references/near-synonym-traps.md) |

---

## When to use

- Writing, rewriting, or reviewing any type in the table of [text types](#text-types)
- Restructuring a document whose paragraphs read as collections of sentences
- Preparing text for readers with English as a second language or for translation
- Building or enforcing the glossary of a document set, or rewriting a large set with two or more writers

## When not to use

- Text in a language other than English; translation; documentation planning, layout, and citation style.
- A statement of compliance with ASD-STE100, or aerospace maintenance text under a contract that requires ASD-STE100.
- Copy whose purpose is to persuade rather than inform (advertising, brand voice). A white paper that argues a case with evidence is in scope.
- Legal advice: the skill keeps the terms, conditions, and exceptions of a policy and does not judge their legal effect.
- Replacing the owner, or the review by a person who knows the subject.

---

## Required inputs

The work needs these inputs; the rule after the list covers a missing one.

- **The text, or the facts for new text,** with the source of each figure. The skill changes the wording, never the facts.
- **The text type** of each part ([text types](references/text-types.md)).
- **The reader and the prerequisites:** field, role, whether English is their second language, and what they already know.
- **For a rewrite: the depth.** If the owner does not choose, use edit and say so.
- **The glossary,** or the defined terms to build it from, each entry a candidate.
- **The house rules,** including the keyword convention (for example RFC 2119 with RFC 8174) and the spelling; without a directive, use American spelling and say so.
- **The owner's recorded facts and answers,** or a channel to the owner, and access to the owner's primary sources where the owner gives it (decision records, cited specifications, code, changelog, version history).
- **For a rewrite: what the text is for.** Normative, contractual, safety, or regulatory text, and claims to investors or customers, need the independent check (M7) at every depth.

**When a fact is missing.** For new text, if the text cannot be written without the fact and the user can answer, ask before drafting. For a rewrite or a review, do not stop: deliver the complete work, keep the original wording where a fact is missing, and record each missing fact and each ambiguity as an open question. Never invent a value, an actor, a term, or a status.

---

## The rules

There are four groups of rules, each with stable identifiers that findings cite: P (precision), C (coherence), L (legibility), and M (meaning protection). The full rules, with reasons and examples, are in [precision rules](references/precision-rules.md), [coherence rules](references/coherence-rules.md), [legibility rules](references/legibility-rules.md), and [meaning protection](references/meaning-protection.md); their checks are in the [review checklist](references/review-checklist.md).

### P: Precision (strict)

| Id | Rule | In one line |
|---|---|---|
| P1 | One name for one thing | One glossary name for each thing, role, state, and action, everywhere; defined terms and identifiers are never paraphrased. |
| P2 | Name the actor | Name who does each action that matters; passive when the actor is unknown, irrelevant, or everyone; never invent an actor. |
| P3 | One referent | Each pronoun, "this", "which", "such", and apposition has exactly one possible antecedent; with two candidates, repeat the noun. |
| P4 | Exact force | Each statement shows its kind (obligation, permission, recommendation, fact, plan, schedule, claim, and others); each keyword has its subject and scope. |
| P5 | Exact quantity and logic | Units, bounds that say which side is included, one reading for "only", "all", "not", "or", and conditions attached to their statement. |
| P6 | The exact word | The right meaning and only that meaning; no easier near-synonym, idiom, metaphor, intensifier, or empty hedge. |
| P7 | Complete statements | No telegraphic prose that leaves force, tense, or actor open; a fragment with one reading is fine; comparisons name both sides; lists are parallel. |
| P8 | State what is known | Fact, requirement, assumption, and opinion kept apart; each figure of performance or cost with its source or status. |

### C: Coherence (above the sentence)

| Id | Rule | In one line |
|---|---|---|
| C1 | Announce, then explain | Each document, section, and paragraph opens with its subject and its point; tables and long lists have a lead-in when their heading and header row do not already say what the rows are. |
| C2 | Introduce before use | Each term, actor, and abbreviation is introduced at or before its first use, or is a prerequisite; forward references are marked. |
| C3 | One thread, in an order the reader can follow | One topic for each paragraph, one order principle, no interleaved threads, sections in the order a new reader needs. |
| C4 | From the known to the new | Each sentence starts from what is established and puts the new information toward its end. |
| C5 | Link each sentence to what came before | A repeated term, a pronoun with one referent, or a true connecting word; an unlinked sentence is linked or moved, never deleted. |
| C6 | Frame lists, sequences, and dense items | Enumerations announced, parallel, and closed, with a count only when the original states it or each item is one thing of the class named; a dense cell or item in a fixed order with separated segments, through cell mode from restructure depth up. |

### L: Legibility (judgment)

| Id | Rule | In one line |
|---|---|---|
| L1 | One main idea in each sentence, with everything that belongs to it | Conditions, exceptions, reasons, and leads stay with their clause; split different keywords, conditions, or actors, and chains, also inside cells. |
| L2 | Keep the logic visible | Use the connecting words that carry the reasoning; a subordinate clause is often the most precise form. |
| L3 | Economy | The fewest words that keep the meaning and the links; orientation is not waste; a rewrite that grows states why. |
| L4 | Verb forms that tell the truth about time | The tense that states the real time and status; plans with status words, history in the past, behavior in the present. |
| L5 | Structure that fits the content | Steps for sequences, lists or tables for parallel items, the condition before the command. |
| L6 | Register that fits the document | Procedures imperative, specifications regular, white papers argued, policies in their terms of law. |
| L7 | Write for readers with English as a second language and for translation | Standard words before rare ones when both are exact; no idioms, opaque phrasal verbs, or noun stacks of four or more words outside defined names. |

### M: Meaning protection (strict, for every rewrite)

| Id | Rule | In one line |
|---|---|---|
| M1 | Protected content stays identical | No code, identifier, placeholder, number, date, reference, keyword, quotation, defined term, link, or referenced structure is dropped, changed, or invented. |
| M2 | Drop nothing | Every statement, condition, exception, qualifier, and reference of the original is in the rewrite: in the same block at edit depth, in the same section above it. |
| M3 | Add nothing | No actor, cause, time order, restriction, obligation, permission, example, or value beyond the original and the owner's recorded facts other than corrections; the exceptions are orientation that adds no content and a fragment completed within its limits. |
| M4 | Keep the force and the status | Each statement keeps its kind (P4), and each keyword and lead its scope, also across a change of punctuation. |
| M5 | Do not resolve an ambiguity by a guess | Keep a wording as open as the original, and record an open question; only a source that states the fact settles it. |
| M6 | Do not rename | Keep the original's name at that place unless the owner-approved glossary maps it; otherwise record a term question. |
| M7 | An independent check | A reviewer who did not write the rewrite compares it with the original, where a change of meaning has a cost and from restructure depth up. |

### How the groups rank

- **P and M come first, and are strict.** Each P violation is a finding; what only the owner can fix becomes an open question. Only the owner can change what a text means: when a P fix would need a guess, M wins.
- **C comes before L.** Orientation is not waste, and a correct order matters more than a sentence shape. A C rule applies only as far as the depth permits; beyond that, it is a finding with a proposed order.
- **L rules need judgment.** Between two L rules, choose what a careful reader of this text type finds easier: the logic followed in one reading, each condition and exception with its statement, the fewest words. Never settle a conflict with a word count.

---

## The depth of a rewrite

The depth says what a rewrite can change. Each depth permits everything of the row above it; the full table is in [meaning protection](references/meaning-protection.md#the-m-rules-by-depth).

| Depth | The writer can also change | The writer cannot change |
|---|---|---|
| edit | Words and punctuation inside sentences; splitting and joining sentences; a chain inside a cell or item becomes sentences in the same cell, when no word is added | The order of sentences and paragraphs; no sentence is added |
| restructure | The order of sentences and paragraphs within a section; splitting and merging paragraphs; orientation sentences, frames, labels, and glosses from the document set; cell mode for a cell or item with more than one statement; a running list as a vertical list where the house rules permit | Headings and section numbers; numbered items; table rows and columns; identifiers; content does not move between sections; nothing is removed |
| cold-reader rewrite | An introduction, an overview, a glossary section; content moved between sections; sections reordered | Nothing of this row before the owner approves an outline |

At every depth: an order that carries meaning (steps, precedence, chronology, numbered requirements) is not reordered, also inside a cell, and when in doubt, record a question; each orientation sentence, frame, label, and gloss adds no content and is listed with its source, while a connecting word stays under M3; each reorder is read for an implied time order, cause, or referent of a pronoun or a definite noun phrase (M3, P3).

---

## Text types

Precision, register, and the default order of information differ by text type.

| Type | Precision there | Register |
|---|---|---|
| Procedure, runbook | One action in each step, condition first, result after, warning before | Imperative, short |
| Specification | One requirement in each sentence, with keyword, subject, condition | Exact, regular |
| Reference, architecture | Behavior, actors, data and its component, what is not covered | Descriptive, present |
| White paper, proposal | Claim, evidence, limit; facts apart from plans and opinion | Argued, connected |
| Policy, contract, regulation | Terms of law and "shall" as used, conditions, exceptions, who decides, remedies | Formal |
| Roadmap, status, changelog, decision record | Status words, absolute dates, past and plan apart | Compact; cells can be fragments |
| Incident report, postmortem | Absolute times, known apart from assumed, causes with evidence, owned and dated actions | Factual, blameless |
| README, guide | What it is, prerequisites, exact commands, honest status | Direct |
| API and interface | Types, defaults, units, limits, errors | Regular reference form |
| Test, acceptance, verification | Environment, steps, expected result, pass and fail criteria | Imperative steps, exact results |
| User-interface text and messages | One fixed wording for each message, the user's next action, protected placeholders | Short, consistent |

Each type has a default order of information for C3 (a white paper section: claim, why it matters, evidence, limit); the [text types](references/text-types.md) file gives the orders, the defects, and examples.

---

## Workflows

Each workflow starts with the [discourse pass](references/coherence-rules.md#the-discourse-pass) and then runs the sentence pass; the [review checklist](references/review-checklist.md) follows the same order.

### 1. Write new text

1. **Collect the facts,** and ask for each fact that the text cannot be written without.
2. **State the reader and the prerequisites,** and fix the names from the glossary; add each new name with its definition as a candidate.
3. **Run the discourse pass:** the point of each section and paragraph in one line, in an order that introduces each thing before its use (C1 to C6).
4. **Draft** in that order, in the structure and register of the text type (L5, L6).
5. **Check P, then L,** with the checklist and `lint.py`.
6. **Deliver** the text, glossary additions and term questions, open questions, and the status line.

### 2. Rewrite existing text

1. **Confirm the depth, the reader, and the prerequisites.** Without an owner's choice, use edit and say so.
2. **Read the whole original** before you change a block, and note the text type of each part.
3. **List the terms and the protected content:** glossary mappings, keyword convention, leads and their scope, and each order that carries meaning.
4. **Run the discourse pass:** the point of each section and paragraph in one line; each thing used before its introduction, each dependence on later text, each interleaved thread. At cold-reader depth, get the owner's approval of an outline first.
5. **Act on the C findings as the depth permits.** At edit depth, record them with a proposed order. Above it, reorder, frame, and add orientation within the [limits of the depth](#the-depth-of-a-rewrite), list each addition with its source, and record each order change in the paragraph map.
6. **Run the sentence pass block by block under M1 to M6:** P, then L. A sentence with no finding stays as it is. From restructure depth up, take each cell or item with more than one statement through [cell mode](references/coherence-rules.md#cell-mode). Before an open question goes to the owner, look for its answer in the owner's sources; record each answer as an [owner's fact](references/meaning-protection.md#the-owners-facts), and run the affected blocks again with the facts.
7. **Compare the rewrite with the original,** by block at edit depth and by section above it: added words ([trap list](references/near-synonym-traps.md#words-that-a-rewrite-adds)), what each reorder implies, and statements outside the scope of their keyword or lead.
8. **Check protected content** with `integrity.py` and the `--expected` file, and run `sweep.py` on the document; without the scripts, check by hand and say so.
9. **Check the length** (L3) with `metrics.py --compare` against the length signal in the diagnostics.
10. **Get the [independent check](references/meaning-protection.md#the-independent-check-block-by-block) (M7)** from restructure depth up, and wherever a change of meaning has a cost; without a second reviewer, the status line says so.
11. **Run the [cold-read check](references/coherence-rules.md#the-cold-read-check)** from restructure depth up, correct each mismatch with the paragraph map, and get each correction read again.
12. **Deliver** (see output formats).

### 3. Review without rewriting

1. **Identify** the text type, the reader, the prerequisites, the glossary, and the house rules.
2. **Run the discourse pass,** and record each C finding with a proposed order.
3. **Check each block against the P rules and then the L rules.**
4. **Record every finding;** where the fix needs a fact that only the owner has, record an open question.
5. **Deliver** (see output formats). Rewrite in full only on request.

### 4. Large document set

Two or more writers rewrite the set under a coordinator, who assigns the chunks. Keep the order: no text changes after its last independent reading. [Meaning protection](references/meaning-protection.md#workflow-for-a-large-document-set) gives the reason and the script for each step.

1. Build the glossary from the documents' own defined terms; the owner approves it and chooses the depth, the reader, and the prerequisites.
2. Find the house rules that the set already has, and treat them as protected.
3. Run a pilot on two documents of different text types, after a baseline with `metrics.py`.
4. Split large documents only at structure boundaries (`chunk.py`).
5. Give each writer the context of the neighboring chunks for cross-references.
6. Rewrite each chunk: discourse pass, then sentence pass, at the chosen depth.
7. Check each chunk mechanically for protected content (`integrity.py`).
8. Sweep the whole set for near-synonym traps and added words, and correct the entries (`sweep.py`).
9. Check each chunk side by side, by a reviewer who did not write it (`sidebyside.py`).
10. Run the cold-read check, from restructure depth up.
11. Settle the open questions with the owner's facts, from the owner's sources first, and apply them across all chunks.
12. Get each change made after the independent check read again by a reviewer.
13. Rebuild the documents (`merge.py`) and run `integrity.py` on each one.
14. Measure before and after, length ratio first (`metrics.py --compare`).
15. Report what was checked and what was not.

---

## Diagnostics, not limits

These signals say where to look; none is an error by itself. Decide under the rules, and record a finding only when a rule is broken.

- A sentence over about 35 words, or with three or more semicolons or "and"-joined clauses.
- A paragraph, list item, or table cell much longer than its neighbors; for text made of cells, read cell lengths and segments, not sentence statistics.
- In cell mode: a sentence over about 30 words inside a cell, read after the groups that M4 keeps together are set aside; a cell more than about 15% longer than its original (repeated leads and subjects, and glosses, are the legitimate causes: state which); a lead repeated three or more times in one cell; a cell that was only re-punctuated (the same order, no lead moved, sentences that start with a verb or a code span and have no subject).
- A rewrite more than about 10% longer than its original, without the added orientation (state the cause), or more than about 25% shorter (check M2). Do not pad or cut text to move the ratio.
- A mean sentence length under about 12 words in descriptive prose (over-splitting) or over about 28 (chains).
- A pronoun, "this", or "that" at the start of a sentence; a sentence that shares no term, pronoun, or connecting word with the one before it (C5).
- An abbreviation or a term used before its definition; a reference to a later section (C2).
- Lowercase "may", "should", "will", or "must" beside requirement keywords; "several", "some", "soon", "large", "as appropriate", "etc.".
- Two names with the same head noun ("signing key", "signature key"); a noun stack of four or more words.
- In a rewrite: more "then", "thus", "only", "must", "can", or "always" than in the original.

A readability score measures length, not clarity; never report it as evidence. `lint.py` and `metrics.py` list most of these signals; read for head-noun pairs, noun stacks, and long cells yourself.

---

## Failure patterns

Each failure seen in practice, with the rules that prevent it:

- **Over-splitting:** a condition, an exception, or a keyword's scope ends up in another sentence (L1, M2, M4).
- **The rewrite that is a third longer** (L3).
- **The easier near-synonym:** "due" as "must", "covers" as "includes" (P6, M4).
- **The invented actor** for a passive (P2, M3).
- **The added "then", "thus", "only", "must", or "can"** (M3).
- **The plan written as a fact** (P4, P8, L4).
- **The keyword that lost its scope** in a split (P4, M4).
- **The split that left a statement outside its lead,** or cut a closing reference from a statement it supports (L1, M4).
- **The lead repeated at every sentence** of a cell, where a group or a moved lead reads better (M4, L3).
- **One name for two things, or two names for one thing** (P1, M6).
- **The resolved ambiguity:** one reading picked, nothing recorded, or taken from a pattern that does not state the fact (M5).
- **The correction applied by the rewrite:** an out-of-date statement updated by the writer instead of listed for the owner (M3).
- **The paragraph that is a collection of sentences** (C1, C3, C5).
- **The term used before it is introduced** (C2).
- **The point at the end** (C1).
- **The orientation sentence that adds a claim** (C1, M3).
- **The reorder that implies a cause** or a time order that the original does not state (C3, M3).
- **The chain left unread because "the structure is protected"** (L1, C6).
- **The telegraphic cell turned into six sentences** (P7, L3, L5).
- **The dense cell left unchanged because one boundary of scope is uncertain;** keep that group as worded with an open question, and segment the rest (C6, M4, M5).
- **The cell that was only re-punctuated,** with no order and no subjects (C6, L1).
- **The frame that counts segments, not things** (C6, M3).
- **The completed fragment** that turns a plan into a fact or takes a subject that the cell does not make the only candidate (P7, M3).
- **The table lead-in that repeats the header row** (C1, L3).
- **Every document made to sound like a procedure** (L2, L6).
- **The readability score used as proof.**
- **The renamed defined term** (P1, M1, M6).
- **Hedges and intensifiers** without a number (P6).
- **A value invented to fill a gap:** "several" becomes "three" (P5, M3).
- **A check by the writer of the rewrite** (M7).
- **The checklist line or the tool that becomes a rule:** a count or a check written as an order drives the wording (the split made because a list said "split", the keyword left out because a tool counted it).

---

## Output formats

**Rewrite.** Deliver, in this order:

1. The rewritten text, complete.
2. The depth, and from restructure depth up, the paragraph map and the list of added orientation sentences, frames, labels, and glosses, each with its source.
3. The findings table (below): every critical and major finding, every change from an owner's fact, and every finding that became an open question (one row with the question's number; the detail is only in the question). Minor findings are counted by rule, with at most ten representative rows.
4. Glossary additions and term questions.
5. Open questions for the owner (below); the facts file, when facts were applied; and the corrections for the owner.
6. The length line: "Length: original N words, rewrite M words, ratio R"; from restructure depth up, also the ratio without the added orientation, which the growth signal uses; in cell mode, also the words that repeated leads and subjects add, apart from the orientation words.
7. The status line.

**Review.** Deliver a summary (text type, reader, findings by group and severity), the findings table with every finding and "Proposed text or resolution" as its last column, the open questions, and the status line.

**Findings table.**

| # | Rule | Severity | Original | Problem | Rewrite or resolution |
|---|---|---|---|---|---|
| 1 | P5 | major | "Retry the upload a few times." | No number of attempts | Kept; open question 2 |

**Severity.** These definitions apply to every finding, including the changes of meaning that the independent check reports.

| Severity | Meaning |
|---|---|
| critical | The change or the defect alters whether an action is required, forbidden, or permitted, who acts, a value, a security property, or a right. A dropped or added condition or exception that changes one of these is critical, and so is an added wrong figure that a reader acts on. |
| major | A bound that is not stated; a term or a status that is not defined or is used in two senses; a factual claim without support; a qualifier lost or added that does not change what a reader must do; a wrong count in a frame that no reader acts on. |
| minor | A legibility defect, redundant wording, or a connecting word that does not alter what a careful reader does. |

For a defect of the original, grade an ambiguity by the worst reading that the text permits. A contradiction between two statements about an actor, a value, an obligation, or a status is critical.

An L or C finding is minor unless it gives a sentence two readings; then record it under the P rule it breaks.

**Open questions.** Number them, critical first, each with its severity and its kind, in the template of its kind:

- Ambiguity: the location; the original, quoted; the readings, each as a full sentence; what depends on the answer; the wording for each reading, ready to apply.
- Missing fact: the location; the original, quoted; the fact that is needed and what depends on it; the wording with a marked placeholder.

**Status line.** Close every delivery with one short line: the depth, what was checked and how, what was not, and that the text is AI-assisted, with no claim of compliance. Example:

> Status: restructure depth; checked by the writer against Precise Technical English P, C, L, and M1 to M6; protected content compared with `integrity.py` (pass); independent check (M7) and cold-read check not yet done. AI-assisted text: a person who knows the subject must review it before use.

---

## If required data is unavailable

When an input from outside the skill is missing or cannot be checked, apply the rule in [required inputs](#required-inputs) and state the gap: the input, what you could confirm, and the parts of the work it affects. A vague word with no known value stays as an open question, never a plausible number; with no glossary, the names used are candidates; without the scripts, say which checks were done by hand. Work that states its gap is a full answer.

---

## Reference files and scripts

The reference files hold the full rules, the examples, and the checks; the scripts support the large document set workflow.

- [`precision-rules.md`](references/precision-rules.md), [`coherence-rules.md`](references/coherence-rules.md), [`legibility-rules.md`](references/legibility-rules.md): the P, C, and L rules in full, with examples; the coherence file also has cell mode, the discourse pass, the paragraph map, and the cold-read check.
- [`meaning-protection.md`](references/meaning-protection.md): the M rules by depth, M1 to M7, open questions, the owner's facts, the independent check, and the large document set workflow. Read it before every rewrite.
- [`near-synonym-traps.md`](references/near-synonym-traps.md): the trap list and the words that a rewrite adds.
- [`text-types.md`](references/text-types.md): the order of information, typical defects, and an example for each text type.
- [`review-checklist.md`](references/review-checklist.md): every check of every rule. Run it before every delivery.
- [`example-rewrite.md`](references/example-rewrite.md): six passages: two at edit depth, two at edit depth and at restructure depth, two cells in cell mode, and a second pass with the owner's facts.

[`scripts/README.md`](scripts/README.md) gives the usage of each script and what it proves. The scripts find candidates and prove that protected content is unchanged; they do not judge meaning.

- `integrity.py`: protected items dropped or invented (failure), fewer (warning), or repeated (information); `--expected` for authorized differences, `--names` for names in prose; length warnings for a document over 1.10 or under 0.75 times its original, and a section over 1.25 or under 0.75 times.
- `sweep.py` (`traps.tsv`, `--with-logic`, project rules): worklists of traps and added words, read on the changed sentences.
- `sidebyside.py`: numbered pairs with a word-level difference, for the independent check.
- `metrics.py`: sentence and cell lengths, a cohesion figure, readability, diagnostics; `--compare` starts with the length ratio.
- `lint.py`: candidates in one file, including terms used before their definition, forward references, and unlinked sentences; `--glossary`, `--known`.
- `chunk.py` and `merge.py`: split at structure boundaries, and rebuild.
