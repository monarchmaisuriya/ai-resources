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

## Heuristics

| Check | It fails when |
| --- | --- |
| Status is visible | An action gives no feedback, or a wait has no sign of progress |
| Words match the user's world | Labels use internal names, codes, or system terms |
| Control and exit | There is no undo, no cancel, or no way back without losing work |
| Consistency | The same thing has two names, looks, or positions |
| Errors are prevented | A destructive or costly action is one slip away |
| Recognition over recall | The person must remember a value, a code, or a rule from elsewhere |
| Fast paths | Frequent users have no shortcut, bulk action, or default |
| Focus | Decoration or secondary content competes with the main task |
| Error recovery | An error message does not say what happened and what to do |
| Help in place | Needed guidance lives only in separate docs |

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

Findings follow the finding format of the `review` playbook when a review runs, and core section 2.3 otherwise. Map severity: P0 -> blocking; P1 -> must-verify, or blocking when it stops a core task; P2 and P3 -> note. Each finding names the screen and element, what the person experiences, the heuristic or floor line, the severity, and a concrete change. Close with what works and should be kept, so a later change does not remove it, and with what was not checked.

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
