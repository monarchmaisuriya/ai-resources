# Models: the walk view's engine, forms, step text, and evidence

Read this file in full at step 4 of `references/visualise.md` when the view is a walk: behaviour over time. A map (structure at one level) follows `references/visualise/maps.md`; the evidence rules below apply to both.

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

Every walk has, at least:

- Back and Next. Back rebuilds from the start to step n minus 1, which the pure `step` function makes cheap;
- one scenario picker or one input control, which also starts the run over; a "Start over" button in the detail card at the last step (the seed stays);
- an "Ask about this step" button (`references/visualise/rendering.md`, "Reading the widget back");
- in a comparison, Jump to the difference (`references/visualise/compare.md`).

Where each control sits, and how they group, is in `references/visualise/rendering.md`, "Widget layout".

Add when the question needs it: Play (one button whose label switches to Pause), speed, seed input, a toggle for a failure (a dependency down, a slow response), and the Predict toggle below.

### Predict toggle

A "Predict" toggle, off by default. When on, Next first shows "What happens next?" in the detail card, and the second press reveals the step. No invented wrong answers are offered, because every event on screen must come from the model. Reason: predicting before seeing helps readers new to the code; experienced readers step straight through, so it starts off.

## Choosing a form

These are the walk forms. Pick the form from the question, not from habit. Combine two when one question spans them (for example a sequence lane above a state panel).

A question about time (timeouts, retries, deadlines, races) uses a clock axis with one lane per actor or side by default. Another form can be added below it.

| Form | Pick it when the question is about | Shows | Typical controls |
| --- | --- | --- | --- |
| Architecture and dependencies | What fails, step by step, when one component is down. For how the code is built, use a map (`references/visualise/maps.md`) | Components as boxes, calls as arrows lit per step | Toggle a component down; pick an entry point |
| Sequence and API interactions | The order of calls and replies across services | Lanes per actor, messages appearing per step, payload on click | Inputs for the request; a slow or failing reply |
| State machine | Which states exist and which events move between them | States, the current one marked, the transition taken per step | Event buttons; a scenario of events |
| Request lifecycle | One request from entry to response, through middleware, handlers, and stores | A vertical path with the current stage marked and the request object at each stage | Inputs for headers and body; an auth or validation failure |
| Data flow and transformations | How a value changes shape as it passes through functions | Each stage's input and output side by side | An input editor; a malformed input |
| Distributed and concurrent interactions | Races, retries, timeouts, partial failure, ordering | Several actors with their own clocks, the interleaving chosen by the seed | Seed; concurrency level; failure toggles; retry budget |

Too large for one widget: an overview widget plus one widget per sub-flow. Still too large: the artifact ask in `references/visualise/rendering.md`.

## Writing steps

- A step is one sentence of plain words: who acts, what they do, and the effect. Aim for 20 words or fewer.
- Code names (functions, flags, fields) go in the evidence line only. A state change is a plain sentence too: "Now: the worker is running (was: not created)", never `worker none -> running`. Monospace is for `file:line` only.
- An acronym or a term of the system (MCP, RPC, daemon) is explained in a few words the first time a step or box uses it, in its sentence.
- The chat text glosses at most 3 terms the reader must know.
- A map's box description follows the same rules: one plain sentence on what the box does.

## Evidence in the model

Every node, state, transition, and log entry carries:

- its tag as text: `verified`, `inferred`, or `unverified` (never colour alone; colour may be added);
- for `verified`, the `file:line` it was read from;
- for `inferred`, the facts it rests on, in a short note;
- for `unverified`, the check that would settle it.

A black box (code that could not be read) is one node tagged `unverified`, with its assumed behaviour stated as an input the engineer can change.

## Evidence disclosure

- The full evidence (`file:line`, basis, or check) shows in the detail card, for the current step or the selected box.
- Every past step and every row of the map's box list keeps its tag word as text. That meets the rule above: every entry carries its tag, and the detail is one click away.

## Walked-through systems

These six were used to test that the engine shape covers common cases. Use them as a check when a new system seems not to fit.

| System | State | Events | What the seed or clock covers |
| --- | --- | --- | --- |
| Login request | session, attempt counter, lockout deadline | submit, verify ok, verify fail | lockout expiry on the clock |
| Order state machine | order status, payment status | pay, fail, cancel, ship | none |
| Queue consumer with retries | queue, in-flight message, attempt count, visibility deadline | receive, handler ok, handler fail, timeout | backoff on the clock |
| Read-through cache | cache entries with expiry, store | read, write, expire | TTL on the clock |
| Two writers on one row | row value and version, two writers' local copies | read, write, commit | interleaving by seed |
| A PR that changes a timeout | both sides of the consumer above | the same scenario on both | where the traces first differ (`references/visualise/compare.md`) |
