# Ethical Design

## Anti-Pattern Remediation Guide

The master skill catalogs anti-patterns. This document explains how to fix them — and how to design the ethical alternative from the start.

### Deceptive Patterns → Honest Alternatives

**Bait and Switch → Consistent Delivery.** What you show is what you deliver. If a button says "Download," it downloads. If a link says "Learn more," it teaches. Test by asking: if a user described what just happened, would their description match the label they clicked?

**Trick Questions → Plain Language Choices.** Every option should be stateable as an affirmative: "Yes, send me emails" / "No, don't send me emails." Never use double negatives ("Uncheck to not receive..."). Never combine multiple consents into one checkbox. Test by reading the question aloud — if a colleague gets confused, users will too.

**Visual Misdirection → Equal Visual Weight.** When presenting choices, the "decline" or "opt-out" option should be equally visible — same size, same visual weight, same position prominence. The user's preferred choice, not the business's preferred choice, should determine which option they pick. Test: cover the page with your hand and peek — can you see both options equally?

**Hidden costs.** Show the full price before commitment. If tax or delivery depends on location, identify the estimate and when the final total will be known.

**Confirmshaming → Neutral Opt-Out.** Opt-out text should be factual, not emotional. "No thanks" is fine. "No thanks, I hate saving money" is manipulation. The test is simple: would you say the opt-out text to someone's face without feeling embarrassed?

**Sneak into Basket → Explicit Additions Only.** Nothing enters a cart, plan, or order without a deliberate user action. Pre-selected add-ons, bundled insurance, and automatic upsells all fail this test. If the user didn't click "add," it shouldn't be there.

### Default Manipulation → Respectful Defaults

**Optional consent.** Start with optional permissions off. Explain the effect of each choice and let the person change it later.

**Opt-Out Burden → Symmetrical Effort.** The effort to leave should mirror the effort to join. If signing up takes one click, cancellation should take one click. Check how easily a person can find cancellation and confirm that future charges have stopped.

**Forced Continuity → Clear Trial Endings.** Before a trial ends: notify the user (email and in-app, not just email). On the transition day: require explicit confirmation before charging. After charging: provide easy refund for the first billing period. Making cancellation hard doesn't create loyal customers — it creates resentful ones who warn others.

### Urgency Fabrication → Honest Scarcity

**Fake Timers → Real Deadlines Only.** If a deadline is real (event starts at 8pm, sale ends Sunday), show it. If there's no real deadline, don't invent one. A timer that resets when the page refreshes is not a deadline — it's a lie.

**Fabricated Scarcity → Actual Inventory.** If you show stock levels, they should be real. "Only 2 left" when you have 2,000 in the warehouse is fraud by implication. If demand genuinely fluctuates, show real-time data. Otherwise, don't show numbers at all.

**Fake Social Proof → Real Activity.** "15 people are viewing this" should reflect actual concurrent viewers, not a random number generator. Fabricated social proof is straightforward deception. Real social proof (verified reviews, actual purchase counts) builds genuine trust.

### Addictive Design → Respectful Engagement

**Infinite Scroll → Natural Boundaries.** Pagination, "load more" buttons, or session summaries create natural stopping points. Give the reader an explicit choice to continue.

**Variable Ratio Reinforcement → Predictable Value.** Notifications should arrive because something meaningful happened, not because the algorithm determined this is the optimal moment to re-engage. Content should be organized, not randomly dispensed. The value should be in the content, not in the unpredictability of its delivery.

**Streak Manipulation → Progress Without Punishment.** If you track streaks, breaking one should carry no penalty. "You had a 30-day streak! Start a new one?" is fine. "You lost your 30-day streak forever" is manufactured loss aversion. Keep previous completions visible after a missed day.

---

## Check constraints and consequences

Identify the markets, audience, data collected and actions with lasting effects. Keep product policy, design recommendations and confirmed obligations separate. Flag unresolved compliance questions for qualified review before release.

| Flow | Check before release |
| --- | --- |
| Registration and tracking | Which data is essential? Can people refuse optional tracking and still complete the task? |
| Trials and renewals | Can a person find the first charge, amount, frequency and cancellation path before accepting? |
| Accounts used by children | Check age-appropriate explanations, protective defaults, purchasing controls and any required guardian involvement. |
| Personalised ranking | Show why an item appeared and how to change the setting. Check the result after a refresh. |
| Withdrawal and deletion | Verify that pending jobs and downstream copies respect the change. State any retention limits and exceptions. |

### Review the tradeoffs

1. Name the intended benefit and everyone affected, including people who do not use the product directly.
2. For each affected group, describe one foreseeable harm and how someone could detect it. Include perspectives missing from the initial review.
3. Compare the proposed default with a less intrusive way to meet the same need. Test refusal, correction and recovery with real tasks.
4. Assign each unresolved risk a check, an owner and a condition for pausing rollout. Revisit those checks after release.

## Consent Design Patterns

Consent is not a checkbox. It's a design system.

### Principles of meaningful consent

**Informed:** The user understands what they're consenting to. This means plain language, specific descriptions, and concrete examples — not legal abstracts or blanket permissions. "We'll use your location to show nearby restaurants" is informed. "We process data to improve our services" is not.

**Specific:** Each consent is for one specific purpose. Bundled consent ("By using this service you agree to X, Y, Z, and also W") is not meaningful consent. Separate purposes get separate choices.

**Freely given:** The user can say no without losing access to the core service. If saying no makes the product unusable, consent wasn't free — it was coerced. The exception: when data processing is genuinely necessary for the service (you can't use a mapping app without sharing your location).

**Revocable:** The user can withdraw consent as easily as they gave it. A consent given with one toggle should be revocable with one toggle, in the same location, with the same effort.

**Timely:** Consent is requested at the moment it's relevant, not in a batch during onboarding. Ask for location permission when the user first accesses a location feature, not during account creation.

### Consent interface patterns

**Layered disclosure:** Present a summary first ("We'd like to use your location to show nearby restaurants"), with a path to full detail ("Learn more about how we use location data"). The summary must be accurate and complete enough to make a real decision; the detail is for those who want it.

**Granular controls:** Separate toggles for separate purposes. Cookie consent should offer granular choices (analytics, marketing, personalization), not just "accept all / reject all." Permission dashboards should show each permission individually with clear descriptions.

**Just-in-time consent:** Request permissions when the user encounters the feature that needs them, with context that explains why. "To save your route, we need access to your location" at the moment of saving is far more meaningful than a bare permission prompt during onboarding.

**Consent receipts:** Show the user what they've consented to, when, and how to change it. A privacy dashboard that lists active consents with modification dates and one-click revocation is the gold standard.

**Re-consent for material changes:** When you change how you use data, don't bury it in a terms-of-service update. Re-request consent for the specific change, with clear explanation of what changed and why.

### Common consent failures

- Consent walls that block the entire service until the user agrees to non-essential data processing
- "Accept all" buttons that are visually dominant while "Manage preferences" is small and gray
- Consent flows that take one click to accept but seven clicks to customize
- Withdrawal paths hidden in account settings behind three layers of navigation
- Preselected optional permissions
- Bundled consent that combines essential service terms with optional marketing consent
- Consent prompts that appear on every visit because rejection isn't stored (deliberately or through incompetence)
