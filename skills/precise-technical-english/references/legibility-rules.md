# Legibility rules: L1 to L7

The L rules need judgment. They are weighed against each other, against the [precision rules](precision-rules.md), and against the [coherence rules](coherence-rules.md). When a C rule and an L rule conflict, the C rule wins: words that orient the reader are not waste, and a correct order matters more than a sentence shape. When a P rule and an L rule conflict, the P rule wins: a longer sentence that is exact is better than a short one that is not. When two L rules conflict, choose what a careful reader of this text type finds easier. The judgment weighs three things: whether the reader can follow the logic in one reading, whether each condition, exception, and reason stays with the statement it governs, and how many words the choice costs. No numeric limit is a rule; the numbers in this file are diagnostics.

Each rule below has the rule, why it matters, and examples; the checks for each rule are in the [review checklist](review-checklist.md). For L1 to L4 there are three examples: the weak text, an over-corrected version, and a balanced version. The over-corrected version is what a rigid controlled language produces: short sentences, a subject repeated in each sentence, and simple tenses only. A line under it says what it lost. Word counts are whitespace-separated words.

In these examples the writer knows the facts. In a rewrite, the M rules of [meaning protection](meaning-protection.md) also apply: a connecting word, an actor, or a value goes into the rewrite only when the original states it.

---

## L1 One main idea in each sentence, with everything that belongs to it

**Rule.** A sentence carries its condition, its exception, and its reason when they govern the main clause; a split must not cut that link. Weigh each split in these terms:

- Keep one subject with two or three short coordinated verbs in one sentence when the verbs share the same force and the same condition ("The proxy validates the token and forwards the request").
- Split when two verbs have different requirement keywords or different conditions, or when the sentence joins independent clauses with different actors.
- Split a chain of clauses joined by semicolons or "and" into its ideas, and turn three or more parallel conditions or actions into a vertical list (L5).

There is no word limit. As a diagnostic only: a sentence over about 35 words deserves a look, and most technical prose reads well with a mean of about 15 to 25 words and with varied lengths.

**Chains inside a cell or a list item.** "The structure is protected" is not a reason to leave a chain unread: the inside of a table cell or a list item is text, not structure. At edit depth, a chain of independent statements becomes sentences in the same cell, when each statement already has its subject and verb and no word is added. At restructure depth and above, a cell or item with more than one statement goes through [cell mode](coherence-rules.md#cell-mode) (C6).

**The scope of a lead.** A lead (a status label, a dated lead, a topic lead with a colon, a scope phrase, a requirement keyword) governs the statements after it ("Specified; in production since 2026-03-17: a; b; c."); a closing reference or a trailing status governs its group backward. A split inside the group that a lead governs takes one of the three forms of [M4](meaning-protection.md#m4-keep-the-force-and-the-status), and no statement ends up outside the lead that governed it.

**Why it matters.** A chain of clauses makes the reader hold every clause in memory to find which one governs which. A split that separates a value from its condition, or a rule from its exception, makes the reader rebuild a link that the writer cut.

> Weak (63 words): At startup the scheduler reads the job table, which is locked for the duration of the read; jobs whose next-run time has passed are run at once unless their catch-up flag is false, in which case they are skipped and their next-run time is moved forward; jobs added at run time are picked up within one polling interval, which defaults to 30 s.

> Over-corrected (84 words): The scheduler reads the job table at startup. The job table is locked during the read. Some jobs have a next-run time in the past. The scheduler runs these jobs at once. A job can have a catch-up flag that is false. Then the scheduler skips the job. Then the scheduler moves the next-run time of the job forward. A user can add a job at run time. The scheduler picks up this job within one polling interval. The polling interval is 30 s.

What it lost: the catch-up flag is no longer visibly an exception to "runs at once"; two "then" add a time order; "a user" is an invented actor; "is 30 s" turns a default into a fixed value. It is 33% longer than the weak text.

> Balanced (59 words): At startup, the scheduler reads the job table, which stays locked during the read. The scheduler runs each job whose next-run time has passed, unless the job's catch-up flag is false; such a job is skipped, and its next-run time is moved forward. A job added at run time is picked up within one polling interval (default: 30 s).

Three ideas, three sentences. The exception stays in the sentence of the rule it limits, and the semicolon that remains joins the exception to what happens in that case.

**When to keep and when to split a compound requirement.**

> Keep: The proxy MUST validate the token and forward the request.

One subject, one keyword, one condition for both verbs. Two sentences would repeat the subject and the keyword and add nothing.

> Split: The client MUST retry with exponential backoff and SHOULD log each failed attempt.

> Balanced: The client MUST retry with exponential backoff. The client SHOULD log each failed attempt.

The verbs have different keywords. In two sentences, each keyword has one verb in its scope, and the new sentence repeats the subject so that its force has an actor.

The checks for L1 are in the [review checklist](review-checklist.md#l1-one-main-idea-in-each-sentence-with-everything-that-belongs-to-it).

---

## L2 Keep the logic visible

**Rule.** Use the connecting words that carry the reasoning: because, so, so that, although, unless, if, when, while, therefore, but. Subordinate clauses are good English and often the most precise form. A row of short sentences without connecting words makes the reader rebuild the logic. Each connecting word states a relation (cause, condition, contrast, time); use it only when that relation is true and, in a rewrite, only when the original states it.

**Why it matters.** The relations between facts are part of the content. A reader who must infer a cause can infer the wrong one, and a translator has no word to translate.

> Weak (36 words): Each node has its own cache and writes go to the primary and a read on another node can return stale data, and a read that follows a write goes to the primary as a result.

> Over-corrected (35 words): Each node has its own cache. Writes go to the primary. A read on another node can return stale data. A read after a write goes to the primary. The reason is the stale data.

What it lost: the first two sentences are the cause of the third, and nothing says so; the last sentence tries to restore the link with a new sentence and a vague "the reason".

> Balanced (35 words): Because each node has its own cache and writes go to the primary, a read on another node can return stale data. For this reason, a read that follows a write goes to the primary.

The checks for L2 are in the [review checklist](review-checklist.md#l2-keep-the-logic-visible).

---

## L3 Economy

**Rule.** Use the fewest words that keep the meaning and the links. Orientation sentences, frames, labels, and glosses that the C rules call for are not waste. Possessives are permitted ("the server's key"). A pronoun is permitted when P3 holds. Do not repeat the subject in every sentence. Remove words that carry nothing ("it should be noted that", "in order to", "the fact that", "basically").

For a rewrite, length is a check, and growth is the signal. The length line gives the ratio with everything and without the added orientation sentences, frames, labels, and glosses; the growth signal applies to the second figure. When the rewrite is more than about 10% longer than its original by that figure, find the cause (over-splitting, repeated nouns, "of" chains) and state it. A rewrite can grow where the original was telegraphic or left a step out. A shorter rewrite needs no reason, unless it is more than about 25% shorter: then check block by block that nothing was dropped (M2). Do not pad or cut text to move the ratio.

**Why it matters.** Each word that carries nothing costs the reader time and hides the words that carry the content. A rewrite that grows by a third also gives the owner a third more text to review.

> Weak (47 words): It should be noted that, in order to ensure that the backup job is able to complete successfully, it is necessary for the operator to make sure that the amount of free disk space is at least equal to the size of the database plus 10 percent.

> Over-corrected (56 words): The backup job needs free disk space. The quantity of free disk space must be equal to the size of the database plus 10 percent. Or the quantity of free disk space must be more. The operator must make sure of this. If the free disk space is not sufficient, the backup job does not complete.

What it lost: "at least" became two sentences; "this" can point to either requirement; "sufficient" brings back the vague word that the value had replaced. It is longer than the padded original.

> Balanced (27 words): For the backup job to complete, the operator must make sure that the free disk space is at least the size of the database plus 10 percent.

The balanced version is 43% shorter than the weak text. A cut this large calls for the block-by-block check of M2: the condition, the actor, the obligation, and the value are all still there.

**Possessives and "of" chains.**

> Weak: the expiry time of the certificate of the server

> Balanced: the server certificate's expiry time

The checks for L3 are in the [review checklist](review-checklist.md#l3-economy).

---

## L4 Verb forms that tell the truth about time

**Rule.** All tenses and forms of standard English are available. Use the one that states the real time and status: simple present for what is always true and for specified behavior; present perfect for a completed event that matters now; past for history; the status words of the set ("is planned", "is scheduled", "is expected") for plans; "will" for a decided future event, a fixed date, or the certain result of a stated condition; conditional for hypotheses; progressive for what is in progress. In a specification, "will" never states an obligation (P4). Participles and "-ing" forms are fine when their subject is clear; avoid dangling modifiers. Prefer a verb to a noun made from a verb ("decide", not "make a decision") when no meaning is lost.

**Why it matters.** The verb form is the cheapest way to say whether something exists, is in progress, or is planned. With simple tenses only, a writer must write a plan as a present fact or add words to say that it is a plan.

> Weak (37 words): Migration of the orders database to the new cluster is currently in progress, with completion anticipated in May, after which decommissioning of the old cluster, which has been in service since 2019, is scheduled to take place.

> Over-corrected (29 words): The team migrates the orders database to the new cluster. The migration finishes in May. Then the team removes the old cluster. The old cluster started service in 2019.

What it lost: "migrates" reads as a fact or a habit, not as work in progress; "finishes in May" turns an expectation into a fact; "removes" turns a scheduled step into a decided one; "the team" is an invented actor; "started service in 2019" no longer says that the old cluster is still in service.

> Balanced (37 words): The orders database is being migrated to the new cluster, and the migration is expected to finish in May. After the migration, the old cluster, which has been in service since 2019, is scheduled to be decommissioned.

The decommissioning depends on a migration that is only expected to finish, so it takes the status word "scheduled", not "will".

**A dangling modifier.**

> Weak: After restarting, the log shows the new version.

> Balanced: After the service restarts, the log shows the new version.

The log does not restart. The participle had no subject in the sentence.

**A noun made from a verb.**

> Weak: The operator performs validation of the checksum and makes a decision about the rollback.

> Balanced: The operator validates the checksum and decides whether to roll back.

### Verb forms and modal verbs

| Form | When it is the exact one | Example |
|---|---|---|
| Simple present | What is always true; specified behavior; a current fact; a fixed date | The server returns `429` when a client exceeds its quota. The certificate expires on 2027-03-01. |
| Present progressive | An action in progress now | The index is being rebuilt; queries use the old index until the rebuild finishes. |
| Present perfect | A completed event whose result matters now | The vendor has fixed the vulnerability in version 2.4.1. |
| Simple past | An event at a stated time in the past; history | The outage on 2026-06-03 lasted 47 minutes. |
| Past perfect | An event before another past event | The disk had filled before the alert fired. |
| Future with "will" | A decided future event, a fixed date, or the certain result of a stated condition | If the disk fills, the write will fail. |
| "Is planned", "is scheduled", "is due", "is expected" | A plan, a schedule, or an expectation, with its status | Version 3.2 is planned for the second quarter of 2027. |
| Conditional with "would" | A hypothesis or a design alternative | A second region would shorten the recovery time. |
| Obligation and recommendation | "Must" and "should", or the keywords of a convention (MUST, SHOULD) | The client MUST send the `Idempotency-Key` header. |
| Capability | "Can" | The parser can read files of any size. |
| Possibility | "Might", "could", and "may" outside a keyword convention | The cache might return stale data after a failover. |
| Permission | "Is permitted to", or "MAY" under a keyword convention | Operators are permitted to skip step 4 in staging. |
| Imperative | An instruction | Restart the service. |
| Passive | The actor is unknown, irrelevant, or everyone | Each record is stored with its creation time. |
| Participle clause | An action at the same time as or before the main verb, or a passive participle, with the subject of the main clause | Having acquired the lock, the writer flushes the buffer. Encrypted with the session key, the payload is sent. |
| "-ing" noun (gerund) | An action named as a thing | Caching reduces the load on the database. |

The checks for L4 are in the [review checklist](review-checklist.md#l4-verb-forms-that-tell-the-truth-about-time).

---

## L5 Structure that fits the content

**Rule.** A sequence becomes numbered steps. Parallel items, conditions, or cases become a vertical list or a table. There is no sentence count limit for a list item or a cell; an item that grows long is a sign that the structure is wrong, and the inside of a cell is text to read, not structure to leave alone (see L1). In instructions, the condition comes before the command. The topic and the order of a paragraph are coherence rules (C1, C3). In a rewrite, a new list or table needs restructure depth and house rules that permit it.

**Why it matters.** Structure shows the reader what is parallel, what is ordered, and what is conditional before the reader reads a word of it.

> Weak: To set up replication, the primary needs binary logging enabled, a replication user with the replication privilege, and a unique server ID, the replica must be able to reach port 3306 on the primary, and if the primary requires TLS the replica needs the certificate of the certificate authority.

> Balanced: Replication needs the following:
>
> - On the primary: binary logging enabled, a replication user with the replication privilege, and a unique server ID.
> - On the network: the replica can reach port 3306 on the primary.
> - If the primary requires TLS: the certificate of the certificate authority on the replica.

**The condition before the command.**

> Weak: Restart the node if the health check fails three times.

> Balanced: If the health check fails three times, restart the node.

The reader who acts on the first words of the weak sentence restarts a healthy node.

The checks for L5 are in the [review checklist](review-checklist.md#l5-structure-that-fits-the-content).

---

## L6 Register that fits the document

**Rule.** A procedure is imperative and short. A specification is exact and regular. A white paper or a concept paper argues: it needs connected reasoning, varied sentences, and honest emphasis. A policy keeps its terms of law. Do not make every document sound like a procedure.

**Why it matters.** The register tells the reader what to do with the text: follow it, implement it, weigh it, or obey it. A white paper written as a procedure states facts and leaves out the argument that the reader came for.

> Weak (white paper): The system uses a queue. The queue stores events. The consumer reads the events. The consumer can be offline. The events stay in the queue.

> Balanced: We put a queue between the producers and the consumer because the consumer is offline for at most one hour during each maintenance window. The queue keeps the events while the consumer is offline, so no event is lost and the producers do not wait for the consumer.

> Weak (policy): You can get your data deleted.

> Balanced: The data subject has the right to obtain the erasure of their personal data under the conditions in section 4.

The policy keeps its terms of law ("data subject", "erasure") and the reference to its conditions.

The checks for L6 are in the [review checklist](review-checklist.md#l6-register-that-fits-the-document).

---

## L7 Write for readers with English as a second language and for translation

**Rule.** Use standard vocabulary before rare vocabulary when both are exact. Use no culture-bound idiom, no phrasal verb with an opaque meaning, and no noun stack of four or more words. A defined term, a product name, or an interface label that is a longer stack stays as it is (P1, M1). Long words and technical terms are fine when they are the exact ones. Do not make the content simpler than it is.

**Why it matters.** A reader with English as a second language, and a translation engine, read an idiom word by word. A noun stack hides the relations between its words, which the reader then has to guess.

> Weak: If the canary goes sideways, roll back and spin up the old pool; the db conn pool timeout setting value is in the config.

> Balanced: If the canary release fails, roll back to the previous version and start the previous server pool again. The timeout of the database connection pool is set in `config.yaml`.

"Goes sideways" is an idiom, and "spin up" a phrasal verb with an opaque meaning. "Roll back" stays: it is the exact technical term. "Db conn pool timeout setting value" is a stack of six nouns.

**Exact terms stay.**

> Over-simplified: The request can be sent again with no bad effect.

> Balanced: The request is idempotent.

For engineers, "idempotent" is the exact and shorter term. Explain it once in a guide for readers who do not know it; do not replace it.

The checks for L7 are in the [review checklist](review-checklist.md#l7-write-for-readers-with-english-as-a-second-language-and-for-translation).
