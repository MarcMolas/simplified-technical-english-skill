# Review checklist

The review pass for text written, rewritten, or reviewed with Precise Technical English, and the only place where the checks of the rules are listed. Run it in order before every delivery. The rules are in [precision rules](precision-rules.md), [coherence rules](coherence-rules.md), [legibility rules](legibility-rules.md), and [meaning protection](meaning-protection.md); each rule there points to its part of this list. The sections follow the order of the work: setup, coherence (the discourse pass), precision and legibility (the sentence pass), meaning protection, the cold-read check, diagnostics, and delivery.

A checked box means that the item was checked, not that the text has no problem: each problem that the pass finds becomes a finding or an open question. Each line states a result to verify. A line never requires a change that its rule makes conditional: where a rule asks for judgment, the line asks whether the place was read and decided.

---

## 1. Setup

- [ ] The text type of each document, or of each part of a mixed document, is known ([text types](text-types.md))
- [ ] The reader is known: field, role, and whether English is their second language
- [ ] The prerequisites are stated by the owner, or assumed and stated as assumed
- [ ] For a rewrite: the depth is known (edit, restructure, or cold-reader rewrite), chosen by the owner or set to edit with a note that the owner did not choose; for a cold-reader rewrite, the owner approved the outline before the sections changed
- [ ] The glossary is at hand, or its absence is stated and the names used are listed as candidates
- [ ] The house rules are at hand: style guide, status words, spelling directive, requirement keyword convention, fixed sentences. With no spelling directive, American spelling is used and the delivery says so
- [ ] For new text: each fact that the text cannot be written without was asked for before drafting, or is an open question
- [ ] For a rewrite: the whole original was read before the first block changed, and the protected content is listed
- [ ] For a rewrite: it is known whether a change of meaning has a cost: normative, contractual, safety, or regulatory text, or claims made to investors or customers (M7)
- [ ] The facts file (the owner's recorded facts and answers) and the `--expected` file of authorized differences are at hand, or their absence is stated; where the owner gives access to primary sources (decision records, cited specifications, code, changelog, version history), the access is known

## 2. Coherence

### Discourse pass

- [ ] The point of each section and each paragraph was written in one line; each block whose point could not be stated in one line is a C3 finding
- [ ] The order of the points was read for things used before they are introduced, dependences on later text, and interleaved threads

### C1 Announce, then explain

- [ ] Each document, section, and paragraph opens with its subject and its point, or, where the depth does not permit an opening, a finding proposes one
- [ ] Each table and each long list whose heading and header row do not already say what its rows or items are has a lead-in that says it, or a finding proposes one; no lead-in repeats the column headers
- [ ] Each opening promises only what its block delivers

### C2 Introduce before use

- [ ] Each term, actor, abbreviation, component, and concept is introduced at or before its first use, or is a stated prerequisite, or is a finding
- [ ] Each forward reference is marked as one, and the reader can go on without following it
- [ ] No sentence depends on something that the text says only later, or a finding records it

### C3 One thread, in an order the reader can follow

- [ ] Each paragraph has one topic, and its sentences follow one order principle that fits the content
- [ ] No two threads are interleaved, or a finding proposes an order
- [ ] The sections follow the order that a new reader needs, or a finding proposes one (sections move only in a cold-reader rewrite)
- [ ] No order that carries meaning (steps, precedence, chronology, numbered requirements) was changed

### C4 From the known to the new

- [ ] Each sentence that opens with something the reader does not yet know was read; it starts from the known where a change inside the sentence permits, or it is a finding

### C5 Link each sentence to what came before

- [ ] Each sentence has a visible link to the one before it: a repeated key term, a pronoun with one referent, or a connecting word that states a true relation
- [ ] Each sentence with no link was linked, moved within what the depth permits, given its own paragraph, or recorded; none was deleted

### C6 Frame lists, sequences, and dense items

- [ ] Each enumeration is announced with its count or its organizing idea, its items are parallel, and it is closed before a new thread starts, or a finding proposes the frame
- [ ] Each count in a frame passes the test of C6: the original states the count, or each counted item is one thing of the class that the frame names and the grouping is not an open question; otherwise the frame has no count
- [ ] Each long table cell or list item was read; at edit depth its chain became sentences in the same cell, or a finding records it
- [ ] At restructure depth and above, each cell or item with more than one statement went through cell mode, unless it is a data cell or a cell whose exact text other documents cite: one statement in each sentence with its subject, the cell still one cell on one line, the fixed order of its kind, and each order that carries meaning kept
- [ ] Each subject repeated after a split is the original's own noun from the same cell, never a synonym
- [ ] Each list of parallel noun phrases under one lead stayed a list
- [ ] Each label made from a statement's own verb ("Specified:") governs exactly what the verb governed
- [ ] Each gloss inside a cell is at the term's first use in the cell, short, in the words of its source, and brings in no term that is not defined; each longer gloss is a proposed glossary entry instead
- [ ] No cell was left unchanged because one boundary of a lead's scope has two readings: that group stays as worded with an open question, and the rest of the cell is segmented

## 3. Precision

### P1 One name for one thing

- [ ] The names of parties, components, states, and actions were listed; each thing has one name, the glossary name, used the same way everywhere
- [ ] Each name that is not in the glossary is a new term (added as a candidate) or a variant (replaced by the glossary name; in a rewrite, only as M6 permits)
- [ ] Each pair of names with the same head noun ("signing key" and "signature key", "audit log" and "audit trail") was read: it is one thing, or each name has a definition
- [ ] No name is used for two things
- [ ] Defined terms, status words, parameter names, and identifiers are not paraphrased and have the same spelling and capitalization every time
- [ ] No name from the glossary's "do not use" column appears in new text
- [ ] In a rewrite, each word of the house rules that the original uses in another sense was kept and recorded as a term question
- [ ] Each record of an earlier date (a history row, a changelog entry, a quotation) keeps the names of its date
- [ ] Each rename under the glossary rests on a row that gives both names and whose context applies to the sentence; each other case is a term question

### P2 Name the actor

- [ ] Each passive in a statement whose actor matters, starting with requirement text, was read; where the actor is known, the sentence is active
- [ ] Each passive whose actor is unknown is an open question in requirement text, and stays in a description
- [ ] Each actor hidden in a noun ("validation occurs", "approval is required") was read, and the text names the actor where the actor matters
- [ ] No actor was invented to avoid a passive

### P3 One referent

- [ ] For each pronoun and demonstrative, the nouns of the same and the previous sentence that agree with it in number were listed, and there is exactly one candidate
- [ ] Each "which" after a comma refers to one thing: the last noun or the whole clause
- [ ] Each apposition describes one noun
- [ ] Each "the former", "the latter", and "respectively" matches the count and the order of its items
- [ ] In a rewrite, each pronoun with two candidates was decided in three steps: the candidates listed; one candidate permitted by the facts of the text gives a repeated noun; two candidates on which a reader would act differently give an unchanged wording and an open question (M5); none was chosen by likelihood

### P4 Exact force

- [ ] Each statement shows its kind: obligation, prohibition, permission, recommendation, possibility, fact, plan, schedule, assumption, or claim
- [ ] Each requirement keyword has a subject and an object, and its scope over "and" and "or" has one reading
- [ ] The keywords follow the document's convention: uppercase if the document adopts RFC 8174, and no keyword that the convention does not define ("SHALL NEVER" is not an RFC 2119 keyword)
- [ ] Each lowercase "may" is a permission or a possibility, and the text shows which; each lowercase "should" is a recommendation; each lowercase "must" has the force that the document means
- [ ] In a specification, no "will" states an obligation; in other prose, each "will" states a decided event, a fixed date, or the certain result of a stated condition
- [ ] In a contract, a standard, or a binding policy, "shall", "must", and "will" are as the document uses them
- [ ] Each statement in the present tense is true now, or is specified behavior in a specification
- [ ] No plan, target, or condition that is still to be met is written as a present fact; no schedule is written as an obligation
- [ ] Each status uses a status word of the set

### P5 Exact quantity and logic

- [ ] Each number has a unit, and each unit is unambiguous (MB or MiB, s or ms)
- [ ] Each bound says whether it is included
- [ ] What each "only", "not", "all", "each", "any", and "no" governs has one reading
- [ ] Each "or" whose reading matters shows whether it is inclusive or exclusive
- [ ] Each condition ("if", "when", "unless", "except") is attached to one statement, and the reader can tell which
- [ ] Each vague quantifier or degree word ("several", "some", "soon", "adequate", "large", "as appropriate") was read: where a value exists, the value is used; where no value is known, it is an open question

### P6 The exact word

- [ ] Each word that replaced an earlier word was looked up in the [trap list](near-synonym-traps.md)
- [ ] No key word has two live senses in the document
- [ ] No idiom, metaphor, or slang ("heavy lift", "low-hanging fruit", "out of the box", "under the hood")
- [ ] No intensifier: "very", "really", "highly", "extremely", "truly", and "significantly" or "dramatically" without a number
- [ ] No empty hedge ("basically", "essentially", "somewhat", "fairly", "arguably"); a hedge that states a real limit stays
- [ ] Each abbreviation that is specific to the project or the field, or that has two meanings, is expanded at its first use; standard identifiers that the reader knows (HTTP, TLS, JSON, API, URL, UTC, SQL) are not expanded; an abbreviation that is a glossary name keeps its glossary form
- [ ] In a rewrite, each expansion comes from the original, the glossary, or the owner, and each unknown abbreviation with no expansion is a term question (M3)

### P7 Complete statements

- [ ] Each sentence of prose has a subject, a verb, and its articles
- [ ] Each fragment in a cell or a list item, each labelled fragment, and each verbless line used for emphasis has one reading
- [ ] Each comparative ("faster", "more secure", "lower") names what it is compared with, and the measure
- [ ] The items of each list have the same grammatical form, and each item completes the lead-in

### P8 State what is known

- [ ] Fact, requirement, assumption, and opinion are kept apart
- [ ] Each figure of performance, capacity, reliability, cost, or market size is measured (when, how, on what), estimated (by whom, on what basis), or a target; constants, ports, status codes, limits, and timeouts that the text defines are definitions and need no source
- [ ] Each strong claim ("eliminates", "guarantees", "always", "never", "secure") has its evidence in the text, or is marked as a claim, narrowed to what the evidence supports, or an open question
- [ ] Each assumption is stated as an assumption, with what happens if it fails when the text knows that
- [ ] Each opinion or recommendation names who holds it and why
- [ ] Each plan has a status and, where the set gives dates, a date

## 4. Legibility

### L1 One main idea in each sentence, with everything that belongs to it

- [ ] Each long sentence, and each sentence with three or more clauses joined by semicolons or "and", was read and decided
- [ ] Where a sentence was split, each new sentence keeps its condition, exception, and reason, and a subject or a keyword is repeated only where the split needs it
- [ ] One subject with two or three short verbs that share the same force and the same condition stays in one sentence
- [ ] Verbs with different requirement keywords or different conditions, and independent clauses with different actors, are in separate sentences; three or more parallel conditions or actions are a list (L5)
- [ ] No split cut a value from its condition, a rule from its exception, or a keyword or a lead from its scope
- [ ] Each chain inside a table cell or a list item was read; its protected structure was not a reason to leave it unread

### L2 Keep the logic visible

- [ ] Each pair of adjacent sentences was read; where the reader needs a relation (cause, condition, contrast, time, purpose), a connecting word states it
- [ ] Each connecting word states a true relation: "then" a time order, "thus" and "so" a result, "because" a cause
- [ ] In a rewrite, each connecting word that the original does not have was checked against the [table of added words](near-synonym-traps.md#words-that-a-rewrite-adds)

### L3 Economy

- [ ] No phrase carries nothing: "it should be noted that", "in order to" (for "to"), "the fact that", "due to the fact that" (for "because"), "is able to" (for "can"), "in the event that" (for "if")
- [ ] Each run of three or more sentences that open with the same subject was read for over-splitting
- [ ] Each chain of two or more "of" phrases was read; where a possessive or a compound of three words or fewer says the same, it is used
- [ ] Possessives, and pronouns that meet P3, are used where they are exact

### L4 Verb forms that tell the truth about time

- [ ] Each verb form states the real time and status of its statement
- [ ] Each plan uses a status word of the set ("is planned", "is scheduled", "is expected"), with a date where the set gives one
- [ ] Each participle and "-ing" clause has its subject in the main clause; no dangling modifier
- [ ] Each noun made from a verb ("validation", "decision", "implementation") was read, and it is a verb where the verb loses no meaning

### L5 Structure that fits the content

- [ ] Each sequence of actions is a numbered list, in the order the reader does them
- [ ] Parallel items, conditions, and cases that a sentence cannot carry in one reading are lists or tables
- [ ] Each list item or cell much longer than its neighbors was read: it is one item, or it was split, or it moved out of the list where the depth permits
- [ ] Each new list or table in a rewrite is at restructure depth or above and is permitted by the house rules
- [ ] In instructions, each condition comes before its command

### L6 Register that fits the document

- [ ] The register of each document or part fits its text type
- [ ] A white paper has claims, evidence, and limits, connected by reasoning words
- [ ] A procedure has one action in each step
- [ ] A policy keeps its defined terms and its terms of law

### L7 Write for readers with English as a second language and for translation

- [ ] No idiom, slang, or culture-bound reference (sports, local institutions, humor)
- [ ] Each phrasal verb is a standard technical term ("roll back", "log in") or was replaced by a one-word verb with the same meaning ("start" for "spin up")
- [ ] No noun stack of four or more words, except a defined term, a product name, or an interface label, which stays as it is
- [ ] Each rare word was read; where a standard word is equally exact, the standard word is used; exact technical terms are kept
- [ ] No Latin abbreviation where an English phrase is as short ("for example" for "e.g.", "that is" for "i.e.")

## 5. Meaning protection, for a rewrite

### The depth of the rewrite

- [ ] Each change is within what the chosen depth permits
- [ ] Each orientation sentence, frame, label, and gloss is listed in the delivery with its source, and adds no fact, claim, value, condition, actor, or cause
- [ ] Each reorder was read for what it implies: no new time order or cause, and each pronoun and definite noun phrase ("the release") still points to its noun
- [ ] No heading, section number, numbered item, table row or column, or identifier changed below cold-reader depth

### M1 Protected content stays identical

- [ ] `integrity.py` passed with the `--expected` file, or the comparison was done by hand and the delivery says so
- [ ] Without the script: each code span, placeholder, number, date, reference, keyword, and link of the original is in the rewrite, none is invented, and the headings and the shapes of tables and lists are the same
- [ ] The project's reference tokens were given to `integrity.py` with `--ref-pattern`, and placeholders outside code spans were compared by hand
- [ ] Each warning for fewer occurrences of an item was read, and no statement was dropped
- [ ] Where a split needed it, the new sentence repeats the requirement keyword, the lead, the defined term, the identifier, or the inline code span

### M2 Drop nothing

- [ ] For each block, the statements, conditions ("if", "when", "unless", "except", "provided that"), qualifiers ("only", "at least", "at most", "up to", "where", "if any"), examples, and references of the original were listed and found in the rewrite
- [ ] Each block was compared with its original after the rewrite; from restructure depth up, each section was compared with its original section, and each statement of the original is in the same section
- [ ] After each split, each condition is still attached to the statement it governed
- [ ] A rewrite more than about 25% shorter than its original was checked block by block

### M3 Add nothing

- [ ] Each connecting word, modal word, and quantifier in the rewrite states a relation that the original or a recorded owner decision states, in any words ([table of added words](near-synonym-traps.md#words-that-a-rewrite-adds))
- [ ] Each actor in the rewrite is named at that place in the original
- [ ] Each article, grammatical number, and place of a negation is the same as in the original
- [ ] No example or value appears that neither the original nor a recorded owner decision states
- [ ] No connecting word states a relation that a chain of clauses in the original left unstated
- [ ] Each completed fragment was left without its subject by a split, uses only words of the same cell or of a reading fact, takes as its subject the antecedent's own noun or a row name that the header or the cell makes the only candidate, has a verb only where the lead, the column header, or the same sentence fixes the tense and the status, turns no decision, plan, or target into a fact, and adds no place, time, cause, or scope; each other fragment with one reading stayed a fragment
- [ ] Where `sweep.py` ran, each of its entries was checked

### M4 Keep the force and the status

- [ ] Each statement has the same kind in the original and in the rewrite
- [ ] Each requirement keyword governs the same verbs and objects as in the original, and each lead governs the same statements; no statement entered the scope of a lead that did not govern it
- [ ] Each split inside the scope of a lead uses one of the three forms of M4; form 3 is used only where the next lead or the end of the cell or item closes the group, and the delivery says which
- [ ] Each form was chosen in the order of preference of M4, and each lead repeated three or more times in one cell was read for a regrouping
- [ ] Each colon was read: a colon after a complete sentence that only explains it governs nothing after its sentence
- [ ] Each element that governs its group from the end (a closing reference, a trailing status, a trailing scope phrase) is still with every statement that it supports and with no other: the group stayed in one sentence, the element moved to the front in the same words, or it was repeated where the original shows that it supports each statement; where its scope is uncertain, it is an open question
- [ ] Each change of punctuation after a lead (a semicolon to a full stop, a comma to a semicolon) was read as a split
- [ ] Each inner group of a nested lead is still under the outer lead and under its own inner lead only; where the inner lead replaces the outer status, the two statuses do not stand side by side in a new sentence
- [ ] No split crosses a boundary of a lead's scope that has two readings, and each such boundary is an open question
- [ ] Each status word is the same as in the original
- [ ] In a contract, a standard, or a binding policy, "shall", "must", and "will" are as the document uses them

### M5 Do not resolve an ambiguity by a guess

- [ ] Each finding whose fix needs a fact that the original does not give is kept as worded and is an open question
- [ ] Each ambiguity of the original is as open as it was, or an owner's fact settles it
- [ ] Each reading taken from a source rests on a source that states the fact, recorded as an owner's fact; none rests on a pattern or a convention

### The owner's facts

- [ ] Before the open questions went to the owner, the owner's primary sources were searched where the owner gave access
- [ ] Each fact in the facts file has its number, the question it answers, its unit, its kind (reading, term, or correction), the fact, and its source (path and quote, or the owner's answer with its date)
- [ ] Each change that applies a fact, or another recorded decision of the owner, cites it in the finding; each change from a fact settles only the point that the fact names, and does what the fact says and no more
- [ ] No correction was applied; each correction is listed for the owner
- [ ] Each protected item that a fact brings into the text is in the `--expected` file under the fact's number
- [ ] Each block that a fact affects was rewritten again with the facts and read again under the independent check

### M6 Do not rename

- [ ] Each name is the name that the original uses at that place, or the owner-approved glossary maps it, and the rename is in the `--expected` file
- [ ] Each pair of names that seems to mean one thing, and each mapping that is only a candidate, is a term question

### M7 An independent check

- [ ] Text where a change of meaning has a cost, and every text rewritten at restructure depth or above, had the independent check by a reviewer who did not write the rewrite, or the status line says that it is still needed
- [ ] Each change made after the independent check was read again by a reviewer who did not make it

## 6. Cold-read check

Required from restructure depth up, and recommended for any text for new readers.

- [ ] A reviewer who had not seen the document, its subject, or the paragraph map read each section once, in order, with only the stated prerequisites, and wrote the subject, the point, the terms not introduced, and the places to stop or reread
- [ ] The answers were compared with the paragraph map, and each mismatch is a C finding that was corrected in the text
- [ ] Each correction after the cold read was read again by a reviewer who did not make it

## 7. Diagnostics

The signals are listed in [SKILL.md](../SKILL.md#diagnostics-not-limits). Look at each one, decide under the rules, and record a finding only when a rule is broken.

- [ ] Each signal of the list was read, with `lint.py` and `metrics.py` where they ran and by hand for the rest
- [ ] For text made of table cells, the length of the cells and their segments were read; sentence statistics were not used to describe cells
- [ ] For each cell in cell mode, the cell signals were read: a sentence over about 30 words (after the groups that M4 keeps together are set aside), a cell more than about 15% longer than its original, a lead repeated three or more times, and a cell that was only re-punctuated; each signal that stays has its stated cause
- [ ] For a rewrite, the length ratio was computed (`metrics.py --compare`, or by hand); growth of more than about 10% (without the added orientation sentences, frames, labels, and glosses) has its stated cause; a cut of more than about 25% had the block-by-block check of M2; no text was padded or cut to move the ratio
- [ ] No readability score is reported as evidence of clarity
- [ ] No count of a script and no line of this checklist drove a change by itself: each change has a rule behind it

## 8. Delivery

- [ ] The text is complete, with no "unchanged" markers and no skipped blocks
- [ ] For a rewrite, the findings table has every critical and major finding, every change that applies an owner's fact or answer, and every finding that became an open question; minor findings are counted by rule, with at most ten representative rows. For a review, the table has every finding
- [ ] Each row has the rule, the severity, the original, the problem, and the rewrite or resolution (in a review: the proposed text or resolution); a finding that became an open question is one row with the number of the question, and its detail is only in the question
- [ ] The glossary additions and the term questions are listed together
- [ ] The open questions are numbered, critical first, each with its severity and its kind, in the template of its kind
- [ ] Where facts were applied, the facts file and the corrections for the owner are delivered
- [ ] For a rewrite: the length line gives the original words, the rewritten words, and the ratio; from restructure depth up, also the ratio without the added orientation sentences, frames, labels, and glosses; with the cause when the rewrite is more than about 10% longer by that figure; in cell mode, also the words that repeated leads and subjects add, apart from the orientation words
- [ ] From restructure depth up: the paragraph map and the list of added orientation sentences, frames, labels, and glosses with their sources are delivered
- [ ] Each gap in the inputs is stated: what was missing and what it affects
- [ ] The status line states the depth and says what was checked and how, what was not checked, and that the text is AI-assisted and must be reviewed by a person who knows the subject before use
- [ ] Nothing in the delivery claims compliance with any standard
