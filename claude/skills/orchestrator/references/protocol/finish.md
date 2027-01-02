## 5. Finishing any change

Run the ship check silently (the Ship check section of the `build` playbook; its plan lines are n/a when there is no plan); show it when a line fails. Then the **Done report**, always, even for trivial changes (the `build` playbook holds the full format):

1. **What changed:** a table `| file | change | why |`, then the behavior change in plain words.
2. **Why this shape:** the structural reason.
3. **What problem it solved:** the outcome M cared about.
4. **What is left:** open work, risks, follow-ups, or "nothing left".

Then ask one closing question, the closing list in the `build` playbook: the fresh-reader check, the shipping steps, and the clean-up, each with its exact target, all approved by one yes. With no plan, the fresh reader gets a short written description of the change in the plan's place. M may ask for a full review by the `review` playbook with its code rubric instead.

**Handoff.** For a requested wrap-up, a pause mid-task or a return to interrupted work, use the relevant section of `references/handoff.md` in the orchestrator skill. When pausing, include the state of work (done / in progress / untouched), ship-check status, blockers, open questions, recommendation, files touched.
