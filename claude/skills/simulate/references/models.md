# Models: the engine shape, model forms, and evidence

Read this file in full at workflow step 4 of `SKILL.md`.

## The engine shape

Every simulation, whatever its form, runs on one small engine written fresh for that system inside the widget's script. Nothing is shared between simulations: each model is shaped to its own code.

| Piece | What it is | Why |
| --- | --- | --- |
| `state` | One plain object holding everything that changes: component states, queues, counters, clocks, data values | One place to show, reset, and compare |
| `step(state, event)` | A pure function: returns the next state and a log entry; no timers, no network, no global reads | Replay gives the same result every time |
| Scenario | A name, a list of events, and the input values | The engineer picks or edits one; reset rebuilds from it |
| Event log | One entry per step: event, before, after, evidence tag, `file:line` | Feeds the step list and the comparison |
| Seeded random source | A small seeded generator (for example mulberry32) used for every choice the code leaves to chance: interleavings, jitter, which replica answers | A concurrent run replays exactly; the seed is shown and editable |
| Simulated clock | A number in the state, moved forward by events | Timeouts, backoff, and TTLs run instantly, never as real waits |

Rules:

- Every control drives `step` or rebuilds from the scenario. No control changes the state any other way.
- Retries and timeouts are events with explicit counters and deadlines in the state, read from the code's real values (`file:line`).
- A branch the code takes on an input value is a branch in `step` on the same value, with the same boundary (`>=` stays `>=`).
- Inputs are validated before a run: out of range or the wrong type shows a message next to the input, and the run does not start.

## Controls

Every simulation has, at least:

- step forward, play, pause, reset, replay (reset and play again with the same seed);
- one scenario picker or one input control;
- an "Ask about this step" button that sends the current state to the chat (`rendering.md`, "Reading the widget back").

Add when the question needs it: step back (rebuild from the start to step n minus 1), speed, seed input, a toggle for a failure (a dependency down, a slow response), and a "compare" switch for changes (`compare.md`).

## Choosing a form

Pick the form from the question, not from habit. Combine two when one question spans them (for example a sequence lane above a state panel).

| Form | Pick it when the question is about | Shows | Typical controls |
| --- | --- | --- | --- |
| Architecture and dependencies | Which component calls which, what fails when one is down | Components as boxes, calls as arrows lit per step | Toggle a component down; pick an entry point |
| Sequence and API interactions | The order of calls and replies across services | Lanes per actor, messages appearing per step, payload on click | Inputs for the request; a slow or failing reply |
| State machine | Which states exist and which events move between them | States, the current one marked, the transition taken per step | Event buttons; a scenario of events |
| Request lifecycle | One request from entry to response, through middleware, handlers, and stores | A vertical path with the current stage marked and the request object at each stage | Inputs for headers and body; an auth or validation failure |
| Data flow and transformations | How a value changes shape as it passes through functions | Each stage's input and output side by side | An input editor; a malformed input |
| Distributed and concurrent interactions | Races, retries, timeouts, partial failure, ordering | Several actors with their own clocks, the interleaving chosen by the seed | Seed; concurrency level; failure toggles; retry budget |

Too large for one widget: an overview widget plus one widget per sub-flow. Still too large: the artifact ask in `rendering.md`.

## Evidence in the model

Every node, state, transition, and log entry carries:

- its tag as text: `verified`, `inferred`, or `unverified` (never colour alone; colour may be added);
- for `verified`, the `file:line` it was read from;
- for `inferred`, the facts it rests on, in a short note;
- for `unverified`, the check that would settle it.

A black box (code that could not be read) is one node tagged `unverified`, with its assumed behaviour stated as an input the engineer can change.

## Walked-through systems

These six were used to test that the engine shape covers common cases. Use them as a check when a new system seems not to fit.

| System | State | Events | What the seed or clock covers |
| --- | --- | --- | --- |
| Login request | session, attempt counter, lockout deadline | submit, verify ok, verify fail | lockout expiry on the clock |
| Order state machine | order status, payment status | pay, fail, cancel, ship | none |
| Queue consumer with retries | queue, in-flight message, attempt count, visibility deadline | receive, handler ok, handler fail, timeout | backoff on the clock |
| Read-through cache | cache entries with expiry, store | read, write, expire | TTL on the clock |
| Two writers on one row | row value and version, two writers' local copies | read, write, commit | interleaving by seed |
| A PR that changes a timeout | both sides of the consumer above | the same scenario on both | where the traces first differ (`compare.md`) |
