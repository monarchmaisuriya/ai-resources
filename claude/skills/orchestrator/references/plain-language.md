# Plain language: the detail behind core section 2.3

Core section 2.3 holds the rules for everything an agent writes: replies to M, questions, pages, plan and brief files, commit and PR text, code comments. This file holds the detail behind them. Read it, in full, when any of these applies:

- M asks to make a text clearer, simpler, less dense, or plain English, to rewrite it for a newcomer, or to check or score its readability.
- You write a document for other people: a plan, design doc, PR description, README, runbook, incident report, decision record, code comment, release notes, or a status update.
- The final pass in core section 2.3 finds a passage you cannot fix in one rewrite.

The reader is a software engineer who knows programming basics but not this system, its names, or its history. They read on a phone between other work. Every sentence must land on the first read.

Plain means simple words, not simple ideas. Keep every fact, number, caveat, and condition. Cut only words that carry nothing.

## Two modes

- **Writing mode** (the default): rewrite the text, then give the reader the rewritten version. Say in one line what kinds of changes were made.
- **Audit mode** (when asked to check, review, or score the text, or when the text is someone else's and no rewrite was asked for): change nothing. Return a table of the hard lines, worst first:

| Line | Problem | Rewrite |
| --- | --- | --- |
| <the line, quoted short> | <which rule below it breaks> | <the plain version> |

Close the audit with the count of lines flagged and the one change that would help most.

**Audit score.** Report flagged lines per 100 lines, so texts of different lengths compare: "14 lines flagged in 220 lines: 6.4 per 100". Count a line once, even when it breaks two rules. Count prose lines only: skip code, commands, quoted logs, and blank lines. Name the pattern that caused most flags (see Dense patterns below). The score compares versions of the same text; it is not a pass mark.

## Rules

### Words

- **Common words over formal ones:** use, not utilize; start, not initiate; help, not facilitate; about, not approximately; so, not therefore; now, not at this point in time.
- **Keep shared engineering terms.** Cache, queue, retry, index, race condition, idempotent, and the like are the reader's own words; do not explain them.
- **Define what is specific to this system** the first time it appears, in a few plain words: "`retry_budget` (how many retries a job may still use)".
- **One name per thing.** Do not call it a job, then a task, then a worker run.
- **Expand an acronym on first use,** unless every engineer knows it (HTTP, API, SQL).
- **Concrete over abstract:** "the import job writes 3 rows per contact", not "the ingestion layer has a multiplicative write pattern".

### Sentences

- **One idea per sentence,** about 25 words at most.
- **At most one clause inside another.** Split a sentence that nests two.
- **Active voice with a named actor:** "the scheduler drops the job", not "the job is dropped".
- **Positive form:** "keep the flag on", not "do not leave the flag not set".
- **The point first,** then the reason, then the detail.

### Order and shape

- **Example before definition.** Show a real case, then state the rule it follows.
- **The answer first,** then how you got there.
- **Short paragraphs:** five lines at most.
- **Lists for parallel items,** tables for comparisons, steps for sequences.
- **Numbers carry units** and what they compare against: "p95 latency 340 ms, up from 120 ms".

### Cut

- Preamble ("In this document we will..."), restating the question, hedges that add nothing ("it should be noted that", "basically", "simply"), and closing summaries that repeat the body.
- Words that sound precise but say nothing: "leverage", "robust", "seamless", "various", "in terms of".

### Keep the nuance

Short sentences must not turn into a choppy list that drops the links between ideas. Keep the words that carry logic: because, so, unless, only if, but, which means. If splitting a sentence loses a condition, keep the condition.

## Dense patterns and their rewrites

These six patterns cause most hard lines in engineering prose. In audit mode, name the pattern in the Problem column.

| Pattern | What you see | Rewrite |
| --- | --- | --- |
| Noun stack | "user session token refresh failure handling" | Unpack from the end: "how we handle a failed refresh of the user's session token" |
| Nominalisation (a verb turned into a noun) | "perform a validation of the input" | Use the verb: "validate the input" |
| Hidden actor | "the cache is invalidated" | Name who does it: "the deploy script clears the cache" |
| Stacked qualifiers | "may potentially in some cases cause occasional delays" | Keep one, made exact: "delays 1 request in 200 when the queue is full" |
| Undefined acronym | "check the DLQ for TTL expiries" | Expand once: "check the dead letter queue (DLQ, where failed messages go) for messages whose time to live ran out" |
| Wall of caveats | Three "however" and "note that" lines before the point | The point first, then the caveats as a short list, worst first |

Spot checks you can run on any draft:

- A noun stack is three or more nouns in a row with no preposition between them.
- A nominalisation often ends in -tion, -ment, or -ance and sits after "perform", "make", "do", or "carry out".
- A hidden actor is a "was", "is", or "be" plus a past participle, with no "by" and no subject.
- A stacked qualifier is two or more of may, might, could, potentially, possibly, some, occasionally in one clause.

## Shapes by document type

Each shape is the order of parts. The examples are short on purpose; the shape holds at any length.

### Pull request description

Shape: what changes for the user or caller, why, how to verify it, risks and rollback. No file-by-file tour; the diff already shows that.

- Before: "Refactored the notification module and updated various handlers to leverage the new dispatcher."
- After: "Push alerts now retry once on a timeout instead of failing. Why: 3% of alerts were lost to timeouts. Verify: `pytest tests/notify -k timeout`. Rollback: revert this PR; no data changes."

### Commit message

Shape: a subject line of no more than 50 characters in the imperative ("Add", "Fix"), a blank line, then a body that says why. Git uses the text up to the first blank line as the title in many places, so a long subject gets cut.

- Before: "fixed stuff in billing"
- After: "Round invoice totals after tax, not before" then a body line: "Rounding first lost up to 1 cent per line item on multi-line invoices."

No author names, no AI stamp (core rule 16).

### Incident report or postmortem

Shape: impact in numbers (who, how many, how long), timeline in the clock's own times, root cause as a causal chain, what stops it recurring, follow-ups with owners as roles. Describe systems and actions, not people (core rule 17).

- Before: "Due to an unforeseen interaction, some customers may have experienced degraded service."
- After: "From 14:02 to 14:39 UTC, 1,240 checkout requests failed with HTTP 503. The connection pool held 20 connections; a slow report query kept all 20 busy."

### Runbook step

Shape: one action per step, the exact command, the expected output, and what to do if the output differs. The reader is under stress; numbered steps only.

- Before: "Ensure the worker is healthy and restart if necessary."
- After: "3. Run `systemctl status sync-worker`. Expect `active (running)`. If it says `failed`, go to step 7."

### ADR (architecture decision record)

Shape: context (the forces, with numbers), decision (one sentence), options considered with why each lost, consequences (good and bad). Record what was decided and why, never who decided or when.

- Before: "After much discussion, the team felt Postgres was the better fit."
- After: "Decision: store events in Postgres. Reason: the expected volume is 2 million rows a month, well inside one node. Rejected: a separate event store, because it adds a second backup and failover path."

### README quickstart

Shape: one sentence on what it does, prerequisites with versions, copy-paste commands in order, and the output that proves it worked. Concepts come after the first success.

- Before: "To get started, you'll need to configure your environment appropriately."
- After: "Needs Node 20 or later. Run `npm install` then `npm run dev`. Expect `Listening on http://localhost:3000`."

### Code comment and docstring

Shape: a comment says why, or states a rule the code cannot show. A docstring says what the function returns, what it raises, and any unit or side effect. Never restate the code.

- Before: `# increment counter` above `retries += 1`
- After: `# The provider counts a timeout as a used attempt, so we count it too.`

### Error message

Shape: what failed, why (if known), and what the reader can do next. Name the input that failed.

- Before: "Invalid configuration."
- After: "Config key `retry_limit` is -1; it must be 0 or more. Set it in `settings.toml`."

### Log line

Shape: an event name a search can match, then key-value fields with units. One event per line; no prose that changes with each call.

- Before: "Something went wrong while processing, will try again later"
- After: `job_retry_scheduled job_id=8812 attempt=2 delay_ms=4000 reason=timeout`

### Release notes

Shape: grouped by what the reader must do: breaking changes and the action they need first, then new features, then fixes. Each line describes the effect on the user, not the internal change.

- Before: "Bumped serializer; refactored date handling."
- After: "Breaking: dates in API responses are now ISO 8601 with a time zone (`2026-03-01T10:00:00Z`). Update parsers that expect `03/01/2026`."

### Slack message or status update

Shape: the status or ask in the first line, then what changed since the last update, then the next update time or the decision needed. The reader sees the first line in a notification.

- Before: "Hey all, so we've been looking into the thing from this morning and there are a few angles..."
- After: "Checkout errors fixed at 14:39 UTC; no data lost. Cause: an exhausted connection pool. Next: a written report by Friday."

## Final pass

1. Read the text as the reader above would.
2. Find the two or three densest sentences and rewrite them.
3. Check that no fact, number, caveat, or condition was lost against the original.
4. Check that every term specific to this system is defined once.

## Limits

- Code, commands, log lines, error messages, and quoted text stay exactly as they are. The error message and log line shapes above apply to new ones you write in code, never to output you quote.
- Do not change meaning to make a sentence simpler. When the plain version would be less accurate, keep the accurate one and say why.
- Core section 2.3 wins where it differs from this file.
