# Critique, audit, and interface copy

Read this to judge an existing interface: a critique (is it good for its people and purpose), an audit (does it meet the floor in `references/design/craft.md`), or a review of its words.

## How to run a critique

1. **Name the purpose.** Who uses this screen, what they came to do, and what the product needs from them. If the project has a `PRODUCT.md`, read it first. If the purpose is unknown, ask M before judging.
2. **Name the mode.** Read `references/design/pages.md`, section Page modes: deciding, doing a task, or reading. A choice that is right in one mode is wrong in another.
3. **Walk the main task** step by step, as a first-time user and as a returning one. Note every point where the person has to stop, guess, remember something from an earlier screen, or undo a mistake.
4. **Check the heuristics below,** each with the screen and element where it fails.
5. **Run the audit** against `references/design/craft.md`. Say which lines were checked by reading and which by a render.
6. **Rank the findings** by severity, then write the report.

Use two passes when you can: one fresh subagent judges the screens with only the file paths and the purpose, while you run the audit. Compare the two before writing the report. Findings that only one pass found get a second look.

## Walking a task flow

Use this for step 3 of the critique. Write the walk down as a numbered list; each step is one screen or one decision.

1. **Set the start.** Name the entry point (a link, a notification, a search) and what the person knows at that moment.
2. **Set the goal.** One finished outcome, such as "invoice sent to the client", not "uses invoices".
3. **For each step, ask four questions.** Will the person know what to do here? Will they see the control that does it? Will they connect the control's label to their goal? After acting, will they see that it worked?
4. **Mark every "no".** Record the screen and the element. Separate what you observed from what a person might do next. Treat predictions as hypotheses and name a check that would distinguish them.
5. **Branch at each likely mistake.** Follow one wrong path per step: a wrong click, an invalid value, a lost connection. Check that the way back exists and keeps the work.
6. **Repeat as a returning user.** Count the steps and clicks. Identify repeated work that can safely be skipped. Keep checks that protect consent, accuracy or recovery when the risk remains.
7. **Repeat with the keyboard alone and at 200% zoom.** Note any step that becomes impossible.
8. **Record the end state.** What confirms success, and what the person can do next.

## Finding the cause of friction

When the question concerns adoption, drop-off or a proposed nudge, use `references/design/behavior.md` to check who had the opportunity to act and how to measure the outcome.

For a consequential stall, locate the first point where the task breaks. Use the distinction to pick a remedy.

- **Finding the action.** Check what competes for attention and whether the control is visible at the relevant screen size and reachable by keyboard.
- **Understanding the choice.** Check whether the label, consequences, cost and information needed to decide are available together. Ask what the person expects before revealing the result.
- **Acting and recovering.** Check pending, rejected and uncertain outcomes. After a timeout, can someone tell whether the action took effect and recover without submitting twice?

For example, repeated taps on Save could mean delayed feedback. First check whether the taps sent multiple requests and whether the interface showed a pending state. A clearer label will not fix missing feedback. Verify a proposed change against the failed step and check for new errors or loss of control. Avoid inferring a mental state from clicks or predicting a conversion gain from a design principle.

For progress tracking or personalised suggestions, revisit the same task after a break or a change of preference. Use the corresponding section of `references/design/behavior.md`. Compare the saved state, what the screen promises and the next action available by keyboard.

For sales copy, trace the strongest promise from the page to the action it offers. Use “Sales copy and product benefits” in `references/plain-language.md`. Flag a mismatch even when each sentence sounds plausible alone. For example, a trial advertised as free needs to disclose automatic billing and the first charge before sign-up if it renews automatically.

For a recommendation badge or popularity prompt, apply “Check prompts and incentives” in `references/design/behavior.md`. Compare the screen with and without the badge. Can the reader still identify the best fit for their task, see the cost and decline? Flag any default counted as an endorsement.

On a comparison page, apply “Competitor comparisons” in `references/design/pages.md`. Recompute the total for one realistic buyer, then change the seat count or a required capability. Check that the verdict changes when the better fit changes. Flag any comparison that treats an unknown as a missing feature.

For a cross-channel task, use “Verify the handoff” in `references/design/intent/journey.md`. Resume an older view after the task finishes elsewhere. Check the action still offered, who can see the saved details and whether the outcome is counted twice.

## Worked example

A short critique of a "Delete workspace" settings screen, to show the shape of a finding and of the report.

**Purpose and mode.** Admins remove a workspace they no longer need. Mode: doing a task.

**Walk.** Start: the admin opens Settings, then General. Goal: the workspace is gone and members are told.

1. The "Delete workspace" button sits at the top of the page, styled as the primary blue button. The admin sees it, but so does anyone changing the workspace name.
2. Clicking it opens a dialog titled "Are you sure?" with "Cancel" and "OK".
3. After "OK", the page reloads to the home screen with no message.

**Findings.**

| Severity | Where | What the person experiences | Change |
| --- | --- | --- | --- |
| P1 | Settings, delete button | A destructive action is the most prominent control on a page used mostly for renaming (Errors are prevented) | Move it to a separate "Danger zone" section at the bottom, styled as destructive, not primary |
| P1 | Delete dialog | "Are you sure?" and "OK" do not say what is lost: 14 projects, files, and member access (Error recovery, copy rules below) | Title "Delete Acme Marketing?"; body lists what is removed; button "Delete workspace"; ask the person to type the workspace name because the action cannot be undone |
| P2 | After deletion | No confirmation; the admin cannot tell whether it worked or whether members were told (Status is visible) | Show "Acme Marketing was deleted. 6 members were notified." on the landing screen |

**Keep.** The dialog traps focus and returns it on cancel. A later change must not lose that.

**Not checked.** Behaviour on mobile widths and with a screen reader.

## Heuristics

| Check | It fails when | A symptom you can point at |
| --- | --- | --- |
| Status is visible | An action gives no feedback, or a wait has no sign of progress | "Save" is clicked and nothing changes for 3 seconds; the person clicks again and saves twice |
| Words match the user's world | Labels use internal names, codes, or system terms | A filter labelled "SKU state: ARCHIVED_SOFT" on a shop owner's screen |
| Control and exit | There is no undo, no cancel, or no way back without losing work | Closing a half-filled dialog with Escape discards every field with no warning |
| Consistency | The same thing has two names, looks, or positions | "Workspace" in the menu, "Project" on the page title, for the same object |
| Errors are prevented | A destructive or costly action is one slip away | "Delete all" sits next to "Download all", same size and colour |
| Recognition over recall | The person must remember a value, a code, or a rule from elsewhere | Step 3 asks for the order number that was shown only on step 1 |
| Fast paths | Frequent users have no shortcut, bulk action, or default | Archiving 40 messages takes 40 separate clicks |
| Focus | Decoration or secondary content competes with the main task | A promotional banner sits between the search box and its results |
| Error recovery | An error message does not say what happened and what to do | "Something went wrong (code 500)" with no retry and no saved input |
| Help in place | Needed guidance lives only in separate docs | A field asks for a "tax ID" with no hint of its format or where to find it |

## Cognitive load

Flag a screen when it asks for more than about 4 decisions at once, shows more than one primary action, hides the next step below secondary content, or makes the person compare items that are not side by side.

## Severity

| Level | Meaning |
| --- | --- |
| P0 | Blocks the task, loses data, misleads, or fails accessibility for a whole group of users |
| P1 | The task succeeds only with effort, help, or a workaround |
| P2 | Slows people down or causes repeated small mistakes |
| P3 | Polish: inconsistent but harmless |

## Report

Findings follow the finding format of the `review` playbook when a review runs, and core section 2.5 otherwise. Map severity: P0 -> blocking; P1 -> must-verify, or blocking when it stops a core task; P2 and P3 -> note. Each finding names the screen and element, what the person experiences, the heuristic or floor line, the severity, and a concrete change. Close with what works and should be kept, so a later change does not remove it, and with what was not checked.

## Interface copy

Words are part of the interface. Check and write them by these rules:

- **Buttons name the action and its object:** "Save draft", "Delete 3 files", not "OK", "Submit", or "Yes".
- **One name per thing,** used the same way on every screen.
- **Errors say what happened, why if it helps, and what to do next,** in that order, without blame: "Card declined. Try another card or contact your bank."
- **Empty states** say what will appear here and give the first step: "No invoices yet. Create your first invoice."
- **Loading text** says what is happening when the wait is long: "Importing 1,200 contacts".
- **Success** confirms the result and the next step, or stays quiet when the result is visible.
- **Confirmation dialogs** repeat the action and its cost in the title and on the button: "Delete project?" with "Delete project", never "Are you sure?" with "OK".
- **Front-load:** the important word goes first in labels, headings, and list items.
- **Plain words,** short sentences, sentence case, no jargon the user does not use.
- **Accessibility:** link text makes sense on its own; icons without text have a label; images have alt text that says what they show or are marked decorative.
- **Localisation:** no text built from fragments; plurals and dates come from the locale; leave room for longer text.

### Copy patterns, before and after

| Situation | Before | After | Why |
| --- | --- | --- | --- |
| Field error | "Invalid input" | "Enter a phone number with the area code, such as 020 7946 0000" | Names the field's need and shows a valid value |
| Server error | "Error 503" | "We could not save your changes. Your text is kept. Try again in a minute." | Says what happened, that work is safe, and what to do |
| Permission error | "Access denied" | "Only workspace admins can change billing. Ask an admin to make this change." | Says who can act and the next step |
| Empty, first use | "No data" | "No reports yet. Reports appear here after your first export. Create a report" | Says what will appear and gives the first step |
| Empty, no results | "0 results" | "No orders match 'refund' in March. Clear the date filter" | Repeats the query and offers the likely fix |
| Confirmation of an undoable action | Dialog: "Archive this chat?" | No dialog. Toast: "Chat archived. Undo" | Undo is cheaper for the person than a question |
| Destructive and final | "Are you sure?" with "OK" | "Delete 3 files permanently?" Body: "They cannot be recovered." Button: "Delete files" | Names the object, the count, and the cost; the button repeats the verb |
| Success | "Success!" | "Invoice sent to Dana Lee. Due 14 March." | Confirms the result with the details the person will check |
| Long wait | "Loading..." | "Importing 1,200 contacts. About 2 minutes left." | Says what and how long |

Rules for destructive actions, beyond the table:

- The destructive button is never the default focus and never the primary colour.
- When the action cannot be undone and the loss is large (many items, other people affected), ask the person to type the object's name or the count.
- Put "Cancel" text on the safe button, not "No". The dialog is not a yes-or-no quiz.
- After the action, say what was removed and who was told.
