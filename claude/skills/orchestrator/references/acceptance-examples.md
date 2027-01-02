# Acceptance examples

Use this guide for behaviour-driven development (BDD), scenario reviews and rules where different interpretations produce different outcomes. For a straightforward requirement, a single concrete example in the current plan can be enough.

## Discover the rule

Name the outcome the user needs. Separate the rule, examples that illustrate it and questions the examples leave open. Compare the requested behaviour with the current contract and observed behaviour. Mark any difference as a proposed change until decided.

Find two cases where changing one fact should change the result. For example, when two seats remain and someone requests three, should the system reserve two or reject the whole request? Both policies can pass an ordinary booking test. Check existing decisions first. If they leave this open, surface the choice before turning either answer into an assertion.

When turning a customer story into examples, separate the promised behavior from the reported business result. For an import preview, check that a rejected row is identified and cannot silently enter the approved batch. Track time saved separately. Confirm that the proposed rule is part of the contract before automating it.

## Write the examples

Use the project's own terms. Given establishes only the relevant starting facts. When names one action or event. Then states the outcome a caller can observe. Include a second observable consequence when it distinguishes a correct result from a partial failure. Describe clicks or storage details only when they are part of the contract.

Suppose the agreed rule is that a booking must reserve every requested seat or none. Each row starts with a fresh session.

```gherkin
Feature: Group reservations
  Scenario Outline: Reserve the entire group or leave availability unchanged
    Given a session with 2 seats available
    When a group of <requested> requests a reservation
    Then the reservation is <result>
    And the available seat count is <remaining>

    Examples:
      | requested | result    | remaining |
      | 1         | confirmed | 1         |
      | 2         | confirmed | 0         |
      | 3         | declined  | 2         |
```

Use an outline when the same rule applies to several independent inputs. A table attached to a step supplies data for a single case. Split scenarios when the action or rule changes. Keep shared setup short and leave decisive facts visible.

## Automate and verify

- For a request to draft examples only, return the scenarios and unresolved questions. Identify them as unrun. For automation, use the project's existing runner. Ordinary parameterized tests can exercise the same examples without a new dependency.
- Exercise one case at a time through the public entry point. Keep state local to the case. A step definition translates the words into an action or assertion. Keep the expected result independent of the implementation and avoid a second copy of the business rule in the test.
- With executable feature files, check each step resolves to exactly one definition. Missing or ambiguous bindings are setup failures. A dry run can check discovery but cannot prove the rule.
- Compare the intended examples with the actual cases run, including each outline row. Check filters, excluded tags, skipped cases and pending steps. Report missing evidence even on a zero exit code. Link each rule to the test that proves it in the existing report.
- When a rule changes, revise its examples and corresponding tests together. Check that a plausible defect breaks the right case. In the booking example, rejecting exact capacity should fail the second row. Consuming seats on rejection should fail the last row even if the response says “declined”.
