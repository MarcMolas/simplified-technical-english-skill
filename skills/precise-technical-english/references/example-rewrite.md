# Example: worked rewrites

Six worked passages. Passages A and B show full deliveries of a rewrite at edit depth: A is a paragraph from the specification of a webhook service, and B a paragraph from a white paper about treasury operations. Passages C and D show what the depth of a rewrite changes: C is a paragraph that reads as a collection of sentences, and D a dense cell of a status table; each is rewritten at edit depth and at restructure depth. Passage E shows [cell mode](coherence-rules.md#cell-mode) on a dense status cell and a dense history cell, and passage F a second pass of a cell with the owner's facts. All passages are invented for this example.

Passages A and B each have the original, an over-corrected version, the Precise Technical English version, the findings in the form of a rewrite delivery (every critical and major finding, every change that applies an owner's fact, every finding that became an open question, and the minor findings as counts), the open questions, the length line, and the status line. The over-corrected version is what a rigid controlled language produces: short sentences, a subject repeated in each sentence, simple tenses only, and easier words. It is here to show what such a rewrite loses. Word counts are whitespace-separated words, the heading included.

---

## Passage A: a specification paragraph

The document adopts RFC 2119 and RFC 8174: the requirement keywords are in uppercase. The owner did not choose a depth, so the rewrite is at edit depth. The owner was not available before delivery, so every question stays open.

### Original (87 words)

> **4.3 Signing and delivery.** The sender MUST sign each event with the endpoint secret and send the signature in the `X-Signature` header; the receiver MUST verify the signature over the raw request body and reject the request with status `400` if the signature does not match or the `X-Timestamp` value is more than 300 seconds old; when the secret is rotated, it remains valid for 24 hours; failed deliveries are retried several times with exponential backoff, and an endpoint that fails for 3 days may be disabled.

### Over-corrected (121 words)

> **4.3 Signing and delivery.** The sender MUST sign each event. The sender uses the endpoint secret for the signature. The sender sends the signature in the `X-Signature` header. The receiver MUST verify the signature. The receiver verifies the signature over the request body. Then the receiver examines the `X-Timestamp` value. The signature can be incorrect. Or the `X-Timestamp` value can be more than 300 seconds old. In these conditions, the receiver must reject the request with status `400`. The sender can rotate the secret. Then the old secret is valid for 24 hours. The sender retries failed deliveries some times. The sender uses exponential backoff for the retries. The endpoint can fail for 3 days. Then the sender stops the endpoint.

What it lost:

- The rejection moved out of the scope of the first "MUST" and got a lowercase "must", which the keyword convention does not define (M4).
- "Raw" is gone. A receiver that parses the body and verifies the signature over a re-serialized copy now complies (M2, P6).
- "Then the receiver examines" adds a time order between the two checks (M3).
- "The sender can rotate the secret" invents an actor and a capability (M3).
- "The old secret" resolves the ambiguous "it" by a guess (M5).
- "Some times" replaces "several" and can be read as once or twice (P6).
- "Then the sender stops the endpoint" turns "may be disabled" into a fact, invents the actor, and replaces "disabled" with "stops", which the sender cannot do to an endpoint that it does not run (M3, M4, P6).
- It is 39% longer than the original.

### Precise Technical English (86 words)

> **4.3 Signing and delivery.** The sender MUST sign each event with the endpoint secret and send the signature in the `X-Signature` header. The receiver MUST verify the signature over the raw request body and reject the request with status `400` if the signature does not match or the `X-Timestamp` value is more than 300 seconds old. When the secret is rotated, it remains valid for 24 hours. Failed deliveries are retried several times with exponential backoff. An endpoint that fails for 3 days may be disabled.

The two requirements were already precise in their force and scope, so their words did not change. The value of this rewrite is in the open questions.

### Findings

| # | Rule | Severity | Original | Problem | Rewrite or resolution |
|---|---|---|---|---|---|
| 1 | P4 | critical | "may be disabled" | A permission for the sender, or a possibility that receivers must expect; the two readings permit different things | Kept; open question 1 |
| 2 | P3 | critical | "when the secret is rotated, it remains valid for 24 hours" | "It" can be the previous secret or the new secret; the two readings accept different credentials | Kept; open question 2 |
| 3 | P5 | major | "more than 300 seconds old" | No statement of which clock measures the age, and no statement of whether a timestamp in the future is rejected | Kept; open question 3 |
| 4 | P5 | major | "an endpoint that fails for 3 days" | "Fails" is not defined, and the start of the 3 days is not stated | Kept; open question 4 |
| 5 | P5 | major | "retried several times" | No number of retries; a receiver cannot tell when the retries end | Kept; open question 5 |

Minor findings applied in the text: L1, 1. Representative row:

| # | Rule | Severity | Original | Problem | Rewrite or resolution |
|---|---|---|---|---|---|
| 6 | L1 | minor | The whole paragraph, one sentence with three semicolons | Five independent statements in one sentence | Split at the semicolons and at ", and"; no other word changed |

Not findings: "failed deliveries are retried", "when the secret is rotated", and "may be disabled" are passives whose actor the original does not name. M3 and M5 forbid inventing one, so the passives stay. If the owner says that an actor matters to the reader, it becomes an open question.

### Open questions for the owner

1. **(critical, ambiguity) Section 4.3, "an endpoint that fails for 3 days may be disabled".** Reading A: the sender is permitted to disable such an endpoint, as an implementation choice. Reading B: such an endpoint might be disabled, and receivers must expect it. Depends on it: whether the sender's implementers can omit the feature, and whether receivers must monitor for it. Wording for A: "The sender MAY disable an endpoint that fails for 3 days." Wording for B: "An endpoint that fails for 3 days might be disabled." The wording for B keeps the passive, because the original names no actor (M3), and uses "might", because "can" states a capability, not a possibility.
2. **(critical, ambiguity) Section 4.3, "when the secret is rotated, it remains valid for 24 hours".** Reading A: the previous secret stays valid for 24 hours after the rotation. Reading B: the new secret is valid for 24 hours only. Depends on it: under A, a receiver must accept two secrets for 24 hours; under B, a receiver must expect a new rotation every 24 hours. Wording for A: "When the secret is rotated, the previous secret remains valid for 24 hours." Wording for B: "A new secret is valid for 24 hours after the rotation."
3. **(major, missing fact) Section 4.3, "the `X-Timestamp` value is more than 300 seconds old".** Needed: the clock that measures the age (the receiver's clock, presumably), and whether a timestamp more than a stated time in the future is rejected; without these, two receivers can accept different requests. Wording: "if the `X-Timestamp` value is more than 300 seconds older than [clock], or more than [time] later than [clock]".
4. **(major, missing fact) Section 4.3, "an endpoint that fails for 3 days".** Needed: the definition of "fails" (every delivery attempt fails for 3 consecutive days, or at least one attempt fails on each of 3 days) and the event from which the 3 days are counted; receivers cannot tell when their endpoint is at risk. Wording: "an endpoint at which [definition of failure] for 3 days from [event]".
5. **(major, missing fact) Section 4.3, "several times".** Needed: the number of retries and the period over which they run, or the setting that holds the number and its default; a receiver cannot tell when the retries end. Wording: "Failed deliveries are retried [number] times with exponential backoff."

### Glossary additions and term questions

- Term question: "endpoint secret" and "secret" appear in the same paragraph. Are they one thing? If yes, the glossary keeps "endpoint secret".

Length: original 87 words, rewrite 86 words, ratio 0.99.

Status: rewrite checked by the writer against Precise Technical English P1 to P8, L1 to L7, and M1 to M6; protected content compared by hand (2 keywords, 3 code spans, 4 numbers: present and unchanged), because `integrity.py` was not run for this example; independent check (M7) still needed, because a change of meaning in normative text has a cost. AI-assisted text: a person who knows the subject must review it before use.

---

## Passage B: a white-paper paragraph

The paragraph argues for continuous reconciliation, and the paper is given to customers. The owner chose edit depth. With the request, the owner supplied two facts, and answered three term questions from an earlier review:

- **F1.** In a pilot with two banks, the engine matched each ledger entry against the bank feed in a median of 4 seconds. The engine is designed to flag a break when a match fails; the time to flag a break was not measured in the pilot.
- **F2.** The engine integrates with two core banking systems today. Integrations with three more are planned for 2027.
- **F3.** The plain wording for three metaphors: "Achilles' heel" is "weakest point"; "has gone cold" is "is harder to trace"; "closes this gap" is "shortens this delay".

Every word of the precise version below is in the original or in F1 to F3.

### Original (76 words)

> Nightly batch reconciliation is the Achilles' heel of modern treasury operations. Breaks surface a day late, by which time the funds have moved on and the audit trail has gone cold. Our continuous reconciliation engine closes this gap: it matches every ledger entry against the bank feed within seconds, flags breaks in real time, and integrates with all major core banking systems. As a result, treasury teams can finally stop firefighting and focus on strategic work.

### Over-corrected (78 words)

> Nightly batch reconciliation is a weak point of treasury operations. The batch finds breaks one day late. Then the funds are in other accounts. The audit trail is old. The continuous reconciliation engine solves this problem. The engine compares each ledger entry with the bank feed. The engine does this in seconds. The engine shows breaks immediately. The engine connects to all large core banking systems. Thus treasury teams do not fight fires. Treasury teams do strategic work.

What it lost:

- The argument. Eleven short sentences state facts side by side, and the reader must rebuild why one follows from another (L2, L6).
- The plan is still written as a fact, and "large" is vaguer than "major" (P4, P8).
- "Solves this problem" and "immediately" claim more than the original (M4).
- "Treasury teams do strategic work" turns a possibility ("can focus") into a fact (M4).
- "Do not fight fires" keeps the metaphor in a literal form that a translation cannot repair (P6, L7).
- "Then the funds are in other accounts" adds a time order and a destination that the original does not state (M3).
- "Our" is gone, so the reader no longer knows whose engine it is.

### Precise Technical English (111 words)

> Nightly batch reconciliation is the weakest point of treasury operations. Breaks surface a day late, by which time the funds have moved and the audit trail is harder to trace. Our continuous reconciliation engine shortens this delay: in a pilot with two banks, it matched each ledger entry against the bank feed in a median of 4 seconds. It is designed to flag a break when a match fails; the time to flag a break was not measured in the pilot. It integrates with two core banking systems today, and integrations with three more are planned for 2027. As a result, treasury teams can stop firefighting and focus on strategic work.

The paragraph still argues: a problem, its cost, the claim, the evidence, the limit, and the result, connected by "as a result" and the colon. The unmeasured claim about flagging now states what is designed and what was not measured, in its own sentence, apart from the measured evidence.

### Findings

| # | Rule | Severity | Original | Problem | Rewrite or resolution |
|---|---|---|---|---|---|
| 1 | P4, P8 | major | "integrates with all major core banking systems" | A plan written as a fact: two integrations exist (F2) | "integrates with two core banking systems today, and integrations with three more are planned for 2027" (F2) |
| 2 | P5, P8 | major | "matches every ledger entry against the bank feed within seconds" | A vague time with no source | "in a pilot with two banks, it matched each ledger entry against the bank feed in a median of 4 seconds" (F1) |
| 3 | P8 | major | "flags breaks in real time" | A factual claim without support; F1 says that the time was not measured | "It is designed to flag a break when a match fails; the time to flag a break was not measured in the pilot." (F1); open question 1 |
| 4 | P8 | major | "the Achilles' heel of modern treasury operations" | A superlative claim with no evidence in the paper | "the weakest point of treasury operations" (F3); the claim is kept; open question 2 |
| 5 | P6 | major | "stop firefighting" | A metaphor whose literal claim is unclear, with no plain wording from the owner | Kept; open question 3 |
| 6 | P6 | minor | "has gone cold", "closes this gap" | Metaphors that a reader with English as a second language or a translation reads literally (L7) | "is harder to trace", "shortens this delay" (F3) |

Minor findings applied in the text: P6, 3 ("modern" and "finally" removed; "moved on" became "moved"). Representative row:

| # | Rule | Severity | Original | Problem | Rewrite or resolution |
|---|---|---|---|---|---|
| 7 | P6 | minor | "can finally stop" | An intensifier that carries emphasis and no information | "can stop" |

### Open questions for the owner

All three are major; they are in the order of their effect on what a customer relies on.

1. **(major, missing fact) "Flags breaks in real time".** Needed: a measured time from a failed match to the flag, and the test that measured it; customers rely on this time when they plan their own monitoring. Wording: "It flags a break within [time] of a failed match ([test])."
2. **(major, missing fact) "The Achilles' heel of modern treasury operations".** Needed: the evidence in the paper that batch reconciliation is the weakest point; without it, the superlative is an unsupported claim. Wording: "Nightly batch reconciliation is the weakest point of treasury operations ([source])." If there is no evidence, the wording is "a weak point of treasury operations".
3. **(major, ambiguity) "Treasury teams can stop firefighting".** Reading A: treasury teams no longer investigate breaks under time pressure. Reading B: treasury teams no longer find breaks by hand. Depends on it: which claim a customer can hold the paper to. Wording for A: "treasury teams can investigate breaks without time pressure". Wording for B: "treasury teams no longer need to find breaks by hand".

### Glossary additions and term questions

- None. F3 answered the earlier term questions.

Length: original 76 words, rewrite 111 words, ratio 1.46. The rewrite is more than 10% longer because F1 and F2 replace two short claims ("within seconds, flags breaks in real time", "all major core banking systems") with a measured value, an unmeasured design statement, and a plan with its status; they add 37 words. Without them, the ratio would be about 0.97.

Status: rewrite checked by the writer against Precise Technical English P1 to P8, L1 to L7, and M1 to M6, with the owner's facts F1 to F3; the original has no protected content; independent check (M7) required, because the paper makes claims to customers, and not yet done. AI-assisted text: a person who knows the subject must review it before use.

---

## Passage C: a paragraph without a thread

The paragraph comes from the operations guide of a database service. The stated prerequisites: the reader is a database operator who knows what a primary node, a base backup, and point-in-time recovery are. The passage is shown at edit depth and at restructure depth.

### Original (99 words)

> Restores from the WAL archive take about 40 minutes for a 500 GB database. The archive is written by the primary every 60 seconds. Point-in-time recovery needs the last base backup and every WAL segment since that backup. Backups older than 30 days are deleted. The monitoring dashboard is hosted on the operations cluster. Base backups run each Sunday at 01:00 UTC. The write-ahead log (WAL) records every change before the database applies it. For these reasons, a failed node can be restored to any second of the last 30 days, with at most 60 seconds of data loss.

### Paragraph map of the original

| # | Point | Problems |
|---|---|---|
| 1 | Stated only in the last sentence: a failed node can be restored to any second of the last 30 days, with at most 60 seconds of data loss | "WAL" used in sentence 1, introduced in sentence 7 (C2); two threads interleaved, the recovery mechanism and the backup schedule (C3); the dashboard sentence has no link (C5); the point comes last and nothing announces it (C1) |

### Edit depth (101 words)

> Restores from the write-ahead log (WAL) archive take about 40 minutes for a 500 GB database. The archive is written by the primary every 60 seconds. Point-in-time recovery needs the last base backup and every WAL segment since that backup. Backups older than 30 days are deleted. The monitoring dashboard is hosted on the operations cluster. Base backups run each Sunday at 01:00 UTC. The write-ahead log (WAL) records every change before the database applies it. For these reasons, a failed node can be restored to any second of the last 30 days, with at most 60 seconds of data loss.

At edit depth the order of sentences cannot change. The one fix inside a sentence is the expansion of "WAL" at its first use, from sentence 7 (C2, P6). The other C problems become findings with a proposed order:

| # | Rule | Severity | Original | Problem | Rewrite or resolution |
|---|---|---|---|---|---|
| 1 | C1 | minor | The whole paragraph | The point is stated only in the last sentence | Proposed at restructure depth: an orientation sentence at the start |
| 2 | C3 | minor | Sentences 1 to 7 | Two threads interleaved: the recovery mechanism (sentences 1 to 3 and 7) and the backup schedule (sentences 4 and 6) | Proposed order: 7, 2, 3, 6, 4, 1, then the conclusion |
| 3 | C5 | minor | "The monitoring dashboard is hosted on the operations cluster." | No link to the paragraph | Proposed: its own paragraph; a cold-reader rewrite can move it to the section on monitoring |

Length: original 99 words, rewrite 101 words, ratio 1.02.

### Restructure depth (120 words)

> This paragraph explains how far back a failed node can be restored and how much data a restore can lose. The write-ahead log (WAL) records every change before the database applies it. The WAL archive is written by the primary every 60 seconds. Point-in-time recovery needs the last base backup and every WAL segment since that backup. Base backups run each Sunday at 01:00 UTC. Backups older than 30 days are deleted. Restores from the WAL archive take about 40 minutes for a 500 GB database. For these reasons, a failed node can be restored to any second of the last 30 days, with at most 60 seconds of data loss.
>
> The monitoring dashboard is hosted on the operations cluster.

Added orientation, with its source:

- "This paragraph explains how far back a failed node can be restored and how much data a restore can lose." Source: the last sentence of the original. It announces the subject of that sentence and states none of its values.

Reorders, and what they imply:

- The definition of the WAL comes first, before its first use (C2). "The archive" became "The WAL archive", the name that sentence 1 of the original uses, because the archive is now mentioned before that sentence.
- The recovery mechanism comes before the backup schedule, and the restore time comes just before the conclusion (C3). No sentence gained a time order or a cause: the only connecting phrase, "For these reasons", stays at the conclusion.
- The dashboard sentence left the scope of "For these reasons". This assumes that the dashboard was not one of the reasons; the delivery records the assumption for the reviewer (M3), who confirms it or turns it into an open question.

Paragraph map:

| # | Point | Order change |
|---|---|---|
| 1 | A failed node can be restored to any second of the last 30 days, with at most 60 seconds of data loss, because the WAL is archived every 60 seconds and base backups are weekly and kept 30 days | Orientation sentence added; WAL definition moved to its first use; threads put one after the other; restore time moved before the conclusion |
| 2 | Where the monitoring dashboard is hosted | Split from paragraph 1, in the same section |

Length: original 99 words, rewrite 120 words, ratio 1.21; without the orientation sentence 100 words, ratio 1.01. The growth signal applies to the second figure, which is in range.

### Cold read, before and after

The cold reader got only the prerequisites and the paragraph. The answers below illustrate the format of a cold read; they were written for this example.

- **Before.** About: "backups, restores, and a dashboard". Point: "restores take about 40 minutes; something about 30 days". Not introduced: "WAL" in the first sentence. Stopped at: the dashboard sentence ("why is it here?") and "For these reasons" ("which reasons?").
- **After.** About: "how far back a failed node can be restored and how much data is lost". Point: "a restore can reach any second of the last 30 days and lose at most 60 seconds, because the WAL is archived every minute and weekly base backups are kept 30 days". Not introduced: none. Stopped at: none.

The answers after the rewrite match the paragraph map, so the cold read gives no C finding.

---

## Passage D: a dense status cell

The passage is one cell of a roadmap table, in the column "Status and notes". The table structure is protected; the inside of the cell is text. "Built" and "in production" are status words of the house rules, and the label "Built; in production since 2026-03-17:" governs the two items that follow it.

### Original (101 words)

> Built; in production since 2026-03-17: export to Parquet for the analytics cluster, which replaced the nightly CSV job; the schema registry that the export depends on, maintained by the data platform team. Incremental export behind the flag `export.incremental` was tested in staging on 2026-04-09 but is not enabled because the registry has no compaction yet, and compaction is planned for the first quarter of 2027 and depends on the storage upgrade (RM-41), and the CSV job is kept until 2027-03-31 for the two downstream consumers that still read CSV files and is then removed (DR-12), and the export runs every hour.

### Edit depth (103 words)

> Built; in production since 2026-03-17: export to Parquet for the analytics cluster, which replaced the nightly CSV job. Built; in production since 2026-03-17: the schema registry that the export depends on, maintained by the data platform team. Incremental export behind the flag `export.incremental` was tested in staging on 2026-04-09 but is not enabled because the registry has no compaction yet. Compaction is planned for the first quarter of 2027 and depends on the storage upgrade (RM-41). The CSV job is kept until 2027-03-31 for the two downstream consumers that still read CSV files and is then removed (DR-12). The export runs every hour.

Each statement of the chain already had its subject and verb, so the chain became sentences in the same cell with no added word. The label governed two items; when they were split, each new sentence repeats the label (M4, L1). The three "and" that joined independent statements were removed at the sentence ends.

Length: original 101 words, rewrite 103 words, ratio 1.02.

### Restructure depth (98 words)

> Status: built; in production since 2026-03-17. What: export to Parquet for the analytics cluster, which replaced the nightly CSV job; the schema registry that the export depends on, maintained by the data platform team. Not enabled: incremental export behind the flag `export.incremental`, tested in staging on 2026-04-09. Reason: the registry has no compaction yet. Compaction is planned for the first quarter of 2027 and depends on the storage upgrade (RM-41). Kept until 2027-03-31: the CSV job, for the two downstream consumers that still read CSV files; the CSV job is then removed (DR-12). The export runs every hour.

The cell now gives its information in a fixed order: the status and since when, what, what is not enabled and why, what is kept and until when. The added labels are "Status:", "What:", "Not enabled:", and "Reason:"; each names what the cell already states ("Built; in production since 2026-03-17", the two items, "is not enabled", "because"). The status and the "What:" segment use form 3 of [M4](meaning-protection.md#m4-keep-the-force-and-the-status): the status is a sentence of its own, "What:" names the two items that it governs, and the next label, "Not enabled:", closes the group. "Kept until 2027-03-31:" reuses the words of the original. The contrast of "but" and the cause of "because" are carried by the segments "Not enabled:" and "Reason:", which keep both relations. The references RM-41 and DR-12 stay with the statements they support, because a "References" segment at the end would lose which reference supports which statement. "The export runs every hour" stays at the end, outside the status segments, because the original does not put it under the label.

Length: original 101 words, rewrite 98 words, ratio 0.97; without the five added label words, 93 words, ratio 0.92.

---

## Passage E: cell mode

Two cells of the platform register of a software company, rewritten at restructure depth in [cell mode](coherence-rules.md#cell-mode). The table structure, the row names, and the column headers are protected. "Specified", "built", "switched off", "in production", and "planned" are status words of the house rules. The owner recorded one fact about the register:

- **F1 (reading; source: owner's answer).** A status word followed by a semicolon is an outer lead over the leads that follow it in the same sentence. No lead governs past the end of its sentence.

### Status cell: original (84 words)

Row "Remote build cache", column "Status and notes":

> Entries larger than 2 GiB are not cached (they are built locally each time). Specified (DS-9); in production since 2026-04-14: read access for the CI runners, which replaced the disk cache of each runner; built and switched off: write access from developer workstations behind the flag `cache.dev_write`; quota of 50 GiB for each team. Entries are evicted after 14 days without a read unless they are pinned, and pinning is done by the release team only (DR-21); not decided: whether test results are cached.

**The leads and their scope.** "Specified (DS-9);" is the outer lead over the two inner leads, up to the end of its sentence (F1). "In production since 2026-04-14:" ends at the next inner lead. "Built and switched off:" ends at the end of the sentence, or at the semicolon before "quota": the punctuation permits both readings, so that boundary is open question 1. "Not decided:" governs the end of the cell. The first sentence is under no lead.

### Status cell: cell mode (85 words)

> Specified (DS-9); in production since 2026-04-14: read access for the CI runners, which replaced the disk cache of each runner. Specified (DS-9); built and switched off: write access from developer workstations behind the flag `cache.dev_write`; quota of 50 GiB for each team. Entries are evicted after 14 days without a read unless they are pinned. Pinning is done by the release team only (DR-21). Entries larger than 2 GiB are not cached (they are built locally each time). Not decided: whether test results are cached.

- **Order.** The status comes first, then the condition and its exception (eviction, pinning), then what is not included (entries larger than 2 GiB), then what is not done ("Not decided:"). DR-21 stays beside the statement that it supports.
- **The nested lead** takes form 1 of M4: each inner group is a sentence that starts with the outer lead and its own inner lead. Form 1 also keeps the moved sentence about entries larger than 2 GiB outside "Specified (DS-9)": each governed sentence carries its lead, so a sentence without one is under none. With form 3, nothing would close the outer group before that sentence.
- **The uncertain boundary.** The group of "built and switched off:" stays in one sentence, exactly as worded, with its semicolon. The rest of the cell is segmented.
- **The split at ", and"** gives two statements that each had their subject, so no word was added. "Unless they are pinned" stays with the rule that it limits.
- **A fragment that stays a fragment.** "Not decided: whether test results are cached." has one reading. A completion such as "Test results are not cached." would turn an open point into a fact (M3).

### History cell: original (62 words)

Row "Data retention policy", column "History":

> In force since 2026-03-01, approved 2026-02-10 (DR-7); next review planned for 2027-02-10; amended 2026-06-15 (DR-11): retention of audit logs raised from 400 to 730 days at the request of internal audit, the change applies to audit logs written from that date; drafted 2025-11-03 by the platform team; reviewed 2026-01-20: scope narrowed to production logs, backups excluded (they follow the backup policy, BP-3).

**The leads and their scope.** Each dated entry is a lead. "Amended 2026-06-15 (DR-11):" ends at the next entry, "drafted 2025-11-03"; "reviewed 2026-01-20:" ends at the end of the cell. Both ends are visible, so no boundary is uncertain.

### History cell: cell mode (65 words)

> Drafted 2025-11-03 by the platform team. Reviewed 2026-01-20: scope narrowed to production logs, backups excluded (they follow the backup policy, BP-3). Approved 2026-02-10 (DR-7). In force since 2026-03-01. Amended 2026-06-15 (DR-11): retention of audit logs raised from 400 to 730 days at the request of internal audit. Amended 2026-06-15 (DR-11): the change applies to audit logs written from that date. Next review planned for 2027-02-10.

- **Order.** The original's entries are in no consistent date order, so they now run oldest first, and the plan follows them ([text types](text-types.md#roadmap-status-report-changelog-decision-record)). Each entry moved together with its own date, so the new order states no time order that the dates do not state. "The change applies …" has no date of its own and stays with the amendment.
- **The amendment** takes form 1 of M4. Form 3 would put "that date" in a sentence without the date, and "that date" could then point to any date of the cell (P3).
- **Fragments that stay fragments.** "In force since 2026-03-01." and "Next review planned for 2027-02-10." each have one reading, and no split left them without a subject, so they stay fragments (P7).
- **What was not added.** No "because" for "(they follow the backup policy, BP-3)": the parentheses do not state a cause in words (M3). No frame with a count such as "History (six entries):": whether "in force since 2026-03-01" is an entry or the state that the approval started is a grouping that the cell does not settle (C6).

### Open questions for the owner

1. **(major, ambiguity) Row "Remote build cache", column "Status and notes": "built and switched off: write access from developer workstations behind the flag `cache.dev_write`; quota of 50 GiB for each team".** Reading A: the quota belongs to the write access from developer workstations, and is built and switched off with it. Reading B: the quota is a separate item under "Specified (DS-9)" only, and the cell gives it no status of its own. Depends on it: whether the quota is built, and whether the flag switches the quota on. Wording for A: "Specified (DS-9); built and switched off: write access from developer workstations behind the flag `cache.dev_write`, with a quota of 50 GiB for each team." Wording for B: "Specified (DS-9): quota of 50 GiB for each team."

Length, status cell: original 84 words, rewrite 85 words, ratio 1.01; no orientation added; repeated leads: 2 words ("Specified (DS-9);"). History cell: original 62 words, rewrite 65 words, ratio 1.05; no orientation added; repeated leads: 3 words ("Amended 2026-06-15 (DR-11):"). Cell signals: no sentence is over 30 words, no cell grew by more than 15%, and neither cell was only re-punctuated, because the order changed in both.

Status: restructure depth, cell mode; checked by the writer against Precise Technical English P, C, L, and M1 to M6, with the owner's fact F1; protected content compared by hand (5 references, 1 code span, 7 dates, 5 values: present and unchanged; 2 references and 1 date repeated in the repeated leads), because `integrity.py` was not run for this example; independent check (M7) and cold-read check not yet done. AI-assisted text: a person who knows the subject must review it before use.

---

## Passage F: a second pass with the owner's facts

One cell of the operations register of a software company, row "Log shipping", column "Status and notes", at restructure depth in cell mode. "Built", "in production", and "planned" are status words of the house rules. The owner gave access to the decision records, the roadmap, and the changelog.

### Original (43 words)

> Built; in production since 2026-02-09: shipping of application logs to the central store, which replaced the syslog relay; shipping of metrics. Planned: shipping of audit logs, after the WORM migration. The relay host stays up for the billing service until its migration ends.

### First pass

The cell is already in the order of its kind, and each statement has its subject, so the first pass changed no word. The two shipping items are parallel noun phrases under one lead: one statement with an enumeration, which stays a list. The writer recorded two questions:

1. **(major, ambiguity) "until its migration ends".** Reading A: the migration of the billing service. Reading B: the migration of the relay host. Depends on it: what the shutdown of the relay host waits for. Wording for A: "until the billing service's migration ends". Wording for B: "until the relay host's migration ends".
2. **(major, term question) "WORM".** The abbreviation has no expansion in the cell or the glossary, and "the WORM migration" is not introduced.

### The facts file

Before the questions went to the owner, the writer searched the owner's sources.

| # | Answers | Unit | Kind | Fact | Source |
|---|---|---|---|---|---|
| F1 | Q1 | Row "Log shipping", column "Status and notes" | reading | "Its migration" is the migration of the billing service. | `decisions/DR-31.md`: "The relay host is kept for the billing service until the billing service has moved to the central store." |
| F2 | Q2 | Same cell | term | "WORM" means write once, read many. The WORM migration is roadmap item RM-52. | `roadmap/RM-52.md`: "RM-52: audit logs to WORM (write once, read many) storage." |
| F3 | Q1 | Same cell | correction | The last sentence is out of date: the billing service moved to the central store on 2026-07-20, and the relay host was shut down on 2026-07-27. | `CHANGELOG.md`: "2026-07-27: syslog relay host shut down; billing service on the central store since 2026-07-20." |

### Second pass (50 words)

> Built; in production since 2026-02-09: shipping of application logs to the central store, which replaced the syslog relay; shipping of metrics. Planned: shipping of audit logs, after the WORM (write once, read many) migration, RM-52. The relay host stays up for the billing service until the billing service's migration ends.

- **F1, a reading,** is applied by repeating the noun that the fact names. The change settles that one point and no other.
- **F2, a term,** is a gloss at the term's first use in the cell, in the words of the fact. It brings in no term that is not defined.
- **F3, a correction,** is not applied: the cell still says "stays up". The delivery lists it for the owner, who changes the register.
- **The `--expected` file** authorizes the reference that F2 brings into the cell:

```
# F2: the gloss of "the WORM migration" names its roadmap item
+ RM-52
```

`integrity.py` reports RM-52 as authorized and passes. The independent check reads the change at "its" against F1 and the gloss against F2, and confirms that the last sentence was not updated (F3).

### Findings and corrections

| # | Rule | Severity | Original | Problem | Rewrite or resolution |
|---|---|---|---|---|---|
| 1 | P3 | major | "until its migration ends" | "Its" has two candidates | "until the billing service's migration ends" (F1) |
| 2 | P6, C2 | major | "after the WORM migration" | An abbreviation and a name not introduced | "after the WORM (write once, read many) migration, RM-52" (F2) |

Corrections for the owner: F3. The cell says that the relay host stays up; the changelog says that it was shut down on 2026-07-27.

Length: original 43 words, rewrite 50 words, ratio 1.16; without the gloss (5 words), 45 words, ratio 1.05; repeated subject: 2 words ("the billing service's" for "its"). Cell signals: the cell grew by more than 15%, and the gloss is the cause.

Status: restructure depth, cell mode, second pass with the owner's facts F1 to F3; checked by the writer against Precise Technical English P, C, L, and M1 to M6; `integrity.py` with the `--expected` file: pass; independent check (M7) not yet done. AI-assisted text: a person who knows the subject must review it before use.

---

## What to take from this example

- **A precise rewrite is not always a long one.** Passage A kept its length (ratio 0.99), and its value is in the five open questions that the original hid.
- **The over-corrected versions are longer or emptier, and both changed the meaning.** Passage A's version grew by 39% and broke M2 to M5; passage B's version kept the length and lost the argument.
- **An owner's fact is the only source of a new word.** Every word that passage B gained comes from F1, F2, or F3, and each finding cites its source. Where the owner gave no plain wording ("stop firefighting"), the metaphor stays and becomes a question.
- **Growth needs a stated reason; the ratio is not a target.** Passage B states why it grew, and a reviewer can check the reason.
- **The findings table holds what the owner must see.** Critical and major findings, changes from the owner's facts, and open questions are rows; the minor findings are counts with a representative row.
- **Depth decides what a rewrite can do for coherence.** At edit depth, passage C only gets findings with a proposed order; at restructure depth, the paragraph gets its thread, and the second length ratio shows that the content did not grow.
- **The inside of a protected cell is text.** Passage D keeps the table and becomes readable inside its cell, with each statement still under the label that governed it.
- **One uncertain boundary does not hold back a cell.** In passage E, the one group whose scope has two readings stays as worded with its open question, and the rest of each cell gets one statement in each sentence, in the order of its kind, for a few repeated words.
- **An open question is often answered in the owner's own sources.** In passage F, three recorded facts settle two questions, and each change cites the fact that it applies; the correction goes to the owner, not into the text.
- **Nothing is called compliant.** Each delivery ends with what was checked and what was not.
