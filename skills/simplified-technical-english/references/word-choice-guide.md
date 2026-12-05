# Word choice guide

How to choose and challenge words in ASD-STE100 Simplified Technical English, Issue 9 (January 2025). Covers the dictionary, the one-meaning principle, word status, technical nouns, technical verbs, a starter list of replacements, restricted words, the project glossary, and what to do when no word fits.

This file does not contain the dictionary. The dictionary belongs to ASD and is not reproduced here. The standard is free of charge through the STEMG website, asd-ste100.org. With the user's own copy, look words up as [`dictionary-lookup-guide.md`](dictionary-lookup-guide.md) describes.

Contents: how the dictionary works, the one-meaning principle, word status, technical nouns, technical verbs, starter list, restricted words, the project glossary, when no word fits.

---

## How the dictionary works

Part 2 of the standard is the dictionary. In Issue 9 it lists 875 approved words and a selection of 1,274 words that are not approved, each with approved alternatives.

Each entry has four columns:

| Column | Content |
|---|---|
| 1 | The headword with its word class. Verb entries add the forms you may use. Adjective entries add comparison forms where they exist. |
| 2 | For an approved word: its approved meaning. For a non-approved word: the approved alternatives, in capitals |
| 3 | An example in STE |
| 4 | An example in ordinary technical English. Filled for non-approved words, and for approved words whose other meanings need an alternative. |

Things to know before a lookup:

- **Approved words are in capital letters.** Non-approved words are in lowercase.
- **One word can have several entries.** An entry is a word plus one part of speech. A word can be approved as a noun and not approved as a verb.
- **Eight parts of speech are used:** noun, verb, adjective, adverb, pronoun, article, preposition, conjunction.
- **Verb forms not listed are not available** (rules 1.4 and 3.1). If an entry lists no past participle, you cannot use one.
- **Some entries carry a help note.** A note can restrict the meaning, give alternatives for other meanings, limit the word to one context, or add usage advice.
- **Technical nouns and technical verbs are not entries.** Some appear as alternatives, marked TN or TV.
- **Spelling and meaning follow American English.**
- **An alternative is a suggestion, not a guaranteed swap.** Check that it gives the meaning you need, with the right part of speech. If not, rebuild the sentence (rule 9.1).

Before the entries, the dictionary has a list of recurring errors and a list of all approved verbs. Page numbers for Issue 9 are in [`dictionary-lookup-guide.md`](dictionary-lookup-guide.md).

---

## The one-meaning principle

Two restrictions do most of the work (rules 1.2 and 1.3):

1. **One part of speech.** An approved word keeps the word class of its entry. "Leak" is a noun, so a joint "has a leak". It does not "leak".
2. **One meaning.** An approved word keeps the sense of its entry. "Fall" is for objects that drop under their own weight, so a pressure "decreases". It does not "fall".

A few words have two or three numbered meanings in their entry. Each of them is listed. Any meaning not listed is not approved.

The result: the reader learns each word once. A reader with limited English, or a translation engine, never has to choose between senses.

Before you accept a word, ask three questions:

1. Is it an approved word, a technical noun, or a technical verb?
2. Is it used as the listed part of speech?
3. Does it carry the listed meaning here?

---

## Word status in the output

Every content word in delivered text carries a status. The statuses depend on whether the user supplied a copy of the standard.

**With the user's copy of the dictionary:**

| Status | Meaning |
|---|---|
| Approved | Found in the dictionary, used as its listed part of speech and with its listed meaning |
| Replaced | The original word is not approved, or not approved in this use. The text uses the named replacement or a rebuilt sentence. |
| Technical noun | In the project glossary, or a marked candidate with its category |
| Technical verb | In the project glossary, or a marked candidate with its category |
| Not verified | Could not be looked up: page not readable, or the lookup was not done |

**Without a copy:**

| Status | Meaning | What the user does |
|---|---|---|
| Starter list | The word or its replacement is in the starter list below | Spot-check against the dictionary |
| Glossary | A technical noun or verb in the project glossary | Nothing, if the glossary is approved |
| Glossary candidate | A technical noun or verb proposed for the glossary, with its category | Approve or replace |
| Not verified | Any other content word | Look it up before release |

Never report a "not verified" word as approved. Never report a word as approved from memory when a copy is at hand and the entry was not read.

---

## Technical nouns: the 22 categories

A noun outside the dictionary is permitted when it fits one of these categories (rule 1.5). The category names are paraphrased. The examples are original illustrations, not the standard's lists.

| No. | Category | Examples |
|---|---|---|
| 1 | Parts as named in official parts data and drawings | bracket, grommet, shim |
| 2 | Vehicles, machines, and areas on them | forklift, conveyor, engine bay |
| 3 | Tools, test gear, and other support equipment, with their parts and the areas on them | multimeter, socket wrench, workbench |
| 4 | Materials, consumables, waste, and other unwanted material such as dirt | coolant, epoxy, swarf |
| 5 | Buildings, sites, and logistics | warehouse, clean room, loading dock |
| 6 | Assemblies, components, circuits, and whole systems, with their functions, modes, and positions | gearbox, contactor, fuel system |
| 7 | Science, mathematics, and engineering terms, formulas included | viscosity, frequency, bending moment |
| 8 | Navigation and geography | latitude, bearing, sea level |
| 9 | Numbers, units, and time, with their symbols | twelve, bar, newton meter (Nm) |
| 10 | Text quoted from labels, placards, signs, and screens | the RESET button, the LOW LEVEL message |
| 11 | People, job roles, teams, organizations, and countries or other political entities | technician, supervisor, safety officer |
| 12 | Body parts | finger, wrist, knee |
| 13 | Personal items, food, and drink | ring, wristwatch, sandwich |
| 14 | Medicine | concussion, first aid, sprain |
| 15 | Documents, standards, and guidelines | work order, parts list, test report |
| 16 | Weather, environment, and operating conditions | fog, frost, salt spray |
| 17 | Colors | amber, violet, silver |
| 18 | Kinds of damage and defects | pitting, delamination, blister |
| 19 | Computing and communications | server, password, firmware |
| 20 | Operations and service support, civil or military | convoy, field service, spare parts support |
| 21 | Legal and regulatory terms | warranty, license, liability |
| 22 | Living things | mold, rodent, algae |

STE handles color words as technical nouns, although they are adjectives. Do not compare them ("redder", "reddest").

Rules for using them (1.6 to 1.11):

- A non-approved word can appear only inside a technical noun. A lowercase dictionary word can still be a technical noun in a context where it names a thing in a category.
- Keep technical nouns as nouns. "Install a shim between the bracket and the frame", not "shim the bracket".
- Use the names your company or industry has approved.
- Prefer the short, common name.
- No slang, no shop-floor nicknames, no regional words.
- One name per item, in every sentence and every document.

The test that stops abuse: a technical noun names a thing. A general word does not become a technical noun because the sentence is hard to write without it.

---

## Technical verbs: the 4 categories

A verb outside the dictionary is permitted when it fits one of these categories (rule 1.12). The category names are paraphrased. The examples are original illustrations.

| No. | Category | Examples |
|---|---|---|
| 1 | Shop and factory processes that work on material, such as cutting it away, joining it, or treating it | chamfer, deburr, rivet, temper, anodize, forge |
| 2 | Actions in software and on computers | log in, refresh, back up |
| 3 | Specialist actions of a subject field, such as medicine or navigation. Your copy lists the fields. | titrate, defibrillate, shunt |
| 4 | Legal actions, only in contracts and other legal or regulatory documents | indemnify, ratify, countersign |

Rules for using them:

- A technical verb obeys every verb rule in section 3. Same permitted forms. Active voice.
- Keep a technical verb a verb (rule 1.13). "Deburr the edge", not "give the edge a deburr".
- When an approved verb does the job, use the approved verb. A technical verb is the last choice, not the first.
- Look a verb up before you call it technical. Several verbs that sound specialized are approved words in Issue 9, for example torque, calibrate, lubricate, and polish.

---

## Starter list: common non-approved words

A short, non-authoritative list of well-known pairs, checked against Issue 9. It is a memory aid for drafting, not a substitute for the dictionary. Many entries give more alternatives than this list shows, one for each sense. Each replacement still has to fit the sentence in meaning and part of speech.

| Do not write | Write | Note |
|---|---|---|
| utilize (v), usage (n) | USE (v) | For "usage", rebuild around the verb |
| ensure (v), verify (v) | MAKE SURE (v) | Keep "that" after it (GR-1) |
| check (v) | MAKE SURE, EXAMINE, MEASURE (v) | CHECK is approved as a noun only |
| perform (v), carry out (v) | DO (v) | A more exact verb is often better: MEASURE, EXAMINE |
| indicate (v), display (v) | SHOW (v) | DISPLAY is approved as a noun |
| begin, commence, initiate (v) | START (v) | |
| cease, terminate (v) | STOP (v) | |
| inspect (v) | EXAMINE (v) | |
| obtain (v) | GET (v) | |
| locate, determine, detect (v) | FIND (v) | Each has other alternatives for other senses |
| maintain (v) | KEEP (v) | HOLD for a position. MAINTENANCE (n) for the work. |
| eliminate (v) | REMOVE (v) | Or STOP, PREVENT |
| allow, enable (v) | LET (v) | "Enable" can be a technical verb in computer texts |
| assist (v) | HELP (v) | |
| help (n) | AID (n) | HELP is approved as a verb only |
| attempt (v, n) | TRY (v) | |
| provide (v) | GIVE (v) | SUPPLY for power, fluid, or air |
| proceed (v) | CONTINUE (v) | |
| remain (v) | STAY (v) | |
| rotate (v) | TURN (v) | |
| turn on, turn off (v) | SET (v) to ON, to OFF | Or START, STOP, ENERGIZE, DE-ENERGIZE |
| fit, refit (v) | INSTALL (v) | Or ATTACH. FIT is approved as a noun. |
| unscrew (v) | LOOSEN (v) | Add a step to remove the part if the original means that |
| secure (v) | ATTACH (v) | SAFETY (v) for a locking device |
| secure (adj) | TIGHT (adj) | Or SAFE, CORRECTLY |
| prior to (prep) | BEFORE (conj) | Rebuild as a clause: "before you ..." |
| subsequent to (prep) | AFTER (conj) | Rebuild as a clause |
| however (adv) | BUT (conj) | |
| therefore (adv) | THUS (adv) | Or AS A RESULT |
| upon (prep) | ON (prep) | WHEN for time |
| via (prep) | THROUGH (prep) | |
| under (prep) | BELOW (prep) | IN for conditions, LESS THAN for values |
| within (prep) | IN (prep) | |
| whether (conj) | IF (conj) | |
| whilst (conj) | WHILE (conj) | |
| may (v) | CAN (v) | |
| should (v) | MUST (v) | Or use the imperative (rule 5.3) |
| require (v) | NECESSARY (adj) | Rebuild the sentence |
| avoid (v) | PREVENT (v) | Or DO NOT |
| normal (adj) | USUAL (adj) | CORRECT for a value |
| abnormal (adj) | UNUSUAL, INCORRECT (adj) | |
| excessive (adj) | TOO MUCH | MORE THAN for a value |
| acceptable (adj) | PERMITTED (adj) | Or SATISFACTORY, SERVICEABLE |
| certain (adj) | SURE, SOME (adj) | SURE for confidence, SOME for an unnamed part of a group |
| twice (adv) | TWO TIMES | "Two" is a number, a technical noun |
| main (adj) | PRIMARY (adj) | Unless inside a technical noun (rule 1.6) |
| build (v) | ASSEMBLE (v) | |
| accuracy (n) | PRECISION (n) | |
| following (adj) | THESE (adj) | Or "that follow" |
| visible (adj) | SEE (v) | Rebuild: "you can see" |
| dispose of (v) | DISCARD (v) | |
| situated (adj) | INSTALL (v), BE (v) | Rebuild: "is installed on", "is on" |
| enter (v) | GO INTO | RECORD for data. Can be a technical verb in computer texts. |
| complete (adj) | FULL, COMPLETED (adj) | COMPLETE is approved as a verb |
| failure (n) | IF ... NOT | Rebuild as a condition. As a loss of function, "failure" is a technical noun. |

---

## Words restricted by meaning or part of speech

Well-known cases where the word is approved, but narrower than everyday English. Each row was checked against Issue 9. Confirm in your copy if your project uses a different issue.

| Word | Approved as | So do not write | Write |
|---|---|---|---|
| test | Noun only | Test the pump. | Do a test of the pump. |
| check | Noun only | Check the level. | Make sure that the level is correct. |
| work | Noun only | The pump works. | The pump operates. |
| help | Verb only | Lift the motor with help from a hoist. | Lift the motor with the aid of a hoist. |
| damage | Noun only | Sand can damage the bearings. | Sand can cause damage to the bearings. |
| leak | Noun only | The joint leaks. | The joint has a leak. |
| oil | Not a verb. As a noun, a technical noun. | Oil the hinges each week. | Lubricate the hinges each week. |
| close | Verb only. The adjective is not approved. | Stay close to the exit. | Stay near the exit. |
| change | Verb, for a difference in state or value | Change the filter. | Replace the filter. |
| fall | Verb, for objects that drop under their own weight | The voltage falls. | The voltage decreases. |
| turn | Verb, for rotation only. Noun, for one rotation. | Turn to page 12. | Refer to page 12. |
| wear | Verb, for damage from rubbing only | Wear ear defenders. | Put on ear defenders. |
| see | Verb, for sight only | See if the pump operates. | Make sure that the pump operates. |
| about | Preposition, for a topic | About 5 mm | Approximately 5 mm |
| above, below | Prepositions, for location in space only | The clearance must be above 1 mm. | The clearance must be more than 1 mm. |
| follow | Verb, for order in time or for movement behind something | Follow the wiring diagram when you connect the cables. | Use the wiring diagram when you connect the cables. |
| since | Conjunction of time only | Since the valve is closed, the flow stops. | Because the valve is closed, the flow stops. |

---

## The project glossary

STE expects each company or project to keep its own list of technical nouns and technical verbs. That list is where the standard meets the product. Without it, two writers name the same part two ways.

In this skill, the glossary is the second table of the project word list, the file that also records the dictionary lookups. Its format and location are in [`dictionary-lookup-guide.md`](dictionary-lookup-guide.md). If the company already keeps a terminology database, the glossary table points to it and holds only the candidates that wait for approval.

One row per term:

| Term | Class | Category | Meaning in this project | Do not use | Source | State |
|---|---|---|---|---|---|---|
| isolation valve | Technical noun | 6, components and systems | The manual valve that stops the supply to one machine | shutoff tap, stop valve | Parts catalog | Approved |
| deburr | Technical verb | 1, shop process | To remove the sharp edge left by a drill or a cutter | dress, clean up | Shop practice manual | Candidate |

How to build it:

1. **Start from official sources.** Parts catalogs, drawings, interface labels, and the industry terminology your readers already use.
2. **Give each term its category.** A term with no category is not a technical noun or verb. Find an approved word instead.
3. **Look the term up first.** A word that is an approved word is not a glossary term. A lowercase word can still be a technical noun in its context (rule 1.6).
4. **Record the names you reject.** The "Do not use" column stops synonyms from returning.
5. **Keep terms short.** Three words at most where you can choose (rules 1.9 and 2.1).
6. **Name an owner.** One person or group approves new terms.
7. **Mark candidates.** A term proposed during writing stays a candidate until the owner approves it.

Outside aerospace, the method is the same. A medical device maker, a rail operator, or a software team fills the same 22 noun categories and 4 verb categories with its own terms.

---

## When no approved word fits

In order:

1. **Look for the listed alternative** in the dictionary entry of the word you want. Pick the one for your sense.
2. **Check the alternative** for meaning and part of speech in your sentence.
3. **If the word has no entry,** find a synonym in a general English dictionary, then look that synonym up.
4. **Rebuild the sentence** around an approved verb if no alternative fits (rule 9.1). "Removal of the cover is required" becomes "Remove the cover."
5. **Ask if the word is a technical noun or verb.** If it names a thing or a specialized action in a category, propose it for the glossary.
6. **Say more, not less.** A vague word often hides a missing fact. "Adequate clearance" becomes "a clearance of 5 mm minimum" once the engineer gives the value. If the value is missing, raise an open question.
7. **Mark what stays in doubt.** Report the word as not verified.
