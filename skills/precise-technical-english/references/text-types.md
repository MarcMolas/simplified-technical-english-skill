# Text types

Precision means different things in different documents. This file gives, for each text type, what precision means there, the register, the default order of information, the typical defects, and a short example pair. The rules themselves are in [precision rules](precision-rules.md), [coherence rules](coherence-rules.md), and [legibility rules](legibility-rules.md).

The order of information is the order that the coherence rule C3 expects by default; the house rules can set another. A document often mixes types: a specification with a rationale section, a README with an installation procedure, a white paper with a roadmap table. Classify each part, and apply the register of that part (L6). Do not make every part sound like a procedure.

The examples are new text, so the writer has the facts. In a rewrite, a value, an actor, or an identifier that the original does not have becomes an open question ([meaning protection](meaning-protection.md)).

---

## Procedure, runbook, work instruction

**What precision means.** One action in each step. The condition comes before the command. The expected result follows the step, so that the reader knows the step worked. A warning comes before the step it protects, with the command and the risk. Values, tolerances, and limits are in the step, not in a note. Steps are in the order of execution, and a step that restores a state (unlock, re-enable, exit maintenance mode) is present.

**Register.** Imperative and short. Present tense for results.

**Order of information.** Goal and when to use the procedure; prerequisites; steps; expected result.

**Typical defects.** Two or more actions in one step; the condition after the command; no expected result; a warning that describes a hazard and gives no command; an instruction hidden in a note; a missing step at the end; "as needed" or "if necessary" with no criterion.

> Weak: 3. Fail over the database if replication lag is high, making sure the application is in maintenance mode first.

> Precise:
> 3. If the replication lag is more than 30 s, fail over the database:
>    1. Put the application in maintenance mode. The status page shows "Maintenance".
>    2. Run `dbctl failover --to replica-2`. The command prints `failover complete`.

The sub-steps sit under their condition, so a reader whose lag is 30 s or less skips them without a jump.

---

## Specification and requirement

**What precision means.** One requirement in each sentence, with its keyword, its subject, and its condition. Defined terms are used as defined. Requirement identifiers are stable. The rationale is kept apart from the requirement, and normative text is marked apart from informative text (notes, examples, rationale). Where the document adopts the EARS patterns, each requirement takes one of five forms (written here with "shall"; use the document's own keyword):

- Always active: "The <system> shall <response>."
- During a state: "While <state>, the <system> shall <response>."
- On an event: "When <event>, the <system> shall <response>."
- On an unwanted condition: "If <unwanted condition>, then the <system> shall <response>."
- For an optional feature: "Where <feature> is included, the <system> shall <response>."

**Register.** Exact and regular. The same kind of requirement uses the same sentence pattern. The simple present states specified behavior.

**Order of information.** For each section: purpose; terms; requirements; rationale and notes.

**Typical defects.** Two requirements in one sentence; a keyword with no subject ("MUST be validated"); lowercase "must", "should", "may", or "will" in a document that uses keywords; a requirement inside a note or an example; a keyword that the convention does not define ("SHALL NEVER"); "etc." in a requirement; a pronoun with two antecedents.

> Weak: REQ-12: Tokens must be short-lived and should be bound to the client, and refresh is supported.

With the owner's facts: the authorization server issues the tokens; the maximum lifetime of an access token is 15 minutes; binding to the client's TLS certificate is a recommendation; support for the refresh token grant is mandatory; the owner approves the split of REQ-12 into REQ-12a, REQ-12b, and REQ-12c.

> Precise:
> REQ-12a: The authorization server MUST issue access tokens with a lifetime of 15 minutes or less.
> REQ-12b: The authorization server SHOULD bind each access token to the client's TLS certificate.
> REQ-12c: The authorization server MUST support the refresh token grant.

Without those facts, a rewrite keeps REQ-12 as it is, and the delivery lists the open questions:

1. (critical, missing fact) Which component must make tokens short-lived and bind them to the client?
2. (critical, ambiguity) "Refresh is supported": a fact about the current product, or a requirement? Wording for each: "Refresh is supported." or "The <component> MUST support the refresh token grant."
3. (major, missing fact) "Short-lived": what is the maximum lifetime? Wording: "with a lifetime of [maximum] or less".
4. (major, missing fact) "Bound to the client": by what binding (a TLS certificate, a key, a client identifier)?
5. (major, term question) Does "tokens" mean access tokens, refresh tokens, or both?

---

## Reference and architecture description

**What precision means.** The present tense states behavior. Each component that acts is named. Each data item has the component responsible for it and the place where it is stored. The sequence of interactions is explicit. The description says what it does not cover, and what happens on failure.

**Register.** Descriptive, third person, present tense.

**Order of information.** What the thing is; its parts; how they work together; what is not covered.

**Typical defects.** A passive that hides the component; "the system" for two or more components; plans mixed with present behavior; no failure behavior; a diagram that disagrees with the text.

> Weak: Data is synced and cached and then served to clients.

> Precise: The sync worker copies orders from the ERP database to the order service every 5 minutes. The order service caches each order for 60 s and serves it to clients over the REST API. The sync worker does not copy cancelled orders.

---

## White paper, concept paper, proposal

**What precision means.** Each argument has its claim, its evidence, and its limit. Facts are kept apart from plans and from opinion (P8). Each number has its source. Each plan has its status. Each comparison names both sides. No hype: no superlative without evidence, no metaphor where a plain statement exists.

**Register.** Argued and connected: reasoning words (because, so, although, but), varied sentence lengths, and emphasis that the evidence supports. The first person plural is fine for the authors' position. This is the text type where rigid controlled language does the most harm: short sentences in simple tenses remove the argument and write plans as facts.

**Order of information.** For each section: claim; why it matters; evidence; limit or status.

**Typical defects.** A plan written as a fact; a metaphor or an idiom; a superlative without evidence; an opinion written as a fact; a claim with no source; a rewrite that reads like a procedure.

> Weak: Our platform is the industry's most secure way to store medical images, and it is fully compliant with every regulation.

> Precise: The platform encrypts each medical image with a key for each patient and logs each access. An external audit in June 2026 found no critical issue. We have not yet applied for certification under any regulation; an application is planned for 2027.

---

## Policy, terms, and regulatory text

**What precision means.** Terms of law stay as they are. Defined terms are used as defined. Each condition and exception stays with its rule. The text says who decides, who acts, and who is notified. Each time limit has its start event. References to laws and to other sections stay exact. In a contract, a standard, or a binding policy, "shall", "must", and "will" stay exactly as the document uses them; never replace one with another unless the house rules direct it (M4). A contract or a service level agreement also states, for each commitment, its measurement window, its exclusions, and its remedy.

**Register.** Formal, with the force words that the policy defines. The parties are named in the third person. The skill keeps the text precise; it does not judge legal effect and gives no legal advice.

**Order of information.** For each clause: who and what it covers; the rule; conditions and exceptions; who decides.

**Typical defects.** A term of law replaced by a plain word ("user" for "data subject"); "shall" replaced by "must" or "will"; an exception dropped in a split; "may" with two forces; a time limit with no start event ("within 30 days"); an availability commitment with no measurement window or no exclusions; a policy written as a friendly guide.

> Weak: We'll delete your data within 30 days.

> Precise: The controller erases the personal data of the data subject within 30 days of receiving a valid erasure request, unless section 7.2 requires the controller to keep the data.

---

## Roadmap, status report, changelog, decision record

**What precision means.** Status words have one meaning each, from the set's own status vocabulary. Dates are absolute. Past, present, and plan are kept apart. Each item has a status and, where the set has them, a responsible team and a date. A decision record has its context, the decision, the alternatives, and the consequences. A changelog entry has its version, its date, and its kind of change (added, changed, fixed, removed).

**Register.** Compact. Tables are common, and a cell can be a fragment when it has one reading (P7).

**Order of information.** Each reference stays beside the statement that it supports, in every kind of row or cell. An order that carries meaning (a chronology, a sequence of steps, a priority) is kept, also inside a cell.

- Roadmap or status row or cell: the status (the status word, and since when or by when); what; conditions and exceptions; what is not included or not done. In a cell with several statuses, the status that comes first is the status of the row's subject. Where the column header gives the status, a rewrite does not add it to the cell. A status cell that is also a chronology (dated segments in date order) keeps the chronology.
- History or changelog cell of a governance record: the entries in the original's order when that order is a consistent date order (oldest first or newest first), and otherwise oldest first; a plan or a next date after the entries. Each entry opens with its date or its dated lead, then says what changed, then the reason where the cell states one. An entry moves only together with its own date; a statement without a date stays with the entry that it follows.
- Decision record: context; decision; consequences.
- Decision cell: the decision and its date; what it covers; conditions and exceptions; what it leaves out or leaves open; consequences.

**Typical defects.** "Done", "ready", and "live" used for three different statuses, or one status with three names; relative dates ("next sprint", "soon"); a plan written in the present tense; history and plan in one cell; a telegraphic cell rewritten into sentences that it did not need.

| Item | Weak | Precise |
|---|---|---|
| Search v2 | Done, rolling out soon | Built; tested in staging on 2026-11-27; production rollout planned for 2026-12-15 |

---

## README and guide

**What precision means.** One sentence that says what the thing is and who it is for. Prerequisites with their versions. Commands that work as written, with placeholders marked. The expected output of each command. An honest status (experimental, stable, unmaintained). Where to get help, and the license.

**Register.** Direct. Imperative for steps; second person for the reader.

**Order of information.** What the thing is; for whom; how to start; details.

**Typical defects.** A marketing opening; a missing prerequisite; an unmarked placeholder in a command; "just" and "simply" before a step that has a precondition; claims such as "blazing fast" with no number.

> Weak: Just run the installer and you're good to go!

> Precise: Run `./install.sh` as a user with sudo rights. The script installs the service and prints `install complete`.

---

## API and interface documentation

**What precision means.** Each parameter has its name, type, whether it is required, its default, its unit, and its allowed range. Each error has its code, the condition that causes it, and what the client can do. Rate limits, idempotency, side effects, and versions are stated. Examples match the schema and run as written.

**Register.** Regular reference form: the same fields in the same order for each endpoint or element. Present tense.

**Order of information.** For each entry: purpose; request; response; errors; limits.

**Typical defects.** "Optional" with no default; a value with no unit ("timeout: 30"); "returns an error" with no code; errors with no condition; an example that disagrees with the schema; an interface label in the text that differs from the label on the screen.

> Weak: `timeout` (optional): how long to wait.

> Precise: `timeout` (integer, optional, default 30): the time in seconds that the server waits for the upstream response, from 1 to 300 inclusive. When the time runs out, the server returns `504`.

---

## Test, acceptance, and verification text

**What precision means.** The environment is stated: versions, configuration, test data. Each step has one action. Each step that is checked has its expected result, with a value and its unit where there is one. Pass and fail criteria are stated before the test runs, including what happens on a partial result. Each test names the requirement identifier that it verifies.

**Register.** Imperative steps; expected results in the present tense.

**Order of information.** Environment; steps; expected result; pass and fail criteria.

**Typical defects.** "Works as expected" as a result; a pass criterion with no value; an environment that is not stated; two checks in one step; a requirement identifier that is missing or paraphrased.

> Weak: Upload a large file and check that it works.

> Precise: Environment: staging, build 4.2.1. Step 3: upload `sample-2GiB.bin` through the web client. Expected result: the upload finishes in 120 s or less, and the stored checksum equals the checksum of the source file. Pass: both conditions hold. Verifies REQ-31.

---

## User-interface text and messages

**What precision means.** Each message has one fixed wording, used every time the same condition occurs. An error message says what happened and the action that the user can take. A label names the thing with its glossary name. Placeholders (`{filename}`, `%d`) are protected content (M1). Each string is written for translation: a full phrase, no sentence built from fragments at run time, and no wording that depends on English word order around a placeholder.

**Register.** Short and consistent. Second person or no person; no blame, no humor.

**Order of information.** What happened; what the user can do.

**Typical defects.** Two wordings for one condition; an error message with no action; an error code with no text; a label that differs from the name in the documentation; a sentence assembled from parts, which a translation cannot reorder.

> Weak: Oops! Something went wrong with your file.

> Precise: The file `{filename}` is larger than 25 MB and was not uploaded. Upload a file of 25 MB or less.

---

## Incident report and postmortem

**What precision means.** The chronology is in the past tense, with absolute times and their time zone. What is known is kept apart from what is assumed (P8). The causal chain is stated step by step, each step with its evidence, and a step without evidence is marked as a hypothesis. Each action has a responsible party and a date.

**Register.** Factual and blameless: it names components, decisions, and conditions, not the faults of persons.

**Order of information.** Summary; timeline; cause; actions.

**Typical defects.** Relative times ("a few minutes later"); a cause stated as a fact with no evidence; "human error" as a root cause; actions with no responsible party or no date; a plan written as done.

> Weak: Shortly after the deploy, the database got overloaded because of the new query, and we fixed it.

> Precise: At 14:02 UTC on 2026-09-14, version 5.3 was deployed. From 14:06 UTC, database CPU stayed above 95%. The slow-query log shows that a query added in version 5.3 caused 80% of the load. At 14:31 UTC, the on-call engineer rolled back to version 5.2, and CPU fell below 40% by 14:35 UTC. Action: the platform team adds a query-plan check to the release pipeline by 2026-10-15.
