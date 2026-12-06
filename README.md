# Precise Technical English

A Claude skill that writes, rewrites, and reviews technical English so that each sentence has one reading, and a reader who knows only the stated prerequisites understands each paragraph at the first reading, in as few words as the content needs.

It is for people who write or review specifications, runbooks, API references, architecture descriptions, white papers, policies, contracts, roadmaps, incident reports, and READMEs, and for readers with English as a second language or who read through translation.

Version 1.0.0.

## What it does

The skill has 28 rules in four groups, each rule with a stable identifier that findings cite:

- **P, precision (8 rules, strict):** one name for one thing, a named actor for each action that matters, one referent for each pronoun, the exact force of each statement (obligation, permission, plan, schedule, claim), exact quantities and logic, the exact word, complete statements, and a clear line between what is known and what is claimed.
- **C, coherence (6 rules):** announce what a block is about before explaining it, introduce each term before its use, follow one thread in an order the reader can follow, go from the known to the new, link each sentence to the one before, and frame lists and dense table cells.
- **L, legibility (7 rules, judgment):** one main idea in each sentence with its condition and its exception, visible logic, economy, verb forms that tell the truth about time, structure that fits the content, a register that fits the document, and wording that a second-language reader or a translation engine reads correctly.
- **M, meaning protection (7 rules, strict, for every rewrite):** no protected item (code, placeholders, numbers, references, requirement keywords, defined terms) is dropped, changed, or invented; no statement or condition is dropped; nothing is added; force and status stay; an ambiguity stays open and becomes a question; names change only where an approved glossary maps them; and a reviewer who did not write the rewrite compares it with the original.

Precision and meaning protection come first, then coherence, then legibility. There is no word list and no numeric limit as a rule; numbers are signals to look at a sentence, never targets.

A rewrite works at the depth that the owner of the text chooses:

- **Edit:** words and sentences only.
- **Restructure:** also the order of sentences and paragraphs within a section, and orientation sentences, labels, and glosses that add no content.
- **Cold-reader rewrite:** also introductions and moves between sections, after the owner approves an outline.

**Cell mode** handles dense table cells and list items from restructure depth up: one statement in each sentence inside the cell, in the order of the cell's kind, with each statement still under the status, date, or reference that governs it.

**The owner's facts** settle open questions. Before a question goes to the owner, the skill looks for the answer in the owner's own sources (decision records, cited specifications, code, changelog, history), where the owner gives access, and records each answer with its source. A reading or a term is applied to the text; a correction is listed for the owner and is not applied, because only the owner changes what a text says.

Each delivery has the text, a findings table, the open questions, a length line, and a status line that says what was checked and what was not.

**Scripts** for large document sets, in `skills/precise-technical-english/scripts/` (Python 3 standard library only): `integrity.py` proves that protected content is present and unchanged, apart from the differences the owner authorized; `sweep.py` lists near-synonym traps and added words; `sidebyside.py` prepares the pairs for the independent check; `metrics.py` measures length, sentence shape, cell length, and cohesion before and after; `lint.py` lists diagnostics for one file; `chunk.py` and `merge.py` split and rebuild large documents. They find candidates and prove structure; they do not judge meaning. Usage is in the [scripts README](skills/precise-technical-english/scripts/README.md).

## What it does not claim

- It is not ASD-STE100 Simplified Technical English, and it claims no conformity with that standard or any other. Where a contract requires ASD-STE100, use the standard with a trained person. See [NOTICE.md](NOTICE.md).
- Its output is AI-assisted. A person who knows the subject must review it before use.
- It does not invent a value, an actor, a term, or a status, and it does not pick one reading of an ambiguous sentence. It keeps the original wording and records the question.

## Install

```bash
git clone https://github.com/MarcMolas/precise-technical-english-skill.git
cp -r precise-technical-english-skill/skills/precise-technical-english ~/.claude/skills/
```

Or as a Claude Code plugin:

```
/plugin marketplace add MarcMolas/precise-technical-english-skill
/plugin install precise-technical-english@precise-technical-english
```

## Use

Ask in plain words. The skill triggers on its own:

```
Review docs/spec.md for ambiguity. Do not rewrite it.
```

```
Rewrite section 3 of this white paper in precise technical English. Keep my defined terms.
```

```
Restructure the status table in docs/roadmap.md. The decision records are in docs/decisions/: look there before you ask me.
```

```
Rewrite the 30 documents in docs/. Build the glossary from their defined terms first and show it to me.
```

## Example

**Before** (51 words):

> It should be noted that the replication lag should be monitored on a regular basis by the on-call team in order to avoid data loss, and if it exceeds the threshold of 30 seconds a failover may be triggered, which basically ensures that the standby takes over within a reasonable timeframe.

**After, at edit depth** (41 words):

> To avoid data loss, the on-call team should monitor the replication lag on a regular basis. If the lag exceeds the threshold of 30 seconds, a failover may be triggered, which ensures that the standby takes over within a reasonable time.

**Open questions for the owner:**

1. (critical, ambiguity) "A failover may be triggered": is the on-call team permitted to trigger a failover, or might a failover be triggered without the team?
2. (major, missing fact) "On a regular basis": how often?
3. (major, missing fact) "Within a reasonable timeframe": what is the time limit?

The padding is gone ("it should be noted that", "in order to", "basically"), the actor that the original names is the subject, "it" became "the lag", and the recommendation stays a recommendation. The ambiguous "may" and the two vague phrases stay in the text, because only the owner can settle them.

## How it was tested

The method was tested on a private set of technical documents: a white paper and a roadmap whose long table cells hold status, history, and decisions. AI judges compared, without knowing which was which, the original, a rewrite in a controlled language with a fixed dictionary and sentence limits, and the rewrite made with this method.

In prose, the judges preferred this method to both the original and the controlled-language rewrite. In long table cells, it was better than the original and kept the meaning, and it was still harder to read at once than the controlled-language rewrite, which was longer and stated some settled points the wrong way. The owner's facts and cell mode came from those tests.

No person reviewed the test: the rewrites, the independent checks, and the judgments were made by AI agents.

This repository first held a skill for ASD-STE100 Simplified Technical English. It was removed because, in the same kind of test, its rewrites used more words for the same content and changed the meaning of statements. Precise Technical English replaces it.

## Attribution

Precise Technical English is an independent method. It takes one meaning for each word and one name for each thing from controlled languages such as ASD-STE100 Simplified Technical English, plain and direct sentences from plain-language guidelines, the force of requirement keywords from RFC 2119 and RFC 8174, and requirement sentence patterns from EARS. "ASD-STE100" is a registered trademark of ASD, the Aerospace, Security and Defence Industries Association of Europe. This repository contains no part of that standard and makes no claim of compliance with it. The details are in [NOTICE.md](NOTICE.md). The structure of the skill follows the authoring conventions of the rampstackco/claude-skills catalog (MIT).

## License

MIT © Marc Molas, [marc@mintid.net](mailto:marc@mintid.net)
