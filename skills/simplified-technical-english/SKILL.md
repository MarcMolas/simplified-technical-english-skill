---
name: simplified-technical-english
description: "Write and review technical text in ASD-STE100 Simplified Technical English (STE): controlled vocabulary, one meaning per word, short active sentences, and a findings table that cites the rule each problem breaks. Use this skill whenever the user wants to write, rewrite, simplify, or check a procedure, maintenance task, work instruction, user manual, safety warning, or technical description in STE or controlled English. Triggers on Simplified Technical English, STE, ASD-STE100, STE100, simplified English, controlled English, controlled language, STE check, STE review, STE rewrite, STE compliance, approved words, technical nouns, STE dictionary lookup, STE word list, write this in STE, make this STE compliant. Also triggers when the user has a procedure or manual that readers with English as a second language must follow, or that machine translation must handle, even if they never say STE."
license: MIT
---

# Simplified Technical English

Write and review technical text to ASD-STE100 Simplified Technical English (STE): a controlled language with a fixed set of writing rules and a dictionary of approved words. The rules here follow Issue 9 (January 2025). Industry-agnostic: STE started in aerospace and now serves any field that writes procedures and technical descriptions.

**Status of this skill.** It is an unofficial aid. It is not endorsed by ASD or by the STE Maintenance Group (STEMG), and it is not a certified checker. "ASD-STE100" is a registered trademark of ASD. The standard is free of charge through the STEMG website, asd-ste100.org, and the user's own copy is the authority. This skill paraphrases the rules and carries no copy of the dictionary. When the user gives the path to their copy, the skill reads the dictionary pages it needs for each lookup and records decisions, never entries. Check for a newer issue before relying on the rule numbers or page numbers.

---

## When to use

- Writing a new procedure, work instruction, maintenance task, or technical description in STE
- Rewriting existing technical text into STE
- Reviewing text against STE and listing each problem with its rule number
- Writing warnings, cautions, and notes that meet the STE safety rules
- Preparing English source text for translation, or for readers with English as a second language
- Starting a project glossary of technical nouns and technical verbs for STE work

## When NOT to use

- Technical text in Spanish. This skill writes and reviews English text only.
- Marketing, website, or editorial copy. STE was made for technical documentation. It removes the persuasion that marketing copy needs.
- Defining how a brand sounds. That is brand voice work, not controlled language.
- Pre-publish checks on content that does not have to meet STE. That is a general editorial review.
- Deciding what to document, where it lives, and who maintains it. That is documentation planning, not writing.
- Translation workflow and locale planning. STE prepares the English source. It does not translate.
- A formal statement of compliance for a contract or an authority. That needs a trained person with the standard in hand.
- Replacing the human author or the review. The skill assists a person who writes; a person trained in STE reviews the text before use.
- Teaching English. STE assumes the writer already writes correct English.
- Page layout, typeface, numbering, units, or abbreviations. STE does not regulate them. The house style guide does.

---

## Required inputs

- **The text to review, or the facts for new text.** Steps, values, part names, tools, conditions, and risks. STE changes the wording, never the engineering.
- **The text type of each block.** Procedure, description, safety instruction, or note. The limits differ by type.
- **The reader and the subject field.** They decide which technical nouns and verbs are legitimate.
- **The user's copy of the standard.** The path to their own PDF. Optional, but strongly preferred: it is the only way to verify vocabulary. The skill never ships one. Without it, most words stay "not verified".
- **The project word list.** The file that records earlier lookups (table 1) and the project glossary of technical nouns and technical verbs (table 2). If none exists, start one. Propose glossary candidates and mark them as candidates.
- **The house style guide or publication specification.** STE works beside one. It is not a style guide on its own.
- **The spelling directive.** American English is the default.
- **The issue the project must meet.** Assume Issue 9 unless told otherwise, and say so.

If the facts for a step are missing (a torque value, a time, a limit), stop and ask. Do not invent a value to complete a sentence. Ask once for the copy of the standard. If the user has none, continue in the mode without a copy and say so.

---

## The framework: 3 word classes, 9 rule sections

The standard has two parts. Part 1 holds 53 writing rules in 9 sections, plus 8 general recommendations that are advice, not rules. Part 2 is the dictionary: 875 approved words, each with a listed part of speech and an approved meaning, and a selection of 1,274 non-approved words with their approved alternatives.

### The 3 word classes

Every word in STE text belongs to one of three classes (rule 1.1):

| Class | What it is | Where it is defined |
|---|---|---|
| Approved word | A general word from the dictionary, used only as its listed part of speech and with its listed meaning | The dictionary (Part 2) |
| Technical noun | A noun term for a specific thing in the subject field. It must fit one of 22 categories (parts, tools, materials, systems, units, roles, documents, and more) | The project glossary |
| Technical verb | A verb term for a specialized action. It must fit one of 4 categories (shop processes, computer actions, specialist actions of a subject field, legal actions) | The project glossary |

A word outside all three classes is not STE. Replace it, or rebuild the sentence. See [`references/word-choice-guide.md`](references/word-choice-guide.md).

### The limits

| Limit | Value | Rule |
|---|---|---|
| Words per sentence in a procedure, warning, or caution | 20 | 5.1 |
| Words per sentence in a description or a note | 25 | 6.3, 5.5 |
| Words in the lead-in of a vertical list, and in each item | Same limit as the text type | 8.4 |
| Sentences per paragraph in a description | 6 | 6.6 |
| Words in a multi-word noun | 3 | 2.1 |
| Instructions per sentence | 1, unless the actions occur at the same time | 5.2 |
| Topics per paragraph | 1 | 6.5 |

Counting has its own rules (8.4 to 8.7). A number with its unit is one word. A hyphenated word is one word. Text in parentheses is one word in its host sentence and a separate sentence for its own count. The colon before a vertical list ends the sentence, and each list item starts a new count. Step numbers are not counted.

### The 9 rule sections

| Section | Rules | What it controls |
|---|---|---|
| 1. Words | 1.1 to 1.14 | The 3 word classes, part of speech, one meaning per word, technical nouns and verbs, American spelling |
| 2. Multi-word nouns | 2.1, 2.2 | Noun stacks of 3 words at most; how to handle longer technical nouns |
| 3. Verbs | 3.1 to 3.7 | Permitted verb forms, the "-ing" form, active voice, action in the verb |
| 4. Sentences | 4.1 to 4.5 | Short clear sentences, no dropped words, vertical lists, connecting words, articles |
| 5. Procedural writing | 5.1 to 5.5 | 20-word limit, one instruction per sentence, imperative, condition first, notes |
| 6. Descriptive writing | 6.1 to 6.6 | 25-word limit, topic sentence, one topic and 6 sentences per paragraph |
| 7. Safety instructions | 7.1 to 7.3 | Risk level, clear command first, the risk explained |
| 8. Punctuation and word count | 8.1 to 8.7 | No semicolon, hyphens, parentheses, how words are counted |
| 9. Writing practices | 9.1 to 9.4 | Rebuild instead of swap, check meaning, no invented phrasal verbs, consistent wording |

Every rule, paraphrased, with an example pair: [`references/writing-rules-guide.md`](references/writing-rules-guide.md).

### The rules that catch most text

- **Verb forms (3.2).** Only the infinitive, the imperative, the simple present, the simple past, the simple future, and the past participle used as an adjective. No perfect tenses. No progressive tenses.
- **The "-ing" form (3.5).** Not as a verb form. Allowed in a technical noun, alone or as one of its words ("cooling fan"), plus the few "-ing" words the dictionary approves.
- **Active voice (3.6).** Always in procedures. In descriptions, the passive is acceptable when nobody knows who or what does the action.
- **Imperative steps (5.3).** "Close the drain valve." Not "The drain valve should be closed."
- **Condition first (5.4).** "When the tank is full, start the pump."
- **Notes carry information only (5.5).** An instruction, a limit, or a requirement inside a note moves into a step. The procedure must still work with every note removed.
- **Safety text (7.1 to 7.3).** Use a warning when people can be hurt or killed, and a caution when only objects can be damaged. Open with a precise command or condition. Then say what can happen.
- **Full sentences (4.2, 4.5).** Keep the articles. Keep the nouns. No contractions. No telegraphic style.
- **Rebuild, do not swap (9.1).** When a one-for-one replacement gives the wrong part of speech, changes the meaning, has no clear meaning, or when the word has no entry, write a new sentence.

### Word status

Every content word in the output carries a status. The set depends on the dictionary access.

| With the user's copy | Without a copy |
|---|---|
| **Approved:** found, used as its listed part of speech and meaning | **Starter list:** the word or its replacement is in the starter list. Still not authoritative. |
| **Replaced:** not approved, or not approved in this use. The replacement is named. | **Glossary:** a technical noun or verb in the project glossary |
| **Technical noun** or **Technical verb:** in the project glossary, or a marked candidate with its category | **Glossary candidate:** a proposed technical noun or verb, with its category |
| **Not verified:** only for words that could not be looked up | **Not verified:** everything else. The user confirms it against their copy. |

How to read an entry, the page map for Issue 9, and the project word list: [`references/dictionary-lookup-guide.md`](references/dictionary-lookup-guide.md).

---

## Workflow

### Setup, for both modes

1. **Get the vocabulary sources.** The path to the user's copy, the issue, and the project word list. Confirm the issue on the title page of the copy. Recheck the page map if it is not Issue 9.
2. **Say which mode applies.** With a copy, vocabulary is checked. Without one, it is not, and the delivery says so.

### Mode 1: write new text in STE

1. **Collect the inputs.** Facts, text types, reader, glossary, style guide, issue. Ask for missing values.
2. **Classify each block.** Procedure, description, safety instruction, or note. Apply the matching limits.
3. **Order the content.** Steps in the sequence the reader does them. Put safety text where the reader sees it before the risk; the house style sets the place. In descriptions, the topic sentence first.
4. **Draft in permitted forms.** Imperative for steps. Simple tenses for descriptions. Active voice. One instruction per sentence.
5. **Choose the words.** With a copy: look up each content word that is not in the project word list, read its entry, and record the decision once. Without a copy: use the starter list and the glossary. Use one technical noun per item, every time. Rebuild the sentence when no approved word fits.
6. **Count.** Check every sentence and paragraph against the limits, with the counting rules in 8.4 to 8.7.
7. **Run the checklist.** Use [`references/compliance-checklist.md`](references/compliance-checklist.md).
8. **Deliver with the word status.** The STE text, the word status, the glossary terms and candidates, and any open questions.

### Mode 2: review existing text

1. **Classify each block,** as in Mode 1. Text that mixes instructions and description gets split first.
2. **Check the words.** Look up every content word not in the word list, or use the starter list without a copy. Find non-approved words, wrong part of speech, wrong meaning, noun stacks, inconsistent terms.
3. **Check the verbs.** Tenses, "-ing" forms, passive voice, auxiliary constructions, actions hidden in nouns.
4. **Check the sentences.** Length, dropped words, contractions, one instruction per sentence, condition first.
5. **Check the structure.** Notes that instruct, safety text without a command or without the risk, paragraphs over the limit.
6. **Record each finding.** Rule number, original text, the problem, and the STE rewrite.
7. **Rewrite the full text.** Rebuild sentences. Do not patch word by word. Look up every new word the rewrite brings in.
8. **Protect the technical meaning.** Where a rewrite could change what the reader does, or where the original is ambiguous, raise a question for the subject expert. Do not resolve it by guessing.
9. **Deliver.** Findings table, rewritten text, word status, open questions.

A worked review made with dictionary access is in [`references/example-procedure-rewrite.md`](references/example-procedure-rewrite.md).

### Large jobs: a documentation set

1. Process the first two or three documents. Build the word list and the glossary candidates from them.
2. Batch the lookups by initial letter, so you read each dictionary page once.
3. Get the glossary candidates approved before you process the rest.
4. Process the rest with the word list. Look up only new words, batched by letter.
5. Apply any changed decision to every document already done.

---

## Failure patterns

- **Word-for-word substitution.** "Ensure adequate lubrication" becomes "Make sure sufficient lubrication". The swap broke the grammar. Rebuild the sentence (9.1).
- **Right word, wrong part of speech.** "Sharp edges can damage the cable." "Damage" is approved as a noun only. Write "Sharp edges can cause damage to the cable" (1.2).
- **Right word, wrong meaning.** "Lower the pressure in the tank." "Lower" is approved for physical movement only. Write "Decrease the pressure in the tank" (1.3).
- **Declaring compliance without the dictionary.** The sentence follows the rules, so it gets called STE. Vocabulary is half the standard. Mark the words not verified.
- **Approving words from memory.** A copy is at hand, but a word that looks familiar is marked approved without a lookup. Read the entry, or mark the word not verified.
- **Copying the dictionary.** Definitions or example sentences pasted into the word list or the delivery. Record the decision, in your own words, never the entry.
- **Inventing a technical noun to keep a banned word.** A general word does not become a technical noun because the writer needs it. It must name a thing in one of the 22 categories.
- **Calling an approved verb technical.** "Torque" is an approved verb in Issue 9. Look a verb up before you add it to the glossary.
- **Telegraphic style.** "Remove cap, check seal." Shorter is not simpler. Keep the articles and write full sentences (4.2, 4.5).
- **Instructions inside notes.** "NOTE: Tighten by hand only." That is a step (5.5).
- **Warnings that only describe.** "WARNING: High voltage." No command, no consequence. Say what to do and what can occur (7.2, 7.3).
- **Two actions in one step.** "Remove the screws, lift the cover and disconnect the cable." Three steps (5.2).
- **Three names for one part.** "Access panel", "cover", "hatch". The reader counts three parts. Pick one (1.11).
- **Miscounted sentences.** Counting "10 kg" as two words, or a list as one long sentence. Apply 8.4 to 8.7.
- **Changing the engineering to fit the limit.** A value, a condition, or a sequence dropped to get under 20 words. Split the sentence instead.
- **STE applied to the wrong text.** Marketing pages, legal terms, and interface microcopy are outside its purpose.

---

## Output format

**Mode 1 (new text)** delivers:

1. **The STE text,** with each block labeled by type when the type is not obvious.
2. **Word status.** With a copy: the content words grouped as approved, replaced (with the replacement), technical nouns and technical verbs (with the category, candidates marked), and not verified. Without a copy: starter list, glossary terms and candidates, and not verified, most doubtful first.
3. **Word list update.** With a copy: the rows added to the project word list.
4. **Open questions.** Missing values and ambiguities for the subject expert.

**Mode 2 (review)** delivers:

1. **Summary.** Text type, issue applied, dictionary access (yes or no), count of findings by rule section.
2. **Findings table:**

   | # | Rule | Original | Problem | STE rewrite |
   |---|---|---|---|---|
   | 1 | 3.6 | "The cover should be removed." | Passive, auxiliary construction, not imperative | "Remove the cover." |

3. **The rewritten text,** complete, ready to paste.
4. **Word status** and **word list update,** as in Mode 1.
5. **Open questions,** as in Mode 1.

Close every delivery with the status line that matches the mode:

- With the user's copy: "Rules: paraphrase of ASD-STE100 Issue 9. Vocabulary: checked against the user's copy of Issue 9, except the words marked not verified. Not an official compliance check. AI-assisted text: a qualified person must review it before use."
- Without a copy: "Checked against a paraphrase of ASD-STE100 Issue 9 rules. Vocabulary not verified against the dictionary except where marked. Not an official compliance check. AI-assisted text: a qualified person must review it before use."

---

## If required data is unavailable

Some of what this skill needs comes from outside it: the facts of the task, the user's copy of the standard, and the project glossary. If one of these is missing, or cannot be checked, still deliver the work, and say what is missing. Name the input that was needed, what you could get or confirm, and the parts of the work it affects. Never invent or estimate a required value so that the work looks finished. Work that states its gap is a full answer.

For this skill, a word that cannot be confirmed against the dictionary or the project glossary is marked "not verified", never reported as approved. With no copy of the standard, vocabulary is not verified and the delivery uses the status line for work without a copy. With a copy, a page that cannot be read, or a copy of another issue whose page map is not rechecked, leaves the affected words "not verified". A missing torque value, time, or limit stays an open question in the text, never a plausible number. With no project glossary, technical nouns and verbs are listed as candidates for the user to approve.

---

## Reference files

- [`references/writing-rules-guide.md`](references/writing-rules-guide.md) - All 53 rules in 9 sections, paraphrased, each with a non-STE and STE pair, plus the 8 general recommendations. Read when a finding needs its rule, or before writing a text type for the first time.
- [`references/word-choice-guide.md`](references/word-choice-guide.md) - How the dictionary works, word statuses, the 22 technical noun categories, the 4 technical verb categories, a non-authoritative starter list, restricted words, and the project glossary. Read when choosing or challenging a word.
- [`references/dictionary-lookup-guide.md`](references/dictionary-lookup-guide.md) - How to look words up in the user's own copy: the Issue 9 page map, how to read an entry, how to decide the word class, the project word list, and large jobs. Read when the user supplies a copy of the standard.
- [`references/compliance-checklist.md`](references/compliance-checklist.md) - The review pass in order, including the word-count rules 8.4 to 8.7. Run before every delivery.
- [`references/example-procedure-rewrite.md`](references/example-procedure-rewrite.md) - A filter replacement procedure with a warning and notes, and a short description, reviewed with dictionary access: findings, rewrite, word status, and a word list extract. Read to calibrate the output.
