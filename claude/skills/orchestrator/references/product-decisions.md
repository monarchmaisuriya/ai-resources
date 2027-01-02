# Product decisions

Use the relevant section inside the current brief, plan or review. Carry forward dated observations, the unresolved question and the result that would change the choice. Keep customer examples anonymous. A proposed interview, pilot or rollout gives no permission to contact users or change a live system.

## Choosing what to build

Start with the decision M can make now. Identify the user, their next real task, the current workaround and the cost of leaving it alone. If the buyer and user differ, check who can authorize a switch. Separate requests, observed attempts, completed tasks and repeat use.

Compare the leading option with the strongest alternative and doing nothing against the same constraint. Give the best case against the leading choice. If both explanations lead to the same next action, recommend it and say what remains unresolved. If they diverge, choose the smallest check that distinguishes them.

For a feature recommendation, name the smallest change worth shipping, the competing work it displaces and one difficult case the change must handle. Describe what users can rely on without promising unbuilt capabilities.

For example, a team can either improve search or fix missing documents. Replay failed searches against the index as it was at the time. If the documents were absent, ranking could never have returned them. If they were present but buried, investigate ranking. Keep both counts if both failures occur.

## Checking adoption and growth

Use only the checks relevant to the claim. For a claim about where users drop out or why they rarely adopt a feature, read “Define the opportunity” and “Choose a change” in `references/design/behavior.md`.

- **Survey.** Define who experienced the benefit and when. Keep eligible, invited, responding and valid answers to the item separate. Report the fraction among valid answers alongside response coverage. Check whether respondents returned at the next natural opportunity. Missing responses give no verdict on satisfaction.
- **Observed choices.** Check what alternatives were visible and available. A preselected option can survive checkout without being noticed. Separate explicit selections from unchanged defaults and leave the reason unknown unless supported.
- **Repeat use.** Compare people who started under similar conditions and had the same time to return. Separate those who left from those who have yet to reach their next opportunity. If one group values the benefit more, check its size and actual use before generalizing.
- **Growth.** Keep one unit, window and definition of active. For a period comparison, classify each account once by its opening and closing state. Split arrivals into first-time and returning accounts. Track activity within the period separately. Expected closing count = opening count + new + returning from inactivity − lost. Reconcile this with the reported close before interpreting the rate. Show unexplained differences and check cutoffs, duplicates and definition changes. With a zero opening count, report absolute change only.

Example. Starting with 80 teams, 18 new, 4 returning and 12 lost gives 90. A reported 93 leaves 3 unexplained. The movements imply 12.5% growth. The dashboard implies 16.25%. Neither establishes that existing teams stayed longer.

## Testing a pilot

- Define the smallest useful result in the user's terms. Compare the current method and the proposed one on the same representative tasks, including a hard failure. Measure through acceptance, including setup, manual review, retries and corrections. If the case depends on a future vendor improvement, also test today's capability.
- Bound the trial by participants, hours or cost. Record what the team does for users. Check whether users can repeat the task without that help when it next comes up. For a one-time task, check completion and downstream corrections instead.
- Separate software acceptance from the decision to expand. Name who decides, when evidence will be mature, the outcome that warrants expansion and the harm that stops it. If results are incomplete, keep the decision open and name the missing observation. Label proposed thresholds and unknown owners explicitly.

Example. A bulk editor may pass every save test while doubling manual corrections. Compare time per accepted record with the previous workflow and check corrections after the next reconciliation. A faster save alone cannot justify expansion.

Adapted from [Founder Decisions](https://github.com/smukh/founder-decisions/tree/0f69c2c990bb06f19bf8ea086c135ce56667bad8), especially its product brief, first users, product-market fit and growth guides.
