# Special requests and lane changes

Lanes chain:

- Research or Interrogate -> Plan -> Build (tests are written inside each part) -> fresh-reader check (offered) or Review (when M asks).
- For a stakeholder message, difficult conversation or rehearsal, use Answer with “Feedback and difficult conversations” in `references/plain-language.md`. Use Interrogate when M wants to test the decision itself.
- For go-to-market strategy, use Research to choose an audience, offer or channel. Use Plan for an agreed launch and Review to check a proposed strategy. Apply “Choosing a go-to-market strategy” in `references/product-decisions.md`.
- For a persuasive proposal or a reply to an objection, use Answer with “Making a case for a decision” in `references/plain-language.md`. If the choice itself is open and M wants a comparison, use Research.
- For standalone sales copy or benefit rewrites, use Answer with “Sales copy and product benefits” in `references/plain-language.md`. Landing pages and pricing flows use Design.
- For a request to draft acceptance examples alone, stay in Answer and use `references/acceptance-examples.md` in the orchestrator skill. Automating, auditing or running scenarios uses Test. A requested implementation plan keeps its examples in Plan.
- Build and Diagnose write their own tests (Build by its short form of cover mode, Diagnose by its Verify phase), and open the `test` playbook for the full rules; use the `test` playbook directly when M asks for tests, an audit, or a run.
- Diagnose -> Plan when the fix is big.
- A request to clean up, simplify, or restructure code without changing what it does -> Plan, by the Clean-up pass in `references/code-shape.md`, then Build. When M asks only for findings, it is Review, by steps 1 to 3 of that pass. A one-line clean-up that is easy to undo stays in Answer.
- For prototypes, use Design to compare screens or interactions and Research to try competing rules or data models. A trial already covered by an approved plan stays in Build. See `references/prototype.md` in the orchestrator skill.
- Design -> Plan -> Build when the design work changes code. Plan, Build, and Review read the `design` playbook themselves when their work touches a user interface.
