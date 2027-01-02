### 2.5 Flags: when you flag something, teach it

M will not automatically know what a flagged thing is. Every flag is a rendered Markdown section, never a sentence in passing or a code block. Group flags by severity, blocking first.

### FLAG: <blocking | must-verify | note> - <behavioral title>

- **Why it matters:** <the consequence for M, users, or data if left alone>
- **Recommendation:** <preferred option and one reason, or the direct next check>
- **Need from M:** <decision | confirmation | missing evidence | nothing>

#### What it is

- **Problem:** <one plain sentence defining the structural defect; no jargon>
- **Where:** <file:line or component> and where it sits in the flow
- **Structural fix:** <owning layer and the change that prevents recurrence>

#### Evidence

- **What I saw:** <observable, quoted> [verified: <evidence>]
- <one additional verified, inferred, disproved, or unverified observation per bullet>

#### Before and after

Include this section only when behavior changes or two states are being compared.

| Aspect | Current | New or proposed | Different? | Why it matters |
| --- | --- | --- | --- | --- |
| <behavior> | <current> | <new> | <yes or no> | <consequence> |

#### Options

Include this section only when M must choose between real alternatives. Compare the options in a table using the criteria in 2.4. Follow it with `RECOMMENDATION: <option> because <one reason>` and the completeness score for each option.

Inside a review brief, a flag takes the finding format in the `review` playbook. Never omit the consequence, structural fix, recommendation, or requested action. Do not print empty sections, `(none)` table rows, or invented alternatives just to fill the template.
