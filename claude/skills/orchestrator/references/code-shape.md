# Code shape

How to recognise code that works but is built badly, and what to build instead. Read it before designing, writing, or judging code that adds a branch, a layer, a module, or a type, and before any clean-up.

## Contents

- The idea
- How to use the list
- Added beside, not built in
- One rule decided in many places
- Modules and their entry points
- Layers and abstractions
- Unsure code
- Dense code
- Types and parameters
- Errors
- Names
- Noise
- Tests
- React
- Questions for a plan
- Clean-up pass

## The idea

Badly shaped code avoids decisions. It keeps the old path and adds a new one, handles cases that cannot happen, and wraps things in case they change. Well shaped code commits: to one place for a rule, one shape for the data, one name, and one main path.

So the question for every piece is: **which decision is this code avoiding, and who should make it?** Make the decision there, then delete what the doubt had added.

## How to use the list

- **Read the whole file, not only the diff.** The diff shows what was added. Only the file shows what it should have been built into.
- **A pattern is a reason to look, not a verdict.** Report or change it only when you can name what it costs: a bug it hides, a change that now needs several edits, or a reader who has to open more files. With no such cost, leave it.
- **The repo's convention wins** on layout, test location, index files, and style. Consistent code in a shape this file would not choose is better than a mix of two.
- **Three real examples before an abstraction** (core rule 10). A repeated rule is not an abstraction: see "One rule decided in many places".
- **Severity in a review:** `blocking` when the shape already causes wrong behavior or hides a failure; `must-verify` when copies may disagree and one check settles it; `note` for the rest. A pure style preference is not a finding.
- **Ask:** would an experienced engineer on this team ask for this change in a review, and could they say why in one sentence?

## Added beside, not built in

The most common shape problem. The change works, but the old structure did not move to make room for it.

| Sign | What it costs | Build instead |
| --- | --- | --- |
| A small behavior change arrives as a large diff that only adds lines | Two paths now do almost the same job, and the next fix lands in one of them | Change the existing path so the new case is a normal case of it |
| A new manager or coordinator that calls the old one | Nobody can say which one owns the flow | Move the new step into the owner, or replace the owner |
| A flag parameter that one caller sets to skip or alter a step | Every other caller now reads a branch that is not theirs | Split out the shared steps, and let each caller call the ones it needs |
| A new helper that nearly matches an existing one | The two drift apart | Search first; extend or replace the existing helper |

Before writing, answer: **if this feature had been known from the start, where would this code be?** Put it there. If the move is larger than the agreed scope, say so and ask; do not quietly add beside.

Example: exports support CSV, and PDF is needed.

```python
# added beside
def export(report, pdf=False):
    if pdf:
        return PdfExportManager(report).run()  # gathers the rows its own way
    ...  # gathers the rows and writes CSV, as before

# built in
def export_csv(report):
    return write_csv(report_rows(report))

def export_pdf(report):
    return write_pdf(report_rows(report))
```

The second form decides that both exports share one set of rows, and gives those rows one owner, `report_rows`. The callers of the old `export` move to `export_csv` in the same change.

## One rule decided in many places

**Sign:** the same condition (`plan == "trial"`, `user.role`, `kind`) is tested in three or more places, or the new case needs an edit in each of them.

**Cost:** adding a case means finding every place, and the one that is missed fails silently.

**Instead:** widen the change before adding the case.

1. Search for every place that tests the condition.
2. Give the decision one owner that answers the caller's question: `limits_for(plan)`, not `is_trial(plan)`.
3. Move the callers to it with behavior unchanged, and run the tests.
4. Add the new case once.

Never add a new copy of a rule: call the owner. Two copies that already exist and agree may stay until a third is needed. Two that disagree get one owner at once.

Do not merge code that only looks alike. If two pieces would change for different reasons, they are two rules.

## Modules and their entry points

A module is any unit with an outside and an inside: a function, class, file, package, or service. Its interface is everything a caller must know to use it: signatures, call order, errors, and settings. A good module hides much behind little.

| Sign | What it costs | Build instead |
| --- | --- | --- |
| Callers import files from inside the module | Its inside can no longer change | One entry that offers what callers need; the rest is private |
| The entry only lists everything the folder contains | Nothing is hidden, so nothing is protected | Choose what to offer from what callers ask for |
| It returns the raw database row or provider reply | Every caller learns the storage format and repeats the same mapping | Return the answer in the caller's terms |
| Callers must call three functions in the right order | Each caller can get the order wrong | One call that does the sequence |
| One feature's code is spread over shared files | Removing it means hunting for its pieces | Give it a home, with one thin line where shared code connects to it |
| New files land in the nearest root or `utils` | The folder says nothing about what is in it | Put the file beside the code that changes with it; if no place fits, say so and ask |
| A file mixes jobs, and its halves would get different names | Unrelated changes meet in one file | Split it along those names |

**Removal test for a feature:** could someone delete it by removing its folder and a few connecting lines? When the repo's convention spreads features by type, follow the convention.

**Check what callers still need to know.** Pick a likely rule change and trace which callers and tests would have to change with it. If each caller must decode the same provider response or repeat the same sequence, try an operation that returns the answer they need. Compare the call sites before and after, including failure handling. A shorter signature that hides required setup can leave callers with more work. When callers use the same word for different rules, check `references/domain-modeling.md` before merging them.

## Layers and abstractions

**Deletion test:** imagine the layer gone and its callers calling the next one directly. If nothing gets harder, delete it. If the same work appears in several callers, it earns its place.

| Sign | What it costs | Build instead |
| --- | --- | --- |
| A class or function that passes each call on unchanged | One more file to open, no knowledge gained | Call the real thing |
| An interface with one implementation and no second one in use, tests included | Callers cannot follow the call, and the interface copies the one class | Use the class; add the interface when a second implementation is real |
| A helper used once, whose body is as clear as its name | The reader jumps away and back | Put it back inline. Keep it when the name explains something the body does not |
| A settings object that serves two or three fixed variants | A small language to learn, with combinations nobody uses | Two or three plain functions that share the common steps |
| One function that fetches, decides, and writes | It cannot be tested or changed one job at a time | Separate the decision from the reads and writes |

Before removing a layer, check why it exists (core rule 9): it may be a public contract, or the place where auth or logging happens.

## Unsure code

**Sign:** `order?.customer?.address?.city ?? ""`, a default on each field, a null check in every function, or `unknown` and untyped dictionaries passed several calls deep.

**Cost:** nobody can say which values are possible. A missing customer turns into an empty city on an invoice instead of an error where it went missing.

**Instead:** decide once, at the boundary where the value enters (request, file, queue, outside API, database).

1. Parse the input into one known shape there, or reject it with a clear error.
2. Trust that shape inside. Remove the checks further in.
3. When a value is truly optional, say so in the type and handle it in one place.

```ts
// unsure: each reader guesses
const city = order?.customer?.address?.city ?? "";
```

```ts
// decided: the boundary guarantees the shape
const order = parseOrder(await req.json()); // throws, naming the missing field
const city = order.customer.address.city;
```

A second check inside is right when it guards a different boundary: auth, money, deletion, or data another process can change. Never remove a security check as unsure code.

## Dense code

One line should do one thing. Short code that must be decoded is not simple code.

| Sign | Build instead |
| --- | --- |
| A conditional expression inside another | `if` statements with early returns, or a lookup table |
| A condition that mixes three or more tests | Name the parts: `const canRefund = isPaid && !isExpired` |
| Logic inside an object literal, an argument list, or a template string | Compute it first, give it a name, then use the name |
| A long chain where steps filter, reshape, and decide | Break it at the point where the meaning changes, and name the result |
| Several levels of nesting | Return early for the odd cases, and keep the main path at the left edge |
| A call wrapped around a call wrapped around a call | One step per line |

## Types and parameters

`references/misuse-patterns.md` covers types that lie (`any`, `as`, `name!`) and swapped arguments. These are the shape problems:

| Sign | What it costs | Build instead |
| --- | --- | --- |
| A type written by hand beside the schema that validates it | The two drift, and the checker sees nothing wrong | Derive the type from the schema |
| The same record declared again in each layer | A new field needs an edit in each | One declaration; derive the smaller views from it |
| A free string for a fixed set of values | A typo is a valid value | A union or enum |
| Optional fields that are only valid in some combinations | Impossible states can be written | One variant per real state, each with its own required fields |
| A boolean argument: `send(msg, true)` | The call does not say what `true` means | A named argument, or two functions |
| Three or more positional arguments, or optional ones in the middle | Order mistakes compile | Named arguments or one object |

## Errors

- **Carry facts, not only a sentence.** When a caller must act on an error, give it a type or code and fields (`order_id`, `limit`). Sign of the problem: code that matches on the message text.
- **One text per reader.** The user's message and the log line are separate values. Do not show an internal message to a user, and do not log only the friendly one.
- **Catch only what you can act on.** Handle the case you know, and let the rest go up. A catch around code that cannot throw is noise; a catch that ignores the error is a bug (core rule 1).
- **Handle it at one level.** Logging and rethrowing at each level reports one failure many times.

## Names

- **Say what it means to the caller, not how it works.** Test: if the inside changed, would the name become false? `loadProfile` survives a new cache; `fetchProfileFromRedis` does not.
- **One word per idea.** Do not mix `customer`, `client`, and `account` for one thing. Use the word the code base already uses.
- **Specific over general.** `data`, `info`, `result`, `handler`, and `manager` say nothing alone. Name the thing: `unpaidInvoices`.
- **No type in the name** (`userList`, `configObj`), and no words the location already gives (`billing/billingInvoice` can be `billing/invoice`), unless the repo does so throughout.
- **Booleans read as a yes or no question, in the positive:** `isActive`, not `notDisabled`.

## Noise

Remove these from your own change before it is shown. In code you did not write, they are part of a clean-up only when it is in scope.

- A comment that repeats the line below it, a step-by-step narration, or a banner that divides a file.
- A comment that doubts the code ("should work", "for now"). Find out, then delete it, or state the condition under which it changes.
- Debug output, commented-out code, placeholder bodies, and unused parameters or exports.
- Checks for cases the type or the caller already rules out.

## Tests

`references/test-quality.md` and `references/test.md` hold the test rules. When code changes shape:

- **Pin the behavior first.** Name what must stay the same and the test that would fail if it changed. If there is none, write it before moving code (cover mode, step 8, in `references/test.md`).
- **Test through the entry callers use.** A test that breaks when only the inside moved was tied to the inside. Rewrite it to assert the same behavior through the entry; never just delete it. A direct test of a pure function stays: update its import or name.
- **Move tests with their code.** Remove a test of the old inside only when a test at the new entry covers the same behavior; name that test.

## React

Read this section only when the code uses React.

| Sign | What it costs | Build instead |
| --- | --- | --- |
| An effect that sets state computed from props or state | An extra render with a stale value in between | Compute it while rendering |
| An effect that reacts to something the user did | The cause is lost, and it can run at other times | Do it in the event handler |
| Effects that set state to trigger other effects | The order is hard to follow, and each step renders again | Work out the next state in the event handler, or in one reducer |
| An effect that clears state when an id changes | One render shows the old item's state | Give the component a `key` with that id |
| Server data copied by hand into state, with loading and error flags | Races, stale copies, and missed states | The data-loading tool the project already uses |
| Refs or several booleans that track which step the user is in | Combinations that should not exist | One state value with named steps |
| A component defined inside another component | Its state is lost whenever the outer one renders | Move it to the top level of the file |
| An array index as the key of a list that can change order | State sticks to the wrong row | An id from the data |
| State held far above the only part that uses it | Unrelated parts render again | Move it down to the nearest common parent |
| Fast-changing values in a context | Every component that reads the context renders again | Split the context, or use a store that lets each component select its part |
| Memoization with no measured or stated need | More code and dependency lists to keep right | Plain code; add it when a render is slow or an identity must be stable |

Effects are for keeping something outside React in step: a subscription, a timer, a browser API, a widget. Every screen that loads data shows its loading, empty, error, and ready states.

## Questions for a plan

Answer these in the plan's Design section when the plan adds or reshapes code. The shape is cheapest to change before it exists.

1. What existing code owns this today, and does the plan change it or add beside it?
2. Which condition decides the new behavior, and in how many places is it tested after the change?
3. For each new module or layer: what does it hide, and what gets harder if it is deleted?
4. Where does each outside value get its shape, and who trusts it after that?
5. Which behavior must stay the same, and which test holds it?
6. How would someone remove this feature later?

## Removing a safeguard

For a check, fallback or compatibility path that looks redundant, separate the original reason from what relies on it today. Look for a caller added later, a stored record, a queued retry or an older client that reaches it differently. Missing history leaves the original reason unknown.

Compare the same input with and without the safeguard. Choose the case most likely to expose a difference. For example, a form trims spaces before saving, but a scheduled import may call the same save function directly. Trace both with a padded value and compare what gets stored.

- If every relevant path preserves the outcome, explain where it is guaranteed and allow the deletion.
- If only some paths preserve it, keep the protection where needed or plan a replacement with a regression test. If a material path is unknown, name the check that would settle it and leave that removal out of a behaviour-preserving clean-up.

## Clean-up pass

For a request to clean up, simplify, or restructure existing code without changing what it does.

1. **Fix the scope:** the files, or a diff. Read each file in full, with its callers and tests.
2. **Find.** Go through the sections above, in order. For each hit note: location, pattern, what it costs, the better shape, and severity. Collect all before changing any, because one shape change often removes several smaller hits.
   - For proposed removals of protections, apply “Removing a safeguard” above before counting the code as redundant.
3. **Drop** every hit with no cost, and every hit that is only the repo's convention. If none remain, report that and stop.
4. **Plan.** The hits that remain become the plan's "What is true today", and the changes become its Parts: shape first, small items last. A bug found on the way is reported and handled apart, never fixed silently, because a clean-up promises the same behavior.
5. **After sign-off, build** one shape at a time: pin the behavior, change the shape, run the tests, look at the diff. Update every caller in the same step and remove the old path, unless it is a public contract, or has callers outside the repo or stored copies (then follow Contracts in `references/build.md`).
6. **Report** what was removed and what stayed, and why. Fewer lines is a common result, not the goal.

In autonomous execution mode, `references/modes.md` decides when M is asked.
