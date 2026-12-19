# Flaky tests: root causes and the experiment for each

Read when a test passes on some runs and fails on others. This file does not fix anything; it seeds the list of candidate causes so the first experiment discriminates instead of guessing. Start the root-cause work with: the test id, one captured passing output, one captured failing output, and the rows of the root-cause table below that apply.

## Why not rerun it

A flaky test often points at a real bug in the code under test, not only in the test. Rerunning it until it passes hides that bug. Most flaky tests are flaky from the day they are written, so a new test that flickers is the normal case, not bad luck.

## Root causes, most common first, and the experiment that confirms or kills each

| Cause | What it looks like | One discriminating experiment | Usual fix (layer that owns the rule) |
| --- | --- | --- | --- |
| Async wait | The test checks a result before an asynchronous step finished; often a fixed sleep | Vary the delay: make it much longer and much shorter; failure rate moves with it | Wait for the condition, not the clock |
| Concurrency | Two threads touch the same memory; the result depends on scheduling | Run under a tool that raises context-switch frequency, or pin to one thread; most cases involve two threads and shared memory | A lock, deterministic ordering, or a changed condition; no single recipe |
| Test order dependency | Passes alone, fails after another test (or the reverse) | Run the test alone, then after each candidate test; about half depend on an outside resource such as a file or database row | Clean shared state before and after |
| Resource leak | A connection, file handle, or temp file is not released; later tests starve | Count open handles or connections before and after the test | Release in teardown; the leak is usually in the code under test |
| Network | The test reaches a real host | Cut the network; the test must fail deterministically, not sometimes | Stub the boundary; a contract test keeps the stub honest |
| Time | Depends on wall-clock, time zones, or midnight | Freeze the clock to the boundary value (23:59:59, DST change, leap day) | Inject or freeze the clock |
| IO | File system ordering, partial writes, encoding | Run on a fresh temp dir; list the directory the test assumes | Explicit ordering and encoding |
| Randomness | Unseeded random input | Fix the seed; the test becomes deterministic or fails always | Seed or inject the generator |
| Floating point | Equality on floats | Print the two values at full precision | Integers for money and ids; tolerance with a stated reason otherwise |
| Unordered collections | Iterating a set or dict and asserting order | Compare as sets, or sort before comparing | Assert on the set, or sort |
| Hard to classify | None of the above explains it | Collect ten runs with timestamps and environment; diff the first divergence | Depends on the finding |

## Starting block for the root-cause work

- **Symptom:** `<test id>` passed on run `<n>` and failed on run `<m>` with `<quoted assertion>`.
- **Captured:** both outputs, verbatim, in the report.
- **Candidate causes:** the causes above whose "what it looks like" matches, each with its experiment as the first action.
- **Not allowed as the fix:** rerun, skip, expected-to-fail marker, sleep, a tolerance widened without a stated reason.
- **Done means:** the cause is confirmed by its experiment, the fix is made in the layer that owns the rule, and the test is shown deterministic (for example 20 consecutive runs, alone and inside the suite) with the `VERIFY:` lines.

## Why trust matters more than compute

Developers worry less about the cost of rerunning tests than about losing trust in what the suite says. A test retried to green costs a little compute and all of the suite's credibility.
