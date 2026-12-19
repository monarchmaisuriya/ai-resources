# Test quality: checklist, mistakes, smells

Read before writing a test in cover mode and before the smell scan in audit mode. Each item names what goes wrong when it is ignored.

## Checklist for one test

| Check | Why it matters |
| --- | --- |
| Calls the code the way a real caller does (public function, route, task) | Tests bound to internals break on refactors and stay green on behavior changes |
| One behavior; the name states behavior and condition | A failure names the broken rule before anyone reads the body |
| Asserts resulting state or output, not calls made (unless the call itself is the contract) | Interaction assertions pin the implementation, not the behavior |
| Body has everything a reader needs and nothing else | A reader must not open three helpers to learn the expected value |
| No loops, branches, or computed expected values | Logic in a test can be wrong too, and nothing tests the test |
| Failure message gives expected, actual, and inputs | A bare assertion failure sends the reader back to the debugger |
| Duplication kept when it makes the test clearer | Shared helpers hide the setup that explains the expected value |
| Would fail if the behavior broke (seen red at least once, or killed a mutant) | A never-red test can be asserting the wrong thing or nothing |
| Deterministic: clock, randomness, ordering, network controlled | Otherwise it becomes a flaky test and trust in the suite drops; see `references/flaky-tests.md` |
| Runs against local or CI resources only | Production is read-only; a test is still a write (the rule in `references/test.md`) |

## Common test-first mistakes

- Turning the whole test list into concrete tests up front, then making them pass one at a time. The later tests get rewritten as the design moves.
- Refactoring while making a test pass. Get to green first, then refactor.
- Refactoring past what this change needs.
- Writing tests with no assertions just to raise coverage.
- Deleting an assertion so a failing test passes.
- Copying the actual output into the expected value without checking it is right.
- Extracting a shared abstraction after the first repeat. Wait for real examples (core rule 10).

## Smell catalog for the audit scan

| Smell | What you see | What goes wrong |
| --- | --- | --- |
| Assertion roulette | Many assertions in one test, none with a message | A failure does not say which rule broke |
| Eager test | One test exercises several behaviors | One failure masks the others; the name cannot be honest |
| Conditional test logic | `if`, `for`, `try` inside the test | Paths that never run; the test needs its own test |
| Mystery guest | The test depends on a file, fixture, or database row it does not show | The reader cannot see why the expected value is right; the external state drifts |
| Resource optimism | Assumes a file, port, or service exists | Passes on one machine, fails on another |
| Sensitive equality | Compares a whole string or serialized dump | Breaks on formatting that is not the behavior |
| Fragile test | Breaks when unrelated code changes | Bound to interface, data, or behavior it does not test |
| Erratic test | Passes on some runs | See `references/flaky-tests.md`; find the root cause before changing the test |
| Sleepy test | `sleep` to wait for something | Slow, and still flaky under load |
| Rotten green test | Passes, but some assertion never executes (early return, guard, forgotten branch) | Green with no proof |
| Obscure test | Long setup; hard to tell what is being tested | Nobody fixes it when it fails; they delete it |
| Test code duplication | The same assertion logic or helper code pasted across tests (repeated setup that keeps inputs visible is fine) | A behavior change needs N edits; one gets missed |
| Order dependence | Passes only after another test ran | Shared mutable state; see `references/flaky-tests.md` |
