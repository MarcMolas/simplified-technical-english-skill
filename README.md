# Simplified Technical English skill

## What this is

One unofficial skill for Claude. It helps write and review technical text in ASD-STE100 Simplified Technical English (STE), following the rules of Issue 9 (January 2025). The skill is in [`skills/simplified-technical-english/SKILL.md`](skills/simplified-technical-english/SKILL.md), with its reference files in [`skills/simplified-technical-english/references/`](skills/simplified-technical-english/references/).

It works in two modes:

- **Write.** From the facts you give (steps, values, parts, tools, risks), it writes a procedure, a description, or a safety instruction that follows the STE writing rules. It lists the status of each content word, the technical nouns and verbs it used, and the questions it could not answer.
- **Review.** It checks existing text against the rules and returns a findings table. Each finding cites a rule number, the original text, the problem, and a rewrite. Then it gives the full rewritten text.

## What it is not

- It is not the standard. It contains a paraphrase of the writing rules in its own words, with its own examples. It does not contain the dictionary.
- It is not a certified checker, and it does not produce a formal statement of compliance for a contract, a customer, or an authority.
- It is not endorsed by, affiliated with, or reviewed by ASD or the STE Maintenance Group (STEMG).
- It does not replace a qualified person. Its output is AI-assisted and can contain errors. The STEMG position paper ["ASD-STE100 Simplified Technical English and Artificial Intelligence (AI)"](https://www.asd-europe.org/news-media/publications/asd-position-papers/asd-ste100-simplified-technical-english-and-artificial-intelligence-ai/) says that AI tools can support STE work, that the standard comes first, and that human review stays necessary. This skill follows that position.
- It is not a style guide and not an English course. STE works beside a house style guide, and it assumes that the writer already writes correct English.

## What you need

- **Your own copy of the standard.** ASD-STE100 is available free of charge through the STEMG website, asd-ste100.org. The document's own terms govern how you may use and reproduce it. Give the skill the path to your PDF and it checks vocabulary against it.
- **Without a copy,** the skill still applies the writing rules. It uses a short starter list of well-known word pairs and your project glossary, and it marks every other content word as "not verified".
- **Optional:** your project glossary of technical nouns and verbs, your house style guide, and the issue your project must meet.

## Install

### As a Claude Code plugin

```
/plugin marketplace add MarcMolas/simplified-technical-english-skill
/plugin install simplified-technical-english@simplified-technical-english
```

### Manual copy

From a local copy of this repository, copy the skill folder into your user-level skills directory:

```bash
mkdir -p ~/.claude/skills
cp -r skills/simplified-technical-english ~/.claude/skills/
```

## How to use it

Ask in plain words. The skill starts when the request is about STE or controlled English for technical text. Examples:

- "Rewrite this maintenance procedure in Simplified Technical English."
- "Review this procedure against STE and list each finding with its rule number. My copy of the standard is at ~/Documents/standards/ASD-STE100-Issue9.pdf."
- "Check this warning and its two notes against the STE safety rules."
- "We have 40 work instructions in docs/procedures/. Rewrite them in STE with my copy of the standard at ~/Documents/standards/ASD-STE100-Issue9.pdf, and keep the project word list in docs/ste-word-list.md."

For a whole documentation set, the skill does the first two or three documents, builds the word list and the glossary candidates from them, and asks you to approve the candidates before it continues.

The skill assists the person who writes. It does not replace the author or the review.

Every delivery ends with a status line. It says which rules were applied, whether vocabulary was checked against your copy, that the result is not an official compliance check, and that the text is AI-assisted and a qualified person must review it before use.

## How vocabulary checking works

- **Page lookups in your copy.** The skill has a table of PDF page numbers for each dictionary letter in Issue 9. For each word it reads only the pages it needs, and it reads the entry there. It does not extract, convert, or store the text of the document.
- **The project word list.** Each lookup is recorded once, in a file that you keep in your project: the word, the part of speech, the decision, the replacement, the issue, and the page. The list records decisions, never dictionary entries, definitions, or example sentences. A second table holds the project glossary of technical nouns and verbs, with their categories.
- **Statuses.** With a copy, each content word is approved, replaced, a technical noun, a technical verb, or not verified. Without a copy, each content word is in the starter list, in the glossary, a glossary candidate, or not verified. A word is never reported as approved from memory.

## Limits

- The rules, rule numbers, and page table follow Issue 9 (January 2025). Check asd-ste100.org for a newer issue. For another issue, the page table must be rechecked before lookups, and rule numbers can differ.
- The worked examples come from one hardware domain: a hydraulic power unit on a packaging line. The rules apply to any field, but you will need your own glossary for yours.
- Vocabulary checking is only as good as the copy. A missing copy, an unreadable page, or a different issue leaves words "not verified".
- The output is AI-assisted. Automated checks vary in accuracy. A qualified person must review the text before use, and must do so wherever compliance matters.

## Legal notice

The ASD-STE100 standard is the property of ASD (Aerospace, Security and Defence Industries Association of Europe). "ASD-STE100" is a registered EU trademark of ASD. This repository is not affiliated with or endorsed by ASD or the STEMG. It contains no copy of the standard, its dictionary, its definitions, or its examples. The full notice, including what the repository contains that relates to the standard and how rights holders can raise a concern, is in [NOTICE.md](NOTICE.md).

## Contributing

Contributions are welcome within strict rules: never add the standard's PDF or any text, dictionary entry, definition, or example taken from it. Paraphrase, write original examples, and cite rule numbers, not rule text. The full rules are in [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

MIT, see [LICENSE](LICENSE). The licence covers only the original text of this repository. It grants no rights in the standard or in the ASD-STE100 trademark.

The structure of the skill follows the skill authoring conventions of the rampstackco/claude-skills catalogue (MIT).
