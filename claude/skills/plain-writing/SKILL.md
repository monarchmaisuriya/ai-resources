---
name: plain-writing
description: Rewrite or check technical writing so an engineer new to the topic understands it on the first read. Use for "make this clearer", "simplify this", "plain English", "too dense", "rewrite for a newcomer", "check the readability", or before sending a plan, design doc, PR description, README, incident report, runbook, or code comment to other people. Writing mode rewrites the text; audit mode lists each hard line with a rewrite and changes nothing.
---

# Plain writing for engineering

The reader is a software engineer who knows programming basics but not this system, its names, or its history. They read on a phone between other work. Every sentence must land on the first read.

Plain means simple words, not simple ideas. Keep every fact, number, caveat, and condition. Cut only words that carry nothing.

## Two modes

- **Writing mode** (the default): rewrite the text, then give the reader the rewritten version. Say in one line what kinds of changes were made.
- **Audit mode** (when asked to check, review, or score the text, or when the text is someone else's and no rewrite was asked for): change nothing. Return a table of the hard lines, worst first:

| Line | Problem | Rewrite |
| --- | --- | --- |
| <the line, quoted short> | <which rule below it breaks> | <the plain version> |

Close the audit with the count of lines flagged and the one change that would help most.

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

## Final pass

1. Read the text as the reader above would.
2. Find the two or three densest sentences and rewrite them.
3. Check that no fact, number, caveat, or condition was lost against the original.
4. Check that every term specific to this system is defined once.

## Limits

- Code, commands, log lines, error messages, and quoted text stay exactly as they are.
- Do not change meaning to make a sentence simpler. When the plain version would be less accurate, keep the accurate one and say why.
- M's core rules (`CLAUDE.md`) win where they differ from this file.
