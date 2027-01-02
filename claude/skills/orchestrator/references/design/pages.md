# New pages and design direction

Read this when M wants a new page (a landing page, a marketing page, a new app screen) or a new visual direction. For a change to an existing page, keep its direction and use `references/design/craft.md` and `references/design/critique.md`.

## Page modes

Every page is mainly one of three. Name the mode first; it sets the rules.

| Mode | The visitor is | What the page does |
| --- | --- | --- |
| Deciding | Weighing whether to act (sign up, buy, book) | One clear promise, proof, one primary action repeated at natural stopping points; the visual style may carry the page |
| Doing a task | Working: an app screen, a dashboard, a form | Density, speed, and predictability; style stays quiet and consistent; no hero, no marketing copy |
| Reading | Learning: docs, articles, help | Measure, hierarchy, navigation within the page, and search; nothing competes with the text |

## Skeleton by mode

The first screen is what shows before any scroll at a laptop size and at a phone size (for example 1280 by 720 and 390 by 844 CSS px). Check both.

| Mode | Layout skeleton | On the first screen | Density |
| --- | --- | --- | --- |
| Deciding | One column of sections, each with one job; full-width bands are fine | The promise heading, one supporting sentence, the primary action, and a real view of the product | Low: one idea per section, generous space between sections |
| Doing a task | App frame: navigation, a page header with the page title and its main action, then the work area (table, form, or detail) | The current object's name and state, the main action, and the first rows of real data | High: compact rows that still meet the target sizes in `references/design/craft.md`, aligned columns, numbers right-aligned |
| Reading | A text column of 45 to 75 characters, an optional in-page contents list beside it on wide screens | The title, a one-line summary, the date or version, and the start of the text | Medium: space follows the heading levels, not decoration |

Density rules that hold in every mode:

- Space separates groups; borders and boxes are for real containers (a dialog, a table, a card that is itself a clickable object).
- One primary action per view. Secondary actions are quieter, not just smaller.
- In a doing page, a person scans before they read. Put the value they compare (status, amount, date) in a fixed column, not inside a sentence.
- In a reading page, nothing moves or competes beside the text column while the person reads.

## Failure patterns

Each pattern below has a sign you can spot in the code or a render, and the change that fixes it.

| Pattern | How to spot it | Change |
| --- | --- | --- |
| Generic hero | A large heading that could sit on any product ("Work smarter, together"), a stock or abstract image, two buttons of equal weight | State what the product does and for whom; show the real product; keep one primary action |
| Card soup | Every section is a grid of same-sized cards with an icon, a title, and two lines; nothing is ranked | Decide which item matters most and give it more room; use a list or a table when items share fields |
| Unlabelled chart | Axes with no units, a legend the reader must match by colour, no stated takeaway | Label the axes with units, label series on the lines or bars, and write the takeaway as the chart title |
| Dashboard wall | Ten or more charts of equal size with no order | Lead with the two or three numbers the person acts on; move the rest behind a link or tab |
| Feature list without results | "Real-time sync. AI insights. Integrations." | Tie each feature to what the visitor gets: "Edits appear for your whole team within a second" |
| Fake proof | Logos, counts, or quotes with no source | Use real ones with their source, or leave a marked empty slot (see Ask once) |
| Marketing inside the app | A hero banner or promotional copy on a task screen | Remove it; task screens show the work |
| Hidden next step | The main action sits below a long introduction on a phone | Move the action into the first screen, and repeat it after the detail |

## Ask once

Before designing, collect in one batched question to M (core section 2.6), only what the code, the repo, and `PRODUCT.md` do not already answer:

1. Who the page is for and the one thing they should do or understand.
2. What is real and can be shown: product screenshots, numbers, customers, quotes. Nothing else may be shown as proof.
3. Brand constraints: an existing design system, colours, type, tone.
4. What the page must not look like (a competitor, a past version).

## Direction

Propose a direction before building: the mode, the structure (sections in order and the job of each), the type pairing, the colour roles, the spacing scale, the imagery, and one distinctive move that makes the page its own. Show it as a short list in the plan, with any rejected option and why. Wait for M's sign-off (core rule 4).

## Structure for a deciding page

For a sales or pricing page, apply “Sales copy and product benefits” in `references/plain-language.md`. Check each plan against the same task. If an advertised benefit requires a higher tier, make that visible before the action.

A typical order to adapt:

1. The promise: what it is, for whom, and the result, in one heading and one sentence, with the primary action.
2. Proof the promise is real: the product itself (a screenshot or live demo) before claims.
3. How it works: three to five steps or features, each tied to a result for the visitor.
4. Evidence: demonstrate the claimed result with the product. Keep any measured result tied to its conditions.
5. Answer the concern most likely to change the choice, such as setup effort or privacy. Use “Making a case for a decision” in `references/plain-language.md`. Say when the current plan is a better fit.
6. The action again, with what happens after the click.

For plan selectors, use “Test how an offer is understood” in `references/design/behavior.md`. Make the amount due today, renewal terms and assumptions behind a saving visible before selection. Check what a short-term buyer would pay.

## Competitor comparisons

Lead with who should choose each option and the constraint that changes the answer. Disclose when the seller is writing. Choose the structure that answers the buyer’s question.

- **Replacing one product.** Start with the reason to switch. Walk through export, import, permissions and what may be lost. Offer a reversible test on a copy and say when staying put is safer.
- **Building a shortlist.** Explain inclusion criteria and group options by the tasks they handle well. Include the existing workaround where viable. Give one disqualifying condition per option.
- **Choosing between two products.** Run the same task on both and show where effort, limits or outcomes diverge. If neither product is yours, keep the comparison focused on those two.

Compare the lowest plan that actually supports the task for the same seats, usage, currency and term. Include minimums, required extras and overages. Separate one-time migration work from recurring charges. For example, at eight seats a $9 monthly seat price with a ten-seat minimum costs $90 per month. A $10 seat price with no minimum costs $80. A lower advertised rate can cost more.

Explain the consequence of each material difference in prose. Mark unknowns explicitly. A feature missing from a plan description may still exist. Use the dated record in “Profiling a competitor” in `references/product-decisions.md` and recheck affected claims across pages when terms change. Give each page a distinct decision to resolve. Combine pages that only swap names or reverse their order.

## Sweep before handing over

Re-read the page against `references/design/craft.md`, then check:

- The promise is understood in 5 seconds by someone who has never heard of the product.
- Every claim is real and traceable; any gap is a marked slot, not an invention.
- There is one primary action per view.
- The page works at 320px and at 1920px, in both colour modes if it has two, and with the keyboard alone.
- No pattern from the Failure patterns table is present; if one is kept on purpose, the plan says why.
- The first screen, at both laptop and phone size, holds what the Skeleton by mode table asks for.
