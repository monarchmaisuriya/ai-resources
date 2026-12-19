# Framework facts

Facts verified against official documentation on the date shown, unless a line is tagged unverified. Re-verify against the project's lockfile versions before relying on a flag.

## How to use this file

Each stack lists five jobs, in the same order:

| Job | Why the test playbook needs it |
| --- | --- |
| Run one test | Red and green in cover mode, steps 4 and 5 |
| Rerun failures | A fast loop while fixing; never a way to go green |
| Coverage | Finds lines no test reaches; it does not prove a test would catch a bug (audit mode uses the mutant probe for that) |
| Randomise order | Surfaces order dependence (`references/flaky-tests.md`) |
| Detect leaked state | Finds the test that leaves state behind for the next one |

A retry plugin or flag (one that reruns a failed test until it passes) is a forbidden way to go green (`references/test.md`). Rerunning only the failures to save time while fixing is allowed; the final `VERIFY:` run is the full proving command.

## pytest (verified 2026-10-24 against pytest-django docs; pytest flags are standard)

- Run one test by node id: `pytest path/to/test_file.py::test_name -q`. Add `-x` to stop at the first failure, `-rA` to print the summary for every test.
- The runner's summary line (`1 passed in 0.12s`, `1 failed, 3 passed`) and the exit code (`0` pass, `1` failures, `2` interrupted, `4` usage error, `5` no tests collected) are what the `VERIFY:` line quotes. Exit `5` is not a pass.
- When pytest is not installed in the active interpreter, `uv run --with pytest pytest ...` runs it in a throwaway environment; the project's own environment is still the right place for the real run [verified: `uv` present on this machine 2026-10-24; pytest absent from the pyenv Python].

### pytest: the five jobs (verified 2026-12-19 against pytest, pytest-cov, and pytest-randomly docs)

| Job | Command |
| --- | --- |
| Run one test | `pytest tests/test_orders.py::test_refund_rejected_when_already_refunded -q` |
| Rerun failures | `pytest --lf` (only last failures; the rest are deselected) or `pytest --ff` (failures first, then the rest) |
| Coverage | `pytest --cov=myproj --cov-report=term-missing` (needs the `pytest-cov` plugin; the Missing column lists uncovered lines) |
| Randomise order | Install `pytest-randomly`: order is shuffled every run and the seed is printed at the start. Replay with `pytest --randomly-seed=1234`, or `--randomly-seed=last` |
| Detect leaked state | Run the failing test alone, then with the same seed as the failing suite run. Passes alone, fails in the suite: an earlier test leaked state |

- `--lf` with no recorded failures runs the whole suite by default. `--lfnf=none` makes it run nothing instead.
- `pytest-randomly` also resets the global `random` seed before each test, and reseeds factory boy, Faker, and Model Bakery when they are installed. `-p no:randomly` turns the plugin off for one run.

**Fixtures and doubles.**

- Fixture scopes are `function` (the default), `class`, `module`, `package`, and `session`. Code after `yield` in a fixture is its teardown; teardowns run in reverse order of setup.
- `tmp_path` gives each test its own temp folder.
- `monkeypatch` sets attributes, environment variables, and the working directory; every change is undone when the test or fixture ends.
- `unittest.mock` (standard library) and the `mocker` fixture from `pytest-mock` patch objects; `mocker` undoes its patches at the end of the test.
- `create_autospec`, or `autospec=True` on `patch`, makes the double check call signatures, so a call with the wrong arguments fails as it would on the real object.

**Trap: patching the wrong name.** Patch the name where the code under test looks it up, not where it is defined. If `billing.py` does `from clients import PaymentClient`, patch `billing.PaymentClient`. Patching `clients.PaymentClient` leaves `billing` holding the real one, and the test calls the network.

## pytest-django

- A test or fixture that touches the database must request `db`, `transactional_db`, `django_db_reset_sequences`, or `django_db_serialized_rollback`, or carry `@pytest.mark.django_db`. Fixtures must request the fixture explicitly; the marker may not help inside a fixture because of fixture ordering.
- `db`: each test runs inside a transaction that is rolled back at the end (same as `django.test.TestCase`). Fast; the default.
- `transactional_db` (or `@pytest.mark.django_db(transaction=True)`): real transactions, so code that commits or relies on `on_commit` callbacks runs as in production. Slower; use only when the behavior needs it.
- `django_db_reset_sequences`: on top of `transactional_db`, resets auto-increment sequences, where the database supports it.
- Settings: the test run must point at local settings. Before the first run, print the active `DATABASES['default']['HOST']` (or the connection URL) and confirm it is local or a CI service. A production host is a stop.

## Time and randomness in Python

- Inject the clock or freeze it in the test. `freezegun` and `time-machine` are the common libraries [unverified: which one the project uses; check the lockfile].
- Seed `random` or inject a `Random` instance; Hypothesis manages its own seeding and replays failures from its database.


## Django's own test runner (verified 2026-12-19 against the Django 6.1 docs)

| Job | Command |
| --- | --- |
| Run one test | `python manage.py test orders.tests.test_refunds.RefundTests.test_rejected_when_already_refunded` |
| Stop at first failure | `python manage.py test --failfast` |
| Randomise order | `python manage.py test --shuffle` prints the seed; `--shuffle 12345` replays it. Tests stay grouped by test case class |
| Detect leaked state | `--reverse` runs test cases in the opposite order; combine with `--shuffle <seed>` |

- `--keepdb` keeps the test database between runs and still applies new migrations to it.

## Jest and Vitest with TypeScript (verified 2026-12-19 against Jest 30.5 and Vitest 5.1 docs)

Check `package.json` and the lockfile for which runner the project uses. If both or neither appear, ask M.

| Job | Jest | Vitest |
| --- | --- | --- |
| Run one test | `npx jest src/refund.test.ts -t "rejects an already refunded order"` | `npx vitest run src/refund.test.ts -t "rejects an already refunded order"` |
| Rerun failures | `npx jest --onlyFailures` | `npx vitest run --last-failed` |
| Coverage | `npx jest --coverage` | `npx vitest run --coverage` (needs `@vitest/coverage-v8` or the istanbul provider installed) |
| Randomise order | `npx jest --randomize --seed 1234` (needs the default `jest-circus` runner) | `npx vitest run --sequence.shuffle.tests --sequence.seed 1234` (`--sequence.shuffle.files` shuffles files) |
| Detect leaked state | `npx jest --randomize --seed <seed>` with the seed from the failing run, then the failing test alone; `--detectOpenHandles` separately lists timers or sockets that keep Jest from exiting | Keep `--isolate` on (the default); a test that passes only with `--no-isolate` relies on shared module state |

- `-t` matches the full test name, including enclosing `describe` names. Vitest also takes `file:line`.

**Fixtures and doubles.**

- Jest: `jest.fn`, `jest.spyOn`, `jest.mock`, `jest.useFakeTimers`. Config `restoreMocks: true` restores original implementations before every test; `clearMocks` only clears call records; `resetMocks` removes fake implementations without restoring originals. All three default to `false`.
- Jest `resetModules: true` gives each test a fresh module registry, so module-level state cannot leak between tests in one file.
- Vitest: `vi.fn`, `vi.spyOn`, `vi.mock`, `vi.useFakeTimers` with `vi.setSystemTime`, `vi.stubEnv` with `vi.unstubAllEnvs`, `vi.stubGlobal` with `vi.unstubAllGlobals`.

**Trap: `vi.mock` is hoisted.** Vitest moves every `vi.mock` call to the top of the file, before the imports. A factory that reads a variable declared in the file sees it uninitialised. Declare such values inside `vi.hoisted(() => ...)` and use its return value in the factory.

## Go testing (verified 2026-12-19 against `go help testflag` and `go doc testing`, Go 1.27)

| Job | Command |
| --- | --- |
| Run one test | `go test ./billing -run '^TestRefundRejectedWhenAlreadyRefunded$' -count=1 -v` |
| Rerun failures | No built-in flag. Collect failed names from `-json` output and pass them to `-run` |
| Coverage | `go test ./... -coverprofile=cover.out` then `go tool cover -func=cover.out` |
| Randomise order | `go test ./... -shuffle=on` prints the seed; `-shuffle=<seed>` replays it |
| Detect leaked state | `go test ./... -shuffle=on -count=20` repeats each test 20 times in shuffled order; add `-race` to find data races |

- `-run` splits the pattern on `/`, so `-run 'TestRefund/already_refunded'` targets one subtest.
- `-count=1` turns off the result cache. Only successful package results are cached, and only in package list mode (`./...` or named packages).

**Fixtures and doubles.**

- `t.Cleanup` registers teardown; cleanups run in reverse order of registration.
- `t.TempDir` gives a folder removed after the test and its subtests.
- `t.Setenv` and `t.Chdir` change process state and restore it afterwards.
- `net/http/httptest.NewServer` starts a local HTTP server for a fake of an outside API; call `Close` when done.
- The usual double is a small hand-written fake behind an interface at the boundary.
- `testing/synctest` runs a function in a bubble with a fake clock that advances only when every goroutine in the bubble is blocked. Check that the project's Go version has it with `go doc testing/synctest`.

**Trap: cached passes.** A line ending `(cached)` did not run the test in this session, so it cannot back a `VERIFY:` line. Add `-count=1`. A second trap: `t.Setenv` and `t.Chdir` cannot be used in a test that calls `t.Parallel`, or whose parent does, because they change the whole process.

## JUnit 5 and 6 with Spring (verified 2026-12-19 against the JUnit 6.1 user guide and Javadoc, Surefire 3.7, Gradle 9.9, Spring Framework 7.1, and JaCoCo docs)

Check the project's JUnit version in the build file; the ordering classes below appear in both the 5.x and 6.x Javadoc.

| Job | Maven | Gradle |
| --- | --- | --- |
| Run one test | `mvn test -Dtest=RefundServiceTest#rejectsAlreadyRefunded` | `./gradlew test --tests 'RefundServiceTest.rejectsAlreadyRefunded'` |
| Rerun failures | No built-in rerun of only failures; rerun the failing tests by name | Same; `--rerun` forces the test task to run even when Gradle thinks it is up to date |
| Coverage | JaCoCo plugin: `prepare-agent` then `report` goals; report at `target/site/jacoco/index.html` | `jacoco` plugin, task `jacocoTestReport`; report at `build/reports/jacoco/test/html` |
| Randomise order | Same for both (below) | Same for both (below) |

Randomise order in `src/test/resources/junit-platform.properties`:

- `junit.jupiter.testmethod.order.default=org.junit.jupiter.api.MethodOrderer$Random`
- `junit.jupiter.testclass.order.default=org.junit.jupiter.api.ClassOrderer$Random`
- `junit.jupiter.execution.order.random.seed=1234` replays an order. Without it, the seed is logged at `CONFIG` level.

**Detect leaked state.** Run the failing class alone, then with the seed from the failing run. In Spring tests, look for a test that changes a bean or singleton state without `@DirtiesContext`: the context is cached and shared by every later test with the same configuration.

**Fixtures and doubles.**

- `@TempDir` on a parameter or instance field gives each test its own folder; on a static field, the whole class shares one. Cleanup is `ALWAYS` by default.
- `@Transactional` on a Spring test rolls back after each test by default; `@Commit` or `@Rollback(false)` changes that.
- `@MockitoBean` and `@MockitoSpyBean` replace a bean in the Spring context.

**Trap: rollback hides work on other threads.** The test transaction is bound to the test's thread. Requests handled by a real server (`webEnvironment = RANDOM_PORT`), `@Async` work, and `REQUIRES_NEW` transactions run outside it, so they commit and are not rolled back. A second trap: each different set of bean overrides is a different context cache key, so mixing `@MockitoBean` sets across classes starts extra contexts and slows the suite. Name the same override field the same way in every class.

## RSpec (verified 2026-12-19 against the RSpec 3.13 docs and the SimpleCov README)

| Job | Command |
| --- | --- |
| Run one test | `bundle exec rspec spec/refund_spec.rb:42` (the example on line 42) |
| Rerun failures | `bundle exec rspec --only-failures`; `--next-failure` runs one failure at a time and stops |
| Coverage | SimpleCov: put `SimpleCov.start` at the very top of `spec_helper.rb`, before any application code is required |
| Randomise order | `bundle exec rspec --order random`; replay with `--seed 1234` |
| Detect leaked state | `bundle exec rspec --seed 1234 --bisect` prints the minimal command that reproduces an order-dependent failure |

- `--only-failures` needs `config.example_status_persistence_file_path` set; without it RSpec stops with an error.
- RSpec never calls `srand` itself. To make Ruby's `rand` follow the seed, call `Kernel.srand config.seed` in the config.

**Fixtures and doubles.**

- `let` is lazy and memoised per example; `let!` runs before each example.
- `before(:example)` runs per example. `before(:context)` runs once per group, and its state is shared by every example in the group.
- `instance_double` and `class_double` are verifying doubles: when the real class is loaded, stubbing a method it lacks, or calling with the wrong number of arguments, fails.

**Trap: verification needs the class loaded.** When the real class is not loaded, a verifying double checks nothing, so a run of one spec file can pass with a stale double. Run the full suite, or require the collaborator, before trusting it. A second trap: data created in `before(:context)` is shared across examples, so the first example that changes it leaks state to the rest.
