# Simplified Technical English

A Claude skill that makes technical documentation read like a flight manual.

The aerospace industry writes its maintenance manuals in **ASD-STE100 Simplified Technical English**: one meaning per word, 20 words per instruction, one command per sentence. A technician reads the step once and does the right thing, in any country.

Most documentation fails the other way. Three actions in one sentence. The passive voice. A warning that warns of nothing. Three names for the same part. This skill applies the full standard to your text, all 53 rules of Issue 9:

- **One word, one meaning** - each word checked in the STE dictionary, in your own copy of the standard
- **Hard sentence limits** - 20 words per instruction, 25 per description, counted with the rules of the standard
- **One instruction per sentence** - sequences become numbered steps
- **Imperative commands, active voice** - "Close the valve", never "the valve should be closed"
- **Safety instructions that work** - the command first, then the risk and what it can cause
- **A project word list** - each word decided once, so 40 documents use the same terms
- **A rule number on every finding** - you see which rule each sentence breaks

## Install

```bash
git clone https://github.com/MarcMolas/simplified-technical-english-skill.git
cp -r simplified-technical-english-skill/skills/simplified-technical-english ~/.claude/skills/
```

Or as a Claude Code plugin:

```
/plugin marketplace add MarcMolas/simplified-technical-english-skill
/plugin install simplified-technical-english@simplified-technical-english
```

## Use

Ask in plain words. The skill triggers on its own:

```
Rewrite this maintenance procedure in Simplified Technical English.
```

```
Review docs/runbook.md against STE. My copy of the standard is at ~/standards/ASD-STE100.pdf
```

```
Rewrite the 40 procedures in docs/procedures/ in STE and keep the word list in docs/ste-word-list.md
```

Two modes:
- **Write** - from your facts (steps, values, parts, risks) to finished STE text
- **Review** - a findings table with the rule each sentence breaks, then the full rewrite

For a documentation set, the skill does two or three documents first, builds the word list from them, and asks you to approve the technical terms before it does the rest.

## Example

**Before** (one 20-word step, and a warning):

> 1. Switch off the power unit, wait until the pressure gauge is showing zero and then lock out the main isolator.
>
> WARNING: Hydraulic fluid may be hot and under pressure, so care should be taken.

**After** (longest instruction: 18 words):

> WARNING: Do not open the filter housing if the fluid is hot or if the pressure is not zero. Hot fluid at high pressure can cause injury.
>
> 1. Set the power switch of the power unit to OFF.
> 2. Wait until the pressure gauge shows zero.
> 3. Lock the main isolator in the OFF position.

Same facts. One command per step. A warning that says what to do.

The review names the rule behind each change: 5.2 (three instructions in one sentence), 3.2 (a progressive tense), 9.3 (two phrasal verbs that the dictionary does not approve), 7.2 and 7.3 (a warning with no command and no consequence).

## The dictionary

STE is two things: the writing rules and a dictionary of 875 approved words. The rules are in this skill. The dictionary is in the standard, free of charge at [asd-ste100.org](https://www.asd-ste100.org). Give the skill the path to your copy and it checks each word at the source. Without a copy, it applies all the writing rules and marks the words it cannot confirm.

## What it will not do

It does not invent a torque value to complete a sentence, it asks. It does not drop a condition or a limit to get under 20 words, it splits the sentence. It does not call a word approved from memory. It does not touch marketing copy, which needs the persuasion that STE removes.

## Attribution

ASD-STE100 Simplified Technical English is a standard and a registered trademark of ASD, the Aerospace, Security and Defence Industries Association of Europe. This is an independent skill, not the official standard, and it contains no copy of the standard or of its dictionary. The rules are in the skill's own words, with its own examples. The details are in [NOTICE.md](NOTICE.md). The structure of the skill follows the authoring conventions of the rampstackco/claude-skills catalogue (MIT).

## License

MIT © Marc Molas, [marc@mintid.net](mailto:marc@mintid.net)
