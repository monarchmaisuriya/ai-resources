# Prototypes that answer a question

Use this guide when a decision depends on trying a design or a rule. Stay in the current playbook. To explain how existing code behaves, use the walk in `references/visualise.md`. To test a proposed change, identify the uncertainty first.

State the decision, the smallest realistic task that separates the options and the observation that would change the recommendation. Set a stopping point before adding detail. If both the interface and the rules are uncertain, isolate whichever could rule out the other first. Keep the other fixed during comparison.

## Comparing interfaces

Read `references/design/craft.md` before comparing interfaces. Follow the display rules in core section 2.4. When M wants alternatives, make each one test a different priority. Keep the same sample data, viewport, starting state and task. Use the existing interface as a baseline when available. For a single requested direction, show that direction alone.

- For example, compare finding an overdue invoice in a sortable list with handling invoices one at a time in a queue. Give both the same overdue items and the same correction task. A colour change alone would tell us little about navigation.
- Show alternatives together when each has enough space. Otherwise switch between them with labelled controls. Keep equivalent selections aligned. Give each version a way back to the same starting point so actions in one cannot change another's test data.
- For an interaction question, make the disputed action and its recovery usable. Exercise both with a keyboard when a preview is available. Name any simulated parts. A static comparison can support a layout judgement. Claims about completion time or error rates need observations.

## Trying a rule or data model

Choose the smallest executable example the question needs, such as a local test, a command loop or an interactive model. Start from a repeatable fixture. Show the relevant state, available actions and what changed after each action, including rejected actions. Provide a reset or a replayable sequence.

Try a normal path and the shortest sequence likely to violate the rule. For example, for an API that promises one draft per request key, save a draft, time out after the write, then retry with the same key. Check both the returned ID and the number of saved drafts. Then submit identical content with a fresh key to check that a legitimate second draft is still possible.

Keep exploratory state isolated from real accounts and persistent project data. If the answer depends on a specific database guarantee or service behaviour, a simulation only shows the consequences of the assumption. Verify the guarantee separately or leave it open.

## Closing the trial

Stop when the question is settled or the budget runs out. In the current reply, brief or plan, record the decisive task, observed result, limitations and resulting choice. If inconclusive, name the smallest remaining check. Preserve a requested prototype. Keep exploratory code out of the production change unless explicitly selected and verified through the normal build process. Use the existing cleanup rules for scratch files.
