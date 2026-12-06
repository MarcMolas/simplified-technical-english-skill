# Precision rules: P1 to P8

The P rules are strict. Each violation is a finding, and a delivered text has no P finding left, except where only the owner can supply the fix; that finding stays in the delivery as an open question. When a P rule conflicts with a C rule or an L rule, the P rule wins. In a rewrite, the M rules in [meaning protection](meaning-protection.md) also apply, and they win over a P rule when the fix would need a guess.

Each rule below has the rule, why it matters, and examples; the checks for each rule are in the [review checklist](review-checklist.md). The examples are invented, from generic technical fields. "Weak" is text that breaks the rule; "precise" is text that keeps it.

---

## P1 One name for one thing

**Rule.** Each thing, role, state, and action of the subject field has one name, used the same way every time, in every document of a set. Do not vary a name for style. Do not use one name for two things. The names come from the glossary: the documents' own defined terms, product names, and interface labels, not an external word list. Defined terms, status words, parameter names, and requirement identifiers are never paraphrased.

**Why it matters.** A reader who sees two names assumes two things, and a reader who sees one name for two things merges them. In a requirement, either error changes what must be built or tested.

**Two names for one thing.**

> Weak: The replica polls the primary every 5 s. If the secondary gets no answer to three consecutive polls, the standby node promotes itself.

> Precise: The replica polls the primary every 5 s. If three consecutive polls get no answer, the replica promotes itself to primary.

"Replica", "secondary", and "standby node" are one machine. A reader of the weak text can look for three.

**One name for two things.**

> Weak: The gateway closes the session after 30 minutes without a request. Each session carries at most 100 concurrent requests.

> Precise: The gateway closes the login session after 30 minutes without a request. Each HTTP/2 connection carries at most 100 concurrent requests.

The first "session" is a login session; the second is a connection. Each now has its own name, and both names go into the glossary.

**A paraphrased status word.**

> Weak: When the payment is complete, the ledger posts it.

> Precise: When the payment is settled, the ledger posts it.

The document set defines "settled" as a status. "Complete" is no status of the set, so the reader cannot tell which state is meant.

**Three limits of the glossary in a rewrite.**

- *A house-rule word in another sense.* When the original uses a word of the house rules in another sense (a status word as a plain verb, a name from the "do not use" list), do not replace it with a word of your choice: record a term question. A change of tense or grammar that keeps the word is permitted.
- *Use against mention.* A record of what was said or named at an earlier date keeps the name of that date: a history row, a changelog entry, a quotation. The glossary applies to the statements that the document makes now.
- *What a mapping is.* A glossary row maps an old name to a new one only when it gives both names and its stated context applies to the sentence. A "do not use" entry with a condition applies only where the condition clearly holds; in every other case it is a term question (M6). The recommended columns of a glossary are Term, Definition, Do not use, and Context; the scripts read "Term" and "Do not use", and accept "Names to use" and "Never" as aliases.

> Original (changelog, 2025-03-02): Added the `purge` command to the job scheduler.

> Weak rewrite (the glossary now says "job runner", not "job scheduler"): Added the `purge` command to the job runner.

> Precise rewrite: The original stays as it is: the entry records the name of its date.

The checks for P1 are in the [review checklist](review-checklist.md#p1-one-name-for-one-thing).

---

## P2 Name the actor

**Rule.** The reader must know who or what does each action that matters: which party, which component, which process. Use the active voice when the actor is known. A passive is correct when the actor is unknown, is irrelevant, or is everyone. Never invent an actor to avoid a passive.

**Why it matters.** An obligation without an actor has nobody to fulfill it and nobody to audit. An invented actor assigns a duty or a capability that the system does not have.

**A known actor hidden by a passive.**

> Weak: The server certificate is validated before the first request is sent.

> Precise: The client validates the server certificate before it sends the first request.

The writer knows that the client validates. In the weak text, the gateway, the client, or a proxy could do it.

**A correct passive.**

> Precise: Each backup file is encrypted at rest with AES-256.

Which component encrypts the file does not matter to the reader of this sentence; the fact that matters is the state of the file.

**An invented actor.**

> Original: Expired tokens are rejected.

> Weak rewrite: The authorization server rejects expired tokens.

> Precise rewrite: Expired tokens are rejected. (Open question: which component rejects them, the API gateway or the authorization server?)

The original does not say which component rejects. The weak rewrite chose one, and a tester will now test the wrong component.

The checks for P2 are in the [review checklist](review-checklist.md#p2-name-the-actor).

---

## P3 One referent

**Rule.** Each pronoun, "this", "that", "which", "its", "the latter", "such", and each apposition has exactly one possible antecedent. If there are two candidates, repeat the noun. Repeat it only in that case: a pronoun with one clear antecedent is better than a repeated noun.

In a rewrite, decide between a P3 fix and an open question in three steps:

1. List the candidates for the pronoun.
2. If the facts stated in the text permit only one candidate, repeat the noun: a P3 fix.
3. If the text permits two, and a reader would understand or act differently on each, keep the wording and record an open question (M5).

Never choose by what is more likely.

**Why it matters.** A pronoun with two candidates gives the sentence two readings, and the reader picks one without knowing that there was a choice.

**Two candidates for "it".**

> Weak: The load balancer forwards the request to the backend, and it records the response time.

> Precise: The load balancer forwards the request to the backend and records the response time.

The weak sentence lets the backend record the time. The precise sentence gives the verb one subject. (If the backend records the time, write "The backend records the response time.")

**"This" with no single referent.**

> Weak: The driver retries the write three times and then reports a timeout. This prevents data loss.

> Precise: The driver retries the write three times and then reports a timeout. The retries prevent data loss during a short network failure.

"This" can point to the retries, to the timeout report, or to both.

**An apposition with two hosts.**

> Weak: Alerts go to the on-call engineer of the platform team, the owner of the runbook.

> Precise: Alerts go to the on-call engineer of the platform team. The platform team owns the runbook.

The apposition can describe the engineer or the team.

**A pronoun that is correct.**

> Precise: The scheduler starts at boot. It reads its configuration from `/etc/sched.conf`.

"It" has one possible antecedent. Repeating "the scheduler" adds words and no precision.

The checks for P3 are in the [review checklist](review-checklist.md#p3-one-referent).

---

## P4 Exact force

**Rule.** Each statement shows what kind it is: an obligation, a prohibition, a permission, a recommendation, a possibility, a fact, a plan, a schedule, an assumption, or a claim. Requirement keywords are used as the document defines them (for example RFC 2119 and RFC 8174), each with its subject and its scope. "May" must not leave permission and possibility open. A plan, a target, or a condition that is still to be met is not written as a present fact. A schedule ("is due before") is not an obligation. Implementation status (built, planned, tested) is stated with the document set's own status words.

In a specification, the simple present states specified behavior ("the server returns `404`"), and the document's status says whether that behavior is built. Outside a specification, the simple present states what exists now.

**Why it matters.** Force decides what a reader must do, is permitted to do, or can rely on. A recommendation read as an obligation adds cost; an obligation read as a fact is never tested; a plan read as a fact is a false statement.

**A keyword with an unclear scope.**

> Weak: Clients MUST retry with exponential backoff and log each failed attempt.

> Precise (the owner confirmed that logging is a recommendation): Clients MUST retry with exponential backoff. Clients SHOULD log each failed attempt.

In the weak sentence, "MUST" can govern both verbs or only the first. If the owner means both, the sentence is correct as it is; if not, each verb needs its own keyword.

**"May": permission or possibility.**

> Weak: The server may close idle connections after 60 s.

> Precise (permission, in a document that adopts RFC 2119): The server MAY close a connection that has had no traffic for 60 s or more.

> Precise (possibility, in a document without a keyword convention): The server might close a connection that has had no traffic for 60 s or more, and clients need to handle that case.

The first reading gives the server implementers a choice. The second tells client implementers what to handle. The weak sentence leaves both open.

**A plan written as a fact.**

> Weak: The API supports the OAuth 2.0 device authorization grant.

> Precise: Support for the OAuth 2.0 device authorization grant is planned for version 3.2.

**A condition that is still to be met, written as a fact.**

> Weak: Phase 2 exit: the pilot customers run version 2. The audit report is published.

> Precise: Phase 2 ends when two conditions are met: the pilot customers run version 2, and the audit report is published. Neither condition is met yet.

In the weak text, each sentence reads as a fact about the present.

**A schedule written as an obligation.**

> Original: Renewal of the TLS certificate is due on 2027-03-01.

> Weak rewrite: The TLS certificate must be renewed before 2027-03-01.

> Precise rewrite: Renewal of the TLS certificate is due on 2027-03-01.

"Is due" states a date in a schedule. "Must" creates an obligation that the original does not state, and "before" moves the date by one day.

**Status written in plain words instead of status words.**

> Weak: Automatic failover works.

> Precise: Automatic failover: built; tested in staging on 2026-10-08; not in production.

The weak text can mean any of the three statuses. The precise text uses the set's own status words.

In a rewrite, each fact that these examples add (a status, a date, a version, "neither condition is met yet") needs an owner's fact first. Without it, the original text stays and becomes an open question (M3, M5).

**Lowercase modal words and "will".** In a document that uses requirement keywords, lowercase "must", "should", and "may" are suspect: decide which force is meant, and use the keyword or a statement of the kind that is meant. "Will" has a fixed role:

- In a specification, "will" never states an obligation.
- For a fixed date, the simple present or "will" is exact ("The certificate expires on 2027-03-01").
- A plan takes the status words of the set ("is planned", "is scheduled", "is expected").
- In other prose, "will" states a decided future event or the certain result of a stated condition ("If the disk fills, the write will fail").

**Contracts, standards, and binding policies.** In these documents, keep "shall", "must", and "will" exactly as the document uses them. Never replace one with another unless the house rules direct it (M4).

The checks for P4 are in the [review checklist](review-checklist.md#p4-exact-force).

---

## P5 Exact quantity and logic

**Rule.** Values have units. Bounds say which side is included ("at least", "more than", "up to and including"). The scope of "only", "all", "each", "any", "not", "and", and "or" has one reading. Each condition and each exception is attached to the statement it governs. No vague quantifier or degree word where a value exists ("several", "some", "soon", "adequate", "large", "as appropriate"). When the value is not known, say so or ask; never invent one.

**Why it matters.** Quantities and logical words decide what passes a test. Two engineers who read "between 1024 and 2048" differently build two different systems, and both pass their own tests.

**A value without a unit.**

> Weak: Set the read timeout to 30.

> Precise: Set the read timeout to 30 s.

**A bound that does not say which side is included.**

> Weak: The service accepts request bodies up to 1 MB.

> Precise: The service accepts request bodies of 1 MiB (1,048,576 bytes) or less.

"Up to" can include or exclude the bound, and "MB" can mean 10^6 or 2^20 bytes.

> Weak: Use a port between 1024 and 2048.

> Precise: Use a port from 1024 to 2048, both included.

**The scope of "only".**

> Weak: Administrators can only delete archived records.

> Precise (one reading): Only administrators can delete archived records.

> Precise (the other reading): Administrators can delete archived records and no other records.

**The scope of "not" with "all".**

> Weak: All requests are not logged.

> Precise (one reading): Not every request is logged: requests to `/health` are not logged.

> Precise (the other reading): No request is logged.

**Inclusive or exclusive "or".**

> Weak: Users authenticate with a password or a hardware key.

> Precise: Users authenticate with a password, a hardware key, or both.

> Precise (the other reading): Users authenticate with exactly one of these: a password or a hardware key.

**A condition that floats between two statements.**

> Weak: Retry the transfer unless the error is `403` and notify the operator.

> Precise: If the error is `403`, do not retry the transfer. Notify the operator in all cases.

The weak sentence does not say whether the operator is notified on a `403` error. The precise text shows one reading; if the writer does not know which reading is meant, it is an open question.

**A vague quantity where a value exists.**

> Weak: The cache holds a large number of entries and evicts old ones soon after it is full.

> Precise: The cache holds at most 10,000 entries. When it is full, it evicts the least recently used entry before it adds a new one.

If the writer does not have the value, the precise text keeps the vague word and records an open question; it does not invent "10,000".

**"If" and "if and only if"; "one" and "at least one".**

> Weak: The job runs if the queue is not empty.

> Precise: The job runs if, and only if, the queue is not empty.

The weak sentence does not say whether the job can also run when the queue is empty.

The checks for P5 are in the [review checklist](review-checklist.md#p5-exact-quantity-and-logic).

---

## P6 The exact word

**Rule.** Choose the word with the right meaning, and only that meaning, in this context. Do not replace a precise word with an easier near-synonym (see the [trap list](near-synonym-traps.md)). Avoid a word that has two live senses in the same document. Use no idiom, metaphor, or slang where a plain statement exists, and no intensifier or hedge that carries no information. Expand an abbreviation at its first use when it is specific to the project or the field, or when it has two meanings. Do not expand a standard identifier that the reader of this text type knows (HTTP, TLS, JSON, API, URL, UTC, SQL). An abbreviation that is a glossary name keeps its glossary form. In a rewrite, an expansion comes from the original, the glossary, or the owner; an unknown abbreviation with no expansion becomes a term question (M3).

**Why it matters.** An easier word often means something weaker, stronger, or different. A metaphor or an idiom gives a reader with English as a second language, and a translation engine, a literal meaning that the writer did not intend.

**An easier near-synonym.**

> Original: The signature covers the header and the payload.

> Weak rewrite: The signature includes the header and the payload.

A signature is computed over bytes; it does not contain them. The rewrite changes what is signed.

**A word with two live senses.**

> Weak: Release the lock before the release is tagged.

> Precise: Remove the deployment lock before the release is tagged.

"Release" now has one sense in the sentence: the tagged version.

**A metaphor and an idiom.**

> Weak: The schema migration is a heavy lift, so we will kick it off after the freeze.

> Precise: The schema migration changes 40 tables and needs 6 hours of downtime, so it is planned to start after the change freeze ends on 2027-01-10.

(The values come from the migration plan. If the writer does not have them, they are open questions.)

**A hedge and an intensifier.**

> Weak: The patch basically fixes the leak and significantly improves stability.

> Precise: The patch fixes the memory leak in the 14 cases that we reproduced. Crash reports fell from 31 a week before the patch to 4 a week after it.

"Basically" hides the cases that the patch does not fix. "Significantly" has no number behind it.

**An abbreviation without its expansion.**

> Weak: Set the MTU to 9000 on both interfaces.

> Precise (in a guide for application developers): Set the maximum transmission unit (MTU) to 9000 bytes on both interfaces.

For network engineers, "MTU" is a standard identifier and needs no expansion; "9000 bytes" still needs its unit.

The checks for P6 are in the [review checklist](review-checklist.md#p6-the-exact-word).

---

## P7 Complete statements

**Rule.** Prose is written in full sentences, with their articles and their verbs. No telegraphic style in prose. A table cell or a list item can be a fragment when it has one reading. A comparison names both sides. A list item is parallel to the others.

P7 is about telegraphic prose whose missing words leave the force, the tense, or the actor open. A labelled fragment ("Exit criterion: the audit report is published", "Status: built") and a short verbless line used for emphasis in an argued text are complete statements when they have one reading.

**Why it matters.** A dropped article or verb leaves the reader to rebuild the sentence, and a reader with English as a second language can rebuild it wrong. A comparison with one side gives a number with no meaning.

**Telegraphic prose.**

> Weak: Config reloaded on SIGHUP, no restart needed.

> Precise: The service reloads its configuration when it receives `SIGHUP`, so a restart is not necessary.

**A fragment that is correct.**

| Feature | Status |
|---|---|
| Read replicas | Not supported |

The cell has one reading. A sentence ("Read replicas are not supported in this version.") adds words and no precision.

**A comparison with one side.**

> Weak: The new index is 40% faster.

> Precise: Queries on the new index finish 40% faster than on the old index (median latency, benchmark of 2026-09-02).

**List items that are not parallel.**

> Weak: The agent can: collect metrics; log forwarding; and it restarts failed services.

> Precise: The agent can collect metrics, forward logs, and restart failed services.

The checks for P7 are in the [review checklist](review-checklist.md#p7-complete-statements).

---

## P8 State what is known

**Rule.** Keep fact, requirement, assumption, and opinion apart. A figure of performance, capacity, reliability, cost, or market size has its source or its status (measured, estimated, target). A constant, a port, a status code, a limit, or a timeout that the text defines is a definition and needs no source. A claim that the text cannot support is marked as a claim or removed. P8 is the rule where precision matters most in white papers and plans.

**Why it matters.** A reader acts on a fact, plans around an estimate, and weighs an opinion. When the three look the same, the reader treats each one as a fact.

**A number with no source.**

> Weak: The system handles 10,000 requests per second.

> Precise (measured): In a load test on 2026-08-11 (4 nodes, 1 KB payloads), the system handled 10,000 requests per second with a 99th-percentile latency of 80 ms.

> Precise (target): The design target is 10,000 requests per second on 4 nodes. It has not been measured yet.

**A claim that the text cannot support.**

> Weak: The protocol eliminates fraud.

> Precise: The protocol lets any verifier detect a forged receipt. It does not prevent fraud by a party that holds a valid signing key.

**An assumption written as a fact.**

> Weak: Client clocks are synchronized.

> Precise: This design assumes that each client clock is within 2 s of UTC. If a client clock differs from UTC by more than 2 s, token validation fails.

**An opinion written as a fact.**

> Weak: A message queue is the right design for this workload.

> Precise: We recommend a message queue for this workload, because producers and consumers run at different rates and a consumer can be offline for at most one hour.

In a rewrite, each fact that these examples add (a test date, a load, a limit, a reason) needs an owner's fact first. Without it, the original text stays and becomes an open question (M3, M5).

The checks for P8 are in the [review checklist](review-checklist.md#p8-state-what-is-known).
