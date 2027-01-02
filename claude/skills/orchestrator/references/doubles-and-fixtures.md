# Test doubles and fixtures

Read in cover mode, step 3, and whenever a test needs setup data.

## Kinds of double

A test double is any stand-in for a real collaborator. The names matter because they decide what the test can assert.

| Double | What it does | Use when | Assert on |
| --- | --- | --- | --- |
| Stub | Returns canned answers | The collaborator's output drives the behavior under test (a payment API says "declined") | The resulting state or output of the unit under test |
| Fake | A working, simpler implementation (a local clock, an in-memory stand-in for a third-party service) | The real one needs a network or a service we do not own, and behavior across several calls matters | State, as with the real thing |
| Spy | Records calls, otherwise real or stub | You must prove an outbound side effect happened (an email was queued) and there is no observable state to check instead | The recorded call, only when no state exists |
| Mock | Pre-programmed expectations about calls; fails if unmet | Rarely; only when the interaction is the contract (a required webhook) | The interaction itself |

A stub and a mock are different tools: a stub feeds the unit an input, a mock checks how the unit called it. Prefer asserting on state over asserting on calls.

## Decision table: which double for which situation

Start from the situation, not the tool. The first row that matches wins.

| Situation | Pick | Why | Assert on |
| --- | --- | --- | --- |
| The collaborator is our code, in the same process, and fast | Real | It is part of the behavior; a double would hide a bug in it | Output or state |
| Our own database, and the behavior is the query or a constraint | Real (local instance) | Only the real engine runs the SQL, the indexes, and the constraints | Rows after the call |
| An outside API decides the branch (declined card, 404, rate limit) | Stub | One canned answer per test drives the branch | Output or state of our code |
| An outside service is called several times and keeps state between calls (create, then fetch) | Fake | A stub per call gets long and drifts; a fake keeps the sequence honest | State, as with the real thing |
| An outbound side effect with no state we can read (an email queued, a metric emitted) | Spy, or a fake that records | The record is the only evidence the effect happened | The recorded call: count and arguments |
| The exact interaction is the contract (exactly one webhook, in this shape) | Mock | The call itself is the behavior | The interaction |
| The clock, randomness, or a slow timer | Injected value or frozen clock | Makes the test deterministic | Output for that fixed time or seed |
| The unit under test, or its own module | Never doubled | The test would test the double | n/a |

Two checks before keeping a double:

- **Count the doubles.** Compare them with the outside boundaries the unit touches. More doubles than boundaries means our own code is being replaced, so the test is pinned to the implementation. Use the real collaborators, or push the test up one level.
- **Delete-the-line check.** Comment out the line in the code that does the work. If the test still passes because the double returned the expected value anyway, the test proves nothing.

## What to double

- Default: real collaborators inside the process. Prefer a sociable unit test (real collaborators). A solitary one (collaborators replaced) is acceptable only when those collaborators sit at a boundary listed in the next line.
- Replace only at boundaries we do not own: the network, the clock, randomness, filesystem outside the test's temp dir, third-party APIs.
- Never replace the unit under test, its own module, or the database in a test whose behavior is the query. Use a local database.
- When the stub stands in for a service we also own, there must be a contract test somewhere that runs the consumer's expectations against the real provider; otherwise the stub drifts and the green test lies. In a consumer-driven contract test, the consumer writes down what it expects and the provider's build checks it. Name that test in the row's note, or write `nothing found` and add it to Gaps.

## Fixtures and data

- Each test creates the data it needs, in the test body or a factory call visible from the test. Loaded fixture files go stale and hide the inputs (mystery guest).
- No shared mutable fixture across tests. Module- or session-scoped objects that a test mutates are the most common source of order-dependent flakiness.
- Factories over fixture files: a factory call with the two fields that matter is readable; a 300-line JSON file is not.
- The clock is injected or frozen; `now()` inside the unit under test is a hidden input.
- Randomness is seeded or injected; an unseeded random value in a test is a flaky test waiting to happen.
- Database tests: use the rollback-per-test fixture by default; use the real-transaction fixture only when the code commits or relies on commit hooks (`references/frameworks.md`).
- Temp files go in the runner's temp directory and are not shared between tests.

## Contract tests for doubles of outside services

A stub of a third-party API is a claim about that API. The claim goes stale when the provider changes. Keep it honest with one of these, strongest first:

1. **One suite, two targets.** Write the provider-facing tests once against our client interface. Run them against the fake on every build. Run the same tests against the provider's sandbox or test mode in a scheduled job M approves, subject to the safeguards below. If the results differ, check job setup and the provider contract before changing the fake.
2. **Schema check.** When the provider publishes a machine-readable schema (an OpenAPI file, for example), validate the fake's canned responses against the pinned schema version in a test.
3. **Recorded responses.** Keep only explicitly allowed, sanitized response fields beside the tests. Exclude headers, credentials and echoed secrets before any logging or storage. If safe filtering is unavailable, skip recording and report the gap. Refresh fixtures when the provider API version changes.

Rules for any of the three:

- Keep examples placeholder-only. Before binding credentials, the job must verify approval, the sandbox endpoint and a test account. Never use a live destination or credential. If the endpoint is live or might be production, stop all work immediately and report it. Otherwise, if approval, sandbox access or credentials are missing, make no external call. Report the gap and continue isolated local fake tests.
- Only the approved isolated job may supply a scoped sandbox credential directly to the test process from protected storage. Never fetch or display its value in the agent, chat, arguments, logs, traces or fixtures. Never ask for the value. Disable raw request and response capture.
- Pin the provider's API version in the client, so the contract the fake copies is a fixed one.
- Name the contract test in the test list row's note, or write `nothing found` and add it to Gaps, as for services we own.

## Fixture scope and cleanup

Wider scope is faster and leaks more. Pick the narrowest scope the run time allows.

| Scope | Safe for | Not safe for |
| --- | --- | --- |
| Per test (the default) | Anything, including data the test changes | n/a |
| Per file or class | Read-only objects that cost real time to build (a parsed schema) | Anything a test writes to |
| Per run (session) | A started local service (a database container) whose data each test resets | Rows, files, or in-memory objects tests change |

Cleanup rules:

- Every setup has a teardown in the same fixture, registered right after the setup succeeds, so a failed setup does not run a teardown for something never made.
- Teardown runs even when the test fails. Use the framework's cleanup hook (`yield` fixtures, `t.Cleanup`, `@AfterEach`, `after`), never code at the end of the test body.
- Teardowns run in reverse order of setup: the last thing made is the first thing removed.
- Global state changed in a test (an environment variable, the working directory, a module attribute, a singleton) is changed through a helper that restores it: `monkeypatch`, `t.Setenv`, `vi.stubEnv`. `references/frameworks.md` lists the helper per stack.
- To prove a fixture does not leak, run the suite in random order with a fixed seed, twice, and compare (`references/frameworks.md`, "Randomise order").

## Test data builders

A builder makes a valid object with defaults, and the test overrides only the fields the behavior depends on.

```python
def an_order(**overrides):
    fields = {"status": "paid", "total_cents": 1000, "currency": "EUR", "refunded": False}
    fields.update(overrides)
    return Order(**fields)

def test_refund_rejected_when_order_already_refunded():
    order = an_order(refunded=True)
    result = refund(order)
    assert result.error == "already_refunded", f"got {result.error!r} for {order!r}"
```

- The test body shows the one field that matters (`refunded=True`). The reader does not open the builder to see why the result is right.
- Defaults are valid and boring. A default that drives a branch (a status of `"cancelled"`) is a hidden input.
- One builder per type, next to the tests that use it. A builder that grows flags for each test (`with_items`, `as_admin`, `expired`) has become a second code path; split it.
- Unique fields (ids, emails) come from a counter in the builder, not from a random value, so failures repeat.
- Factory libraries (factory boy, FactoryBot) are builders that can also save rows. Prefer the unsaved form in unit tests, so the test does not need the database.

## Time and randomness control

- **Inject the clock.** The unit takes a `now` value or a clock object; the test passes a fixed time such as `2026-03-01T10:00:00Z`. This is the most portable option and needs no library.
- **Freeze the clock** only when the code calls the system clock directly and you cannot change it yet. `references/frameworks.md` names the tool per stack (fake timers, `synctest`, and so on).
- **Test the edges of time:** midnight, the last day of a month, a leap day, a daylight saving change in the user's zone, and a time zone other than the machine's. Each is a test list row when the behavior involves dates.
- **Timers and delays:** advance a fake timer by the exact delay; never wait in real time (`sleep` is a forbidden way to go green).
- **Randomness:** inject the random source, or seed it and print the seed. A test that fails only for some seeds is replayed with the printed seed, never rerun.
- **Generated ids** (UUIDs) are injected or compared by shape, never by a hard-coded value the code did not receive.

## An over-mocked test, rewritten

Before: every collaborator is a mock, and the test asserts calls.

```python
def test_refund():
    repo = Mock()
    gateway = Mock()
    repo.get.return_value = Mock(refunded=False, total_cents=1000)
    service = RefundService(repo, gateway)
    service.refund(order_id=7)
    repo.get.assert_called_once_with(7)
    gateway.refund.assert_called_once()
    repo.save.assert_called_once()
```

What goes wrong:

- It stays green if `refund` saves the order without marking it refunded, because nothing checks the saved state.
- It breaks if the code fetches the order by a different method, though the behavior did not change.
- The repository is our code; mocking it means the query is never run.
- The name says nothing about the condition or the expected outcome.

After: the real repository on the local test database, a fake for the payment gateway (the outside boundary), and assertions on state.

```python
def test_refund_marks_order_refunded_and_returns_money(db):
    order = save(an_order(total_cents=1000, refunded=False))
    gateway = FakeGateway()
    RefundService(OrderRepo(db), gateway).refund(order_id=order.id)
    assert OrderRepo(db).get(order.id).refunded is True
    assert gateway.refunds == [(order.id, 1000)], f"gateway refunds: {gateway.refunds}"
```

- The first assertion fails if the state is not saved. The second reads the fake's record, because money leaving is a side effect with no state of ours to check.
- `FakeGateway` is kept honest by the contract test described above.

## Property-based tests

When a behavior holds for a whole range of inputs (round trip, idempotence, an invariant such as "sorted output has the same elements"), a property-based test generates the inputs and shrinks a failure to a minimal example. In Python, the Hypothesis library does this. Use it for parsers, serializers, money arithmetic, and permission logic; keep one plain example-based test beside it so the reader sees a concrete case.
