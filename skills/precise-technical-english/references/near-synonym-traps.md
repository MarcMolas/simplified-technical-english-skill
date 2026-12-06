# Near-synonym traps

A near-synonym trap is a word pair that looks interchangeable and is not. The precise word is in the left column; the tempting replacement is in the middle; the right column states the difference. A writer meets these replacements when looking for an easier word, and a rewrite that makes one changes the meaning without a visible error (P6, M4).

Use the list to check word choices. When the glossary or the house rules of a document set define one of these words, their definition wins. Add the set's own status words, defined terms, and named parameters to the list before a sweep.

---

## Obligation and time

| Precise word | Tempting replacement | The difference |
|---|---|---|
| due | must, necessary | "Due" places an event in a schedule. "Must" places an obligation on a party, which a schedule does not state. |
| should | must | "Should" is a recommendation: a party can have a valid reason not to follow it. "Must" admits no exception. |
| shall | will, must | In a contract or a standard, "shall" binds a party, and the document's own use decides what "will" and "must" mean; keep each word as the document uses it. |
| may | can | "May" can grant a permission or state a possibility. "Can" states a capability or a possibility. Replacing one with the other picks a reading (P4). |
| will | must, shall | "Will" predicts or announces an event; in a requirement, it leaves the force open. "Must" states an obligation. |
| warrant, justify | require, is necessary | "Warrant" and "justify" give a reason to act. "Require" makes the action necessary. |
| enforce | make mandatory | "Enforce" makes parties comply with a rule that exists. "Make mandatory" creates the rule. |
| normative | mandatory | A normative text sets rules at every level of force, including recommendations and permissions. "Mandatory" covers obligations only. |
| binding | mandatory | "Binding" says that a text has legal or contractual force on its parties. "Mandatory" says that one action is required. |
| expected, probable | possible | "Expected" and "probable" say that the event is likely. "Possible" says only that it can happen. |
| ensure | check | "Ensure" makes a party responsible for the result. "Check" asks only for an inspection. |
| explicit | clear | "Explicit" means stated in words or done by a deliberate act ("explicit consent"). "Clear" means easy to understand. |
| permit | allow | "Permit" grants a permission. "Allow" can grant a permission or say that something is possible ("the design allows a second region"), so it can hide the force (P4). |
| compliant | compatible | "Compliant" says that something meets the requirements of a standard or a rule. "Compatible" says that it works with another product or version. |
| if | when | "If" states a condition that might not occur. "When" says that the event will occur and gives its time. |
| while | when | "While" covers a period during which a state lasts. "When" points to the moment of an event. |
| before | by | "Before 1 March" excludes 1 March. "By 1 March" includes it. |
| until | by | "Until" gives the end of a period during which a state lasts. "By" gives a deadline for an event. |

## Scope and quantity

| Precise word | Tempting replacement | The difference |
|---|---|---|
| several | some | "Several" is more than two and not many. "Some" can be read as one or two. A rewrite keeps "several"; if the number matters, it is an open question. |
| any | all | "If any node fails" is true when one node fails. "If all nodes fail" is true only when every node fails. |
| each | all | "Each" is distributive: the statement holds for every member taken alone. "All" can be collective: the statement can hold only for the members together. |
| bounded | small, limited | "Bounded" says that an upper limit exists. "Small" says something about the size. |
| between X and Y | (the phrase itself) | Readers differ on whether X and Y are included. Write "from X to Y, both included" or "more than X and less than Y". |
| up to N | (the phrase itself) | Readers differ on whether N is included. Write "N or fewer" or "fewer than N". |
| or | (the word itself) | "A or B" can permit both or only one. Write "A, B, or both" or "exactly one of A and B". |
| if and only if | if | "If" gives a sufficient condition. "If and only if" says that the condition is also necessary. |
| at least one | one | "At least one" permits more than one. "One" can be read as exactly one. |
| comprise, consist of | include | "Comprise" and "consist of" give the complete list of parts. "Include" can give a partial list. |
| final | last | "Final" means definitive, not to be changed. "Last" is a position in an order. |
| current | last, latest, newest | "Current" is the one in effect now. The latest one can be newer than the current one, for example a release that is not yet deployed. |
| exact, precise | accurate | "Exact" and "precise" describe how closely a value is stated or repeated. "Accurate" describes how close the value is to the true value. |
| accuracy | precision | Accuracy is closeness to the true value. Precision is closeness of repeated measurements to each other, or the number of significant digits. |

## State and status

| Precise word | Tempting replacement | The difference |
|---|---|---|
| durable, persistent | permanent | "Durable" and "persistent" mean that data survives a restart or a failure. "Permanent" means that the data is kept for all time. |
| stale | expired | "Stale" means older than its source, or older than an agreed age. "Expired" means past a stated end of validity. |
| interim, provisional | temporary | "Interim" and "provisional" name a state that a later, definitive one replaces. "Temporary" says only that the state will end. |
| placeholder | temporary value | A placeholder holds the place of a value that is not yet known. A temporary value is a real value, used for a time. |
| suspend | stop | "Suspend" pauses and can be reversed, and the state is kept. "Stop" says neither. |
| revoke | expire | "Revoke" means that a party ends the validity before its end date. "Expire" means that the validity ends at its stated time, with no action. |
| revoke | suspend | "Revoke" ends the validity for good. "Suspend" pauses the validity, and it can resume. |
| closed | completed | "Closed" is the state of an item, which can be closed without its work done (closed as a duplicate). "Completed" says that the work is done. |
| delivered | supplied, sent | "Delivered" says that the item reached the recipient. "Sent" says that the item left the sender. |
| deprecated | obsolete, retired, removed | "Deprecated" means that the item still works but is discouraged and planned for removal. "Retired" and "obsolete" mean that the item is no longer supported; "removed" means that it is no longer present. |
| failover | recovery | A failover moves the service to a standby component. Recovery restores the failed component or its data, and it can start after the failover ends. |
| failover | switchover | A failover follows a failure, often automatically. A switchover is a planned, controlled move to the standby. |
| restart | reboot | "Restart" starts a service or a process again. "Reboot" starts the whole machine or its operating system again. |
| provision | configure | "Provision" creates or allocates a resource: a server, an account, a volume. "Configure" sets the parameters of a resource that exists. |
| abort | cancel | "Abort" ends an operation at once, often after an error, and can leave the operation incomplete. "Cancel" is a request, usually from a user, to stop an operation in the way that the system defines. |
| idempotent | safe, read-only | An idempotent operation has the same effect when repeated as when done once. A safe or read-only operation changes nothing; a delete can be idempotent and is not safe. |
| concurrent | parallel, simultaneous | Concurrent tasks are in progress during overlapping periods, possibly in turns on one processor. Parallel tasks run at the same instant on separate resources; "simultaneous" says only that two events occur at the same time. |
| raw | (the word dropped) | "Raw data" is data as received, before any processing. Without "raw", a rule about the data also covers processed data. |

## Relations between parties

| Precise word | Tempting replacement | The difference |
|---|---|---|
| depend on, rely on | use | "Depend on" says that X fails or changes when Y does. "Use" says only that X calls or reads Y. |
| learn, observe | know | "Learn" and "observe" say that a party comes to know a fact through an event. "Know" says that the party has the fact, not how or when the party got it. |
| supervise | monitor | "Supervise" includes the authority to direct or stop. "Monitor" means to watch and report. |
| track | monitor | "Track" follows one identified item or person across events, which matters in privacy text. "Monitor" watches a system or a value. |
| independent | independently, separate | An independent party or audit has no relation of control or interest with the other party. "Independently" means separately, without coordination. |
| jointly | together | "Jointly" means that the parties act as one and each of them is needed. "Together" can mean at the same time or in the same place. |
| nobody, no party | no person | "No person" can be read as no human being, which leaves out organizations and systems. "Nobody" and "no party" include them. |
| analogous | equivalent | "Analogous" means similar in function or structure. "Equivalent" means equal in value or effect. |
| approve | authorize | "Approve" records that a party accepts a proposal, a change, or a document. "Authorize" gives a party the right to act; an approved change is not authorized to run unless the process says so. |
| notify | inform | "Notify" names a defined act: a message through a stated channel, often with a record and a time limit. "Inform" means to make a party aware by any means. |
| indemnify | be liable for, pay | "Indemnify" makes a party cover another party's losses from stated claims. "Be liable for" says that a party bears legal responsibility; "pay" says nothing about the cause or the scope. |

## Security and data terms

| Precise word | Tempting replacement | The difference |
|---|---|---|
| cover | include, contain | A signature covers the bytes that the signer signs, and an audit or a policy covers the scope that the audit or the policy applies to. "Include" and "contain" say that the item is a part of the signature, the audit, or the policy, which changes what is signed or audited. |
| verify | validate | Fields define the pair differently: in systems engineering, verification checks conformance to the requirements and validation checks fitness for the intended use; software prose has fixed collocations such as "verify a signature" and "validate input". Never swap one for the other in a rewrite; the glossary decides. |
| anonymous | pseudonymous | Anonymous data cannot be linked to a person. Pseudonymous data can, with additional information that is held apart. |
| guarantee | property | A guarantee is a commitment that holds under stated conditions. A property is a characteristic, and it can depend on conditions that are not stated. |
| pseudo-random | random | A pseudo-random sequence is computed from a seed, and anyone who has the seed can repeat the sequence. "Random" claims a source that nobody can predict or repeat. For keys and tokens, name the generator. |
| threat | risk | A threat is a possible cause of harm: an actor or an event. A risk combines the likelihood of the harm with its impact. |

---

## Words that a rewrite adds

These words and changes appear in a rewrite more often than in its original, because short sentences invite them. Each one states a relation or changes a scope. It is correct only when the original, or a recorded owner decision, states the same relation, in any words (M3).

| Added word or change | What it adds | Correct when the original has |
|---|---|---|
| then | A time order | "after", "once", "followed by", numbered steps |
| thus, therefore, so | A result | "so", "hence", "as a result", "which means" |
| because | A cause | "since", "as", "due to", a participle clause of cause, a colon that gives a reason |
| only | A restriction | "solely", "no other", "nothing but", "exclusively", a negative that restricts |
| must | An obligation | "shall", "is required", "has to", "is to", a requirement keyword |
| can | A capability or a possibility | "is able to", "it is possible that", an "-able" adjective. "Can" does not render a permission. |
| always | A universal claim in time | "every time", "at all times", "in each case" |
| all | A universal claim over a set | "all", "every", "without exception" |
| never | A universal negation in time | "at no time", "in no case", "not ... ever" |
| a status word ("specified", "approved", "built") | A status | The same status word, in its status sense |
| a named subject for a passive | An actor | The same actor, named at that place |
| "the" for "a", or the reverse | One specific item for any item, or the reverse | The same article |
| a plural for a singular, or the reverse | More than one item for one, or the reverse | The same grammatical number |
| a moved "not" | A different prohibition: "does not require X to sign" permits signing, and "requires X not to sign" forbids it | The negation on the same verb |

---

## How to use the list in a sweep

A sweep searches a rewrite for these traps: one document in the rewrite workflow of SKILL.md (step 8), or a whole document set. In the large document set workflow, it comes after the mechanical check of each chunk (`integrity.py`) and before the independent check, so that the reviewer reads the corrected text; see [meaning protection](meaning-protection.md#workflow-for-a-large-document-set). `sweep.py` does the search with the rules in `traps.tsv`, and with `--with-logic` also the broad rules of `traps-logic.tsv` on words of logic, bounds, and exceptions; their tab-separated columns are `id`, `direction`, `pattern`, `counter`, and `note` (see [`scripts/README.md`](../scripts/README.md)). The rule files and this list cover the same pairs as far as a pattern can find them; a pair that has no rule needs a project rule or a reading by hand. The script finds candidates; the writer, and then the reviewer, decide each one.

1. **Build the project rules.** Write the set's own status words, defined terms, named parameters, and the names not to use from the glossary as a project rule file in the same format, each with a note that says what to check. Pass it to `sweep.py` with `--rules`, together with `--rules traps.tsv` or with `--with-logic`, because a list of `--rules` files replaces the default.
2. **Read the forward entries.** `sweep.py` compares changed units: a stretch of changed sentences of the rewrite with the original sentences that it replaces, so an unchanged sentence elsewhere in the block neither hides nor licenses a word. A forward entry is a unit where the original has a precise word and the rewrite has it fewer times. Find how the rewrite said it, and compare the meaning with the right column of this list.
3. **Read the reverse entries.** A reverse entry is a unit where the rewrite has an added word more often than the original has it or one of its equivalents. Decide whether the rewrite added a time order, a result, a cause, a restriction, an obligation, a capability, or a status.
4. **Decide each entry in context.** Many entries need no change: "because" for the original's "since", "must" for "has to", "only" for "solely". An entry is a defect when the rewrite uses the weaker, stronger, or different word, or states a relation that the original does not.
5. **Correct with the smallest change,** usually the original word, and record each change: block, rule, original, rewrite before, rewrite after.
6. **Apply each decision to the whole set.** When a decision about a word changes, apply it to every chunk already done, before the independent check.
7. **Report the counts:** entries found, entries checked, entries changed, and entries left open with the reason.

To add a trap to this list, state both meanings in the right column. A pair without a stated difference is not a trap.
