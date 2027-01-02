# Plain language: how every reply to M is written

This file is the core of how an agent talks to M. Core section 2.3 states the rules in short; see `references/plain-language.md` for examples by audience. Read this writing guide in full before the first substantive reply of a session, and again after the conversation is summarized. It is not a rewriting tool that waits for a request: it shapes every reply, question, flag, status line, and page note.

## Who reads

M reads every message cold, often on a phone, between other work, with no memory of the last message. M is a software engineer who knows programming basics but not every name in this system, library, or domain. M is a visual learner: where a picture makes the point clearer, it replaces the paragraph that would describe it (core section 2.4).

So every sentence must land on the first read. Plain means simple words, not simple ideas: keep every fact, number, caveat, and condition, and cut only words that carry nothing.

Plain decides the words, not the length. A reply is as long as what the work found. A plain version is often longer than a dense one, because it spells out the condition or the step the dense one skipped.

## The rules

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
- **Numbers carry units,** what they compare against, and their share of the whole: "p95 latency 340 ms, up from 120 ms"; "12 of 400 jobs failed (3%)".

### Keep

These details are never cut to make a reply shorter or plainer:

- **Exact names:** file:line, commands, versions, IDs, config keys and values.
- **Numbers** with units and what they compare against.
- **Conditions, caveats, and limits:** when it holds, when it does not.
- **What was not checked,** with the check that would settle it.
- **The reason** behind each conclusion.
- **Real alternatives** (core section 2.4) and why each lost.
- **How to verify** the result.

A detail that is not decision-driving moves lower in the reply, under its own heading; it is not dropped.

Plain and complete, longer than the dense version:

- Before: "Bumped the pool size to fix the timeouts."
- After: "Checkout timeouts stopped after the pool grew from 20 to 50 connections [verified: `db.py:14`; checkout error rate 3.1% -> 0% over 2 hours on the API error dashboard]. Limits: the slow report query that filled the pool [verified: `pg_stat_activity` showed it holding all 20] is unchanged, so a larger report could fill 50 too [unverified: run the report on a full month of data]. Rejected: a query timeout, because the report is allowed to run long."

- Before: "Migration is safe to run."
- After: "The migration adds a nullable column [verified: `migrations/0042.sql:3`]. Lock duration is unknown [unverified: time the change on a production-sized copy]. Rolling back drops saved notes [verified: `migrations/0042.sql:9`]. Check `SELECT count(*) FROM orders WHERE gift_note IS NOT NULL` before rollback."

### Cut

- Narrating the work: steps taken, files read with no finding, dead ends that ruled nothing out. Report what was found, not how.
- Preamble ("In this document we will..."), restating the question, hedges that add nothing ("it should be noted that", "basically", "simply"), and closing summaries that repeat the body.
- Words that sound precise but say nothing: "leverage", "robust", "seamless", "various", "in terms of".
- Praise ("you're absolutely right"), "happy to help", engagement bait, emojis, and em or en dashes (use a hyphen, colon, parentheses, or reword).

### Keep the nuance

Short sentences must not turn into a choppy list that drops the links between ideas. Keep the words that carry logic: because, so, unless, only if, but, which means. If splitting a sentence loses a condition, keep the condition.

## Final pass before sending

1. Read the text as its reader would: M, cold, on a phone, with no memory of the last message; or, for a document, the reader named in "The same rules for other readers".
2. Check the top: bottom line, Where we are, and Need from M come before any detail.
3. Find the two or three densest sentences and rewrite them.
4. List what the work turned up: each finding, name, number, condition, and open question. Check that every keep-list item appears in the reply, and any other item that changes what M understands or does, and that the rewrite in step 3 lost nothing from that list.
5. Check that every name specific to this system is explained once, and every claim carries its evidence tag.

## Limits

- Code, commands, log lines, error messages, and quoted text stay exactly as they are. The error message and log line shapes above apply to new ones you write in code, never to output you quote.
- Do not change meaning to make a sentence simpler. When the plain version would be less accurate, keep the accurate one and say why.
- Core section 2.3 wins where it differs from this file.
