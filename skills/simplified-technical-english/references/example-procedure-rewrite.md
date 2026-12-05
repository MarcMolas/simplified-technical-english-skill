# Example: procedure rewrite

A worked review in Mode 2, made with dictionary access. The source is a filter replacement task for a fictional hydraulic power unit on a packaging line, plus one descriptive paragraph from the same manual. The example shows the full delivery: summary, findings, rewritten text, word status, an extract of the project word list, and open questions.

Rules applied: a paraphrase of ASD-STE100 Issue 9 (January 2025). The user supplied a path to their own copy of Issue 9, and every content word was looked up there with [`dictionary-lookup-guide.md`](dictionary-lookup-guide.md). No project glossary was supplied, so every technical noun is a candidate.

---

## Part 1: the procedure

### Original text

> **FILTER ELEMENT CHANGE**
>
> WARNING: Hydraulic fluid may be hot and under pressure, so care should be taken.
>
> NOTE: Make sure you put a drip tray under the filter housing before starting.
>
> NOTE: Elements with a blue end cap are 10 micron, whereas the red-capped ones are 25 micron and shouldn't be used on this unit.
>
> 1. Switch off the power unit, wait until the pressure gauge is showing zero and then lock out the main isolator.
> 2. The filter bowl should be unscrewed by hand and the old element disposed of in accordance with local regulations.
> 3. Check the bowl O-ring for damage; replace if necessary.
> 4. Fit the new element, ensuring it's fully seated, then refit the bowl and tighten to 30 Nm.
> 5. Turn the unit back on and check for leaks around the filter bowl seal area whilst the system is coming up to working pressure.

### Summary

- Text type: procedure with one warning and two notes
- Findings: 9, by first rule cited (words 1, verbs 1, procedure 5, safety 1, punctuation 1)
- Vocabulary: all content words looked up in the user's copy of Issue 9. 0 words not verified.
- Result: 5 steps became 17 steps. No value changed. 4 open questions for the subject expert.

### Findings

In the "STE rewrite" column, the text in quotes is STE. The rest is a reviewer comment.

| # | Rule | Original | Problem | STE rewrite |
|---|---|---|---|---|
| 1 | 7.2, 7.3, 3.4, 1.1 | "Hydraulic fluid may be hot and under pressure, so care should be taken." | No clear command. "Care should be taken" does not say what to do. The possible result is missing. Auxiliary plus past participle. "May", "under", "care", and "should" are not approved. | "Do not open the filter housing if the fluid is hot or if the pressure is not zero. Hot fluid at high pressure can cause injury." |
| 2 | 5.5, 3.5, 1.1 | "NOTE: Make sure you put a drip tray under the filter housing before starting." | The note holds an instruction. "Starting" is an "-ing" verb form. "Under" is not approved. | Moved to step 4: "Put a drip tray below the filter housing." |
| 3 | 5.5, 4.2, 1.1 | "...the red-capped ones are 25 micron and shouldn't be used on this unit." | The note holds a limit. Contraction. "Ones" replaces the noun. "Whereas" has no entry. | Limit moved to step 11. The note keeps the information only. |
| 4 | 5.2, 3.2, 9.3, 1.1 | Step 1 | Three instructions in one sentence. "Is showing" is a progressive tense. "Switch off" and "lock out" are phrasal verbs, and neither is approved. | Steps 1 to 3 |
| 5 | 3.4, 3.6, 5.3, 5.2, 1.1 | Step 2 | Passive with an auxiliary. Not imperative. Two instructions. "Unscrew", "dispose of", and "old" are not approved. "In accordance with" has no entry. The removal of the element is not stated. | Steps 5 to 8 |
| 6 | 8.1, 4.2, 5.4, 1.2 | "Check the bowl O-ring for damage; replace if necessary." | Semicolon. Dropped words in "replace if necessary". The condition is after the command. "Check" is approved as a noun only. | Steps 9 and 10 |
| 7 | 5.2, 3.5, 4.2, 1.1 | Step 4 | Four actions in one sentence. "Ensuring" is an "-ing" verb form. Contraction. "Tighten to 30 Nm" has no object. "Fit", "refit", and "seat" are not approved as verbs. | Steps 12 to 15 |
| 8 | 5.1, 5.2, 2.1, 3.2, 1.1 | Step 5 | 24 words. Two instructions. "Filter bowl seal area" is a 4-word noun stack. "Is coming up" is a progressive tense and a phrasal verb. "Turn on", "check" as a verb, and "whilst" are not approved. | Steps 16 and 17 |
| 9 | 1.11, 9.4 | "power unit", "the unit", "the system". "Filter bowl", "the bowl". "Fit", "refit", and no "install". "Old element". | Three names for one machine. Two names for one part. Different verbs for the same kind of step. | One name per item: "power unit", "filter bowl", "used element". One verb: "install". |

Advice, not a rule finding (GR-1): "Make sure you put" drops "that". The rewrite keeps "that" after "make sure".

### Rewritten text

> **Procedure to replace the filter element**
>
> WARNING: Do not open the filter housing if the fluid is hot or if the pressure is not zero. Hot fluid at high pressure can cause injury.
>
> NOTE: Elements with a blue end cap have a 10-micron rating. Elements with a red end cap have a 25-micron rating.
>
> 1. Set the power switch of the power unit to OFF.
> 2. Wait until the pressure gauge shows zero.
> 3. Lock the main isolator in the OFF position.
> 4. Put a drip tray below the filter housing.
> 5. Loosen the filter bowl manually.
> 6. Remove the filter bowl.
> 7. Remove the used element.
> 8. When you discard the used element, obey the local regulations.
> 9. Examine the O-ring of the filter bowl for damage.
> 10. If you find damage on the O-ring, install a new O-ring.
> 11. Make sure that the new element has a blue end cap.
> 12. Install the new element.
> 13. Make sure that you installed the element correctly.
> 14. Install the filter bowl.
> 15. Torque the filter bowl to 30 Nm.
> 16. Set the power switch of the power unit to ON.
> 17. While the pressure increases to the operating pressure, examine the joint of the filter bowl for leaks.

Longest sentences, counted with rules 8.4 to 8.7:

| Sentence | Words | Limit |
|---|---|---|
| Warning, first sentence ("zero" is a number, one word) | 18 | 20 |
| Step 17 | 17 | 20 |
| Step 11 | 11 | 20 |
| Step 1 ("OFF" is quoted text, one word) | 10 | 20 |
| Note, each sentence ("10-micron" and "25-micron" count as one word each) | 10 | 25 |

### Word status

Checked against the user's copy of Issue 9. Every lookup is recorded in the project word list.

**Approved.** do, not, open (v), hot, high, fluid, cause (v), injury, have, set (v), wait, until, show, lock (v), put, below, loosen, manually, remove, used (adj), discard, obey, local, examine, damage (n), find, replace, make sure, new, install, correctly, position (n), torque (v), increase (v), joint, leak (n). Function words (the, a, of, to, at, in, for, with, if, or, when, while, that, you, it, its, can) were also looked up and are approved in the use here.

**Replaced.** may: can. Under: below. Switch off: set to OFF. Lock out: lock in the OFF position. Unscrew: loosen. By hand: manually. Dispose of: discard. In accordance with: obey. Old: used. Check (v): examine, make sure. Fit, refit: install. Seated: installed correctly. Turn on: set to ON. Whilst: while. Coming up to: increases to. Seal area: joint. Care should be taken: rebuilt as a command.

**Technical nouns (candidates, no glossary supplied).**

| Term | Category |
|---|---|
| power unit, power switch, main isolator | 6, components and systems. "Main" is not approved, but it can stay inside a technical noun (rule 1.6). |
| filter housing, filter bowl, element, end cap, O-ring | 1, parts data |
| pressure gauge, drip tray | 3, tools and equipment |
| pressure, operating pressure, rating | 7, engineering terms |
| zero, 10-micron, 25-micron, 30 Nm | 9, numbers and units |
| OFF, ON | 10, quoted text (switch positions) |
| regulations | 21, legal terms |
| blue, red | 17, colors |

"Operating pressure" replaces "working pressure" from the original. Confirm which name the product documentation uses.

**Technical verbs.** None. "Torque" is an approved verb in Issue 9, so it is not a glossary term. "Lock out" was rebuilt with the approved verb "lock".

**Not verified.** None.

### Project word list, extract

Decisions only, no definitions. PDF page numbers are for Issue 9.

| Word | Part of speech as used | Entry | Status | Replacement or sense used | Issue | PDF page |
|---|---|---|---|---|---|---|
| unscrew | v | Not approved | Replaced | loosen (v) | 9 | 417 |
| check | v | Not approved as a verb | Replaced | examine (v), make sure (v) | 9 | 189 |
| fit | v | Not approved as a verb | Replaced | install (v) | 9 | 251 |
| seat | v | Not approved | Replaced | rebuilt with "installed correctly" | 9 | 369 |
| whilst | conj | Not approved | Replaced | while (conj) | 9 | 428 |
| manually | adv | Approved | Approved | | 9 | 307 |
| torque | v | Approved | Approved | | 9 | 406 |
| joint | n | Approved | Approved | Where the bowl meets the housing | 9 | 291 |
| main | adj | Not approved | Technical noun | Kept only inside "main isolator" | 9 | 305 |

### Open questions

1. **"Hot" has no value.** What fluid temperature is safe? The warning needs a limit.
2. **The lock is never removed.** The original goes from the tightened bowl to "turn the unit back on". Is there a step to unlock the main isolator before step 16?
3. **"By hand" in the original step 2.** The rewrite says "manually". Does the original mean that a tool is not permitted? If so, the step needs "Do not use a tool" and a caution that explains the risk.
4. **Permitted elements.** The original says the 25-micron element is not to be used on this unit. Step 11 assumes that the blue end cap is the only permitted element. Confirm.

Rules: paraphrase of ASD-STE100 Issue 9. Vocabulary: checked against the user's copy of Issue 9, except the words marked not verified. Not an official compliance check. AI-assisted text: a qualified person must review it before use.

---

## Part 2: the description

### Original text

> The return line filter, which is mounted on top of the reservoir, is responsible for removing contamination from the fluid as it comes back from the actuators, and it is fitted with a bypass valve which opens if the element becomes blocked so that flow isn't interrupted; when this happens a red indicator pops up on the filter head and the element should be changed as soon as possible.

### Findings

| # | Rule | Original | Problem | STE rewrite |
|---|---|---|---|---|
| 1 | 6.3, 6.1 | The full paragraph | One sentence of 69 words. Five subjects in one sentence. | Six sentences, 16 words at most |
| 2 | 6.4, 6.5 | "The return line filter, which is mounted on top of the reservoir, is responsible for..." | The topic (what the filter does) is behind a location clause. | Topic sentence first: "The return-line filter removes contamination..." |
| 3 | 3.5, 3.7 | "is responsible for removing" | "-ing" verb form. The action is hidden behind "responsible for", which has no entry. | "removes" |
| 4 | 3.4, 1.1, 1.3 | "is mounted", "is fitted with", "should be changed" | Auxiliary plus past participle. "Mount", "fit" as a verb, and "should" are not approved. "Change" is approved for a difference in state, not for putting in a new part. | "is on", "has", "you must replace" |
| 5 | 9.3 | "comes back", "pops up" | Phrasal verbs. Neither is in the dictionary. | "flows from ... to", "you can see" |
| 6 | 8.1, 4.2, 1.1 | "...isn't interrupted; when this happens..." | Semicolon. Contraction. "Interrupt" and "happen" are not approved. | Separate sentences. "Continues to flow". "At the same time". |
| 7 | 4.1, 1.1 | "as soon as possible" | Not specific. No time limit is given. "Soon" is not approved. | Open question |
| 8 | 8.2 | "return line filter" | Related words not joined. | "return-line filter" |

Advice, not a rule finding (GR-4): "when this happens" does not say what "this" points to. The rewrite uses "at the same time".

### Rewritten text

> The return-line filter removes contamination from the fluid that flows from the actuators to the reservoir. The filter is on the top of the reservoir. The filter has a bypass valve. If the element becomes clogged, the bypass valve opens and the fluid continues to flow. At the same time, you can see a red indicator on the filter head. Then, you must replace the element.

| Check | Result | Limit |
|---|---|---|
| Sentences in the paragraph | 6 | 6 |
| Longest sentence (the first) | 16 words ("return-line" is one word) | 25 |
| Topics | 1 (the return-line filter) | 1 |

### Word status

**Approved.** remove, contamination, fluid, flow (v), top (n), have, become, clogged, open (v), continue, see, must, replace, then. The phrase "at the same time" is built from approved words.

**Replaced.** Mounted on: is on. Responsible for removing: removes. Fitted with: has. Comes back: flows from ... to. Isn't interrupted: continues to flow. When this happens: at the same time. Pops up: you can see. Changed: replace.

**Word choice recorded.** "Blocked" and "clogged" are both approved adjectives with different meanings. The rewrite uses "clogged" because the problem in a filter element is dirt that collects in it, and that is the sense of "clogged". The choice is in the project word list, so every related document uses the same word.

**Technical nouns (candidates).** return-line filter, reservoir, actuator, bypass valve, element, indicator, filter head (6, components and systems). Red (17, colors). "Bypass" is an approved verb. Here it is one word of a technical noun.

**Not verified.** None.

### Open questions

1. **"As soon as possible."** How long can the unit operate with the bypass valve open? The description needs the limit, or a reference to the procedure that gives it.

Rules: paraphrase of ASD-STE100 Issue 9. Vocabulary: checked against the user's copy of Issue 9, except the words marked not verified. Not an official compliance check. AI-assisted text: a qualified person must review it before use.

---

## What to take from this example

- **Step count goes up.** 5 steps became 17. That is the expected result of one instruction per sentence.
- **Notes shrink.** One note disappeared and one lost its limit. Both moved into steps.
- **The dictionary changed the rewrite.** Without it, "seated", "lock out", and "seal area" looked acceptable, and "torque" looked like a technical verb. The lookups showed which words were approved and forced three sentences to be rebuilt.
- **The review found a gap in the engineering.** The missing unlock step was not a language problem. The rewrite does not fix it. It asks.
- **Nothing is called compliant.** The delivery lists what was checked against the user's copy and closes with the status line.
