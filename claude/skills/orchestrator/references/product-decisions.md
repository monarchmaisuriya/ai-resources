# Product decisions

Use the relevant section inside the current brief, plan or review. Carry forward dated observations, the unresolved question and the result that would change the choice. Keep customer examples anonymous. A proposed interview, pilot or rollout gives no permission to contact users or change a live system.

## Choosing what to build

Start with the decision M can make now. Identify the user, their next real task, the current workaround and the cost of leaving it alone. If the buyer and user differ, check who can authorize a switch. Separate requests, observed attempts, completed tasks and repeat use.

Compare the leading option with the strongest alternative and doing nothing against the same constraint. Give the best case against the leading choice. If both explanations lead to the same next action, recommend it and say what remains unresolved. If they diverge, choose the smallest check that distinguishes them.

For a feature recommendation, name the smallest change worth shipping, the competing work it displaces and one difficult case the change must handle. Describe what users can rely on without promising unbuilt capabilities.

For example, a team can either improve search or fix missing documents. Replay failed searches against the index as it was at the time. If the documents were absent, ranking could never have returned them. If they were present but buried, investigate ranking. Keep both counts if both failures occur.

## Diagnosing a sales handoff

Trace one buying account from campaign response to a useful result. Record the offer it saw, the need it expressed, permission to follow up, the next owner and the expected response time. A download alone establishes neither buying intent nor permission for a sales call.

1. Agree on what moves an account forward. For example, a buyer requests a demo for a supported use case, sales accepts the request, the demo takes place and the buyer decides. Record rejected, deferred and unanswered requests separately. Return a reason to the campaign owner when the offer attracts people the product cannot serve.
2. Count distinct accounts at each step for the same entry period. Keep repeat contacts and multiple campaigns attached to one account. Report pending decisions separately and compare groups with equal time to respond. Do not assign the full sale to every touch or infer causation from the last click.
3. Find the first avoidable loss. Check routing and response delays before changing the pitch. If meetings happen but buyers decline, compare the promise with the demonstration and record the reason in the buyer’s terms. Test one change against a comparable group and check paid use, cancellations and unwanted contact.

Example. Of 40 demo requests from distinct accounts, 30 fit the offer. Of those, 18 reached a rep and 12 have no owner. Six of the 18 booked. Report both 6/18 among routed accounts and 6/30 among eligible accounts at the same cutoff. Fix assignment first. The missing 12 tell us nothing about the pitch.

## Checking adoption and growth

Use only the checks relevant to the claim. For a claim about where users drop out or why they rarely adopt a feature, read “Define the opportunity” and “Choose a change” in `references/design/behavior.md`.

- **Survey.** Define who experienced the benefit and when. Keep eligible, invited, responding and valid answers to the item separate. Report the fraction among valid answers alongside response coverage. Check whether respondents returned at the next natural opportunity. Missing responses give no verdict on satisfaction.
- **Observed choices.** Check what alternatives were visible and available. A preselected option can survive checkout without being noticed. Separate explicit selections from unchanged defaults and leave the reason unknown unless supported.
- **Repeat use.** Compare people who started under similar conditions and had the same time to return. Separate those who left from those who have yet to reach their next opportunity. If one group values the benefit more, check its size and actual use before generalizing.
- **Growth.** Keep one unit, window and definition of active. For a period comparison, classify each account once by its opening and closing state. Split arrivals into first-time and returning accounts. Track activity within the period separately. Expected closing count = opening count + new + returning from inactivity − lost. Reconcile this with the reported close before interpreting the rate. Show unexplained differences and check cutoffs, duplicates and definition changes. With a zero opening count, report absolute change only.

Example. Starting with 80 teams, 18 new, 4 returning and 12 lost gives 90. A reported 93 leaves 3 unexplained. The movements imply 12.5% growth. The dashboard implies 16.25%. Neither establishes that existing teams stayed longer.

## Synthesizing customer research

Start with the decision and inventory the interviews, support conversations and lost deals already available. Record the period, how people entered the sample and whether the material may be reused. If records are sparse, use the gaps to plan neutral questions about a recent event. Never manufacture respondents to fill a segment.

Group observations by the task, trigger, previous workaround, reason for switching or staying, and outcome. Keep the person’s wording separate from your interpretation. Count distinct people or buying accounts and disclose the unit. Three tickets and a follow-up interview about one failed import describe one incident. Repeated incidents can reveal severity without increasing the number of affected customers.

For each theme, include a contrary case and a check that could change the conclusion. If none was found, say which group is missing. A working customer profile should predict an observable difference in needs or behavior. Drop invented biography. Use anonymized paraphrases by default and require permission before publishing an identifiable quotation.

## Estimating reachable demand

Define a decision and a unit before counting. For a team subscription, count buying teams once even if several people report the same issue. Specify the region, period, qualifying task and who can approve a purchase.

- **Check the problem.** Recruit across contrasting outcomes, including people who stayed with a workaround or abandoned setup. Reconstruct the last real attempt, its frequency, cost and consequence. Ask the buyer separately about the last comparable purchase. Record who was unreachable and which groups the sample misses.
- **Check the scale.** Use interviews to identify likely explanations. Test frequency against a broader count of eligible accounts with the same task and time window. If reported pain is common but observed attempts are rare, check offline work and missing events before projecting demand. Keep conflicting results visible.
- **Bound the estimate.** Start with eligible accounts, narrow to those reachable through the proposed channel, then apply a plausible purchase range and a delivery limit. Label assumptions, avoid overlapping segments and show which uncertain input could reverse the decision. Compare with an independent estimate where possible and investigate gaps before combining figures.

Example. Of 1,000 eligible teams, the channel reaches 200 this quarter. At an assumed 5–10% purchase rate among those reached, 10–20 might buy. With 12 onboarding slots, plan for 10–12 starts at most under these assumptions. Eight enthusiastic interviews cannot establish that purchase rate. If the plan needs 15 starts, resolve capacity before spending more on recruitment.

## Profiling a competitor

Start with the decision the profile should inform. For a shortlist, give each option the same brief pass covering target buyer, task, current offer, principal constraint and why the buyer might switch. Include substitutes such as doing the work manually. Investigate further only where uncertainty could change the choice.

For a deeper profile, keep one dated record per product. Use the same fields for your own offer.

- **Positioning and reach.** Separate the audience addressed from customers known to use the product. A displayed logo alone establishes no current contract, usage volume or satisfaction. Visibility in search cannot establish market share.
- **Workflow and limits.** Walk through the buyer’s task, including setup, a failure case and moving data out. Record plan, region, version and test date. Distinguish what worked, what was advertised, what was inferred and what remains unknown. A blocked trial leaves the workflow untested.
- **Commercial terms.** Capture billing unit, minimum commitment, required extras, renewal terms and the cost at a representative workload. Keep negotiated terms separate from public offers. When prices disagree, compare dates, currencies and billing periods before calling it a price change.
- **Decision.** Name a buyer who would prefer this option and one who would struggle. Attach each judgment to a specific observation, give a competing explanation and identify the next check that could change the recommendation.

On refresh, compare like-for-like records. Preserve the prior observation, date the change and flag affected comparisons for review. If a feature disappears from the pricing grid, check whether it moved tiers, changed names or was withdrawn before revising the verdict. Recheck volatile terms before reuse. Keep private notes out of public copy.

## Maintaining a product marketing brief

For repeated messaging work, reuse the current brief or summarize it inside the requested deliverable. Record the audience, buying trigger, current alternative, distinguishing capability and outcome in one paragraph. Separate the user’s task from the buyer’s reason to pay. Label an intended audience as a hypothesis until observed behavior supports it.

For each material promise, record which tier can deliver it, setup conditions, what demonstrates it, the strongest objection and the date checked. Distinguish released behavior from plans. When positioning changes, identify the old claim, the new scope and affected pages, demos and sales replies. Keep unresolved contradictions visible and withhold the disputed promise.

Example. Scheduled exports become available on the team plan while existing individual accounts keep them. Separate new purchases from grandfathered accounts. Check the pricing grid, upgrade prompt and renewal email against both cases before claiming that everyone must upgrade.

## Choosing a go-to-market strategy

Start with one decision. Which customers should get which offer first, how will they reach it, and what would justify another round? For an existing product, distinguish a new buyer from an upgrade or a switch between plans. Describe what would happen without the launch.

1. **Pick the first group.** Compare the most promising groups on the urgency of the task, the cost of switching, access to the buyer and the ability to deliver. Name the event that makes a customer look for a change, who uses the product, who pays and who can block adoption. Say which group to defer and why.
2. **Define the offer.** Show how the customer completes one task today and what the product changes. Specify what the price covers, the billing unit, limits and setup work. Give the strongest reason to stay with the current method and a demonstration that would address it. Label untested pricing as a proposal. A trial signup alone says little about willingness to pay.
3. **Choose a route.** Compare self-service, direct sales or a partner where each is plausible. Trace one customer from first contact to a useful result and payment. Who reaches the buyer, answers questions, handles setup and owns renewals? Check sales time, partner fees and support capacity before recommending a route. If a partner and direct sales both touch an account, count the customer once and record both interactions.
4. **Bound the first launch.** Name the owner, audience size, spending limit, support hours and review date. Walk through the offer, checkout and first task before opening access. Check that the demo, pricing page and support replies agree. Identify who can pause enrollment and how existing customers will be supported during a pause. A plan grants no permission to spend, publish or contact anyone.
5. **Decide what to do next.** Use “Testing a pilot” for expansion and stop conditions. Track eligible accounts, signups, first useful results, payments and returns over comparable windows. Adapt the order to the buying process. If people sign up but stall at setup, inspect that step before buying more traffic. If payment or return data is still immature, give the next review date.

**Example.** Two channels each cost $600 including staff time. After the same 30 days, channel A has 60 signups and 3 new paying accounts. Channel B has 20 signups and 5 new paying accounts. A costs $10 per signup versus $30 for B, but $200 per payer versus $120. If B needs two onboarding hours per payer and only six hours remain, cap the next batch at three new payers or test a shorter setup. Check repeat use and margin before expanding. With no payers, report spend and zero conversions and leave cost per payer undefined.

## Testing a pilot

- Define the smallest useful result in the user's terms. Compare the current method and the proposed one on the same representative tasks, including a hard failure. Measure through acceptance, including setup, manual review, retries and corrections. If the case depends on a future vendor improvement, also test today's capability.
- Bound the trial by participants, hours or cost. Record what the team does for users. Check whether users can repeat the task without that help when it next comes up. For a one-time task, check completion and downstream corrections instead.
- Separate software acceptance from the decision to expand. Name who decides, when evidence will be mature, the outcome that warrants expansion and the harm that stops it. If results are incomplete, keep the decision open and name the missing observation. Label proposed thresholds and unknown owners explicitly.

Example. A bulk editor may pass every save test while doubling manual corrections. Compare time per accepted record with the previous workflow and check corrections after the next reconciliation. A faster save alone cannot justify expansion.
