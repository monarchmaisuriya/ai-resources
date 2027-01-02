# Design playbook

M is the person you are working for. M makes every decision this playbook sends to them.

This playbook is about interface design: what a person sees and does on a screen. System design (contracts, reliability, threat models) is `references/design-checklist.md`.

## When it runs

- **As the lane:** M asks for interface design work itself: a design direction, a critique or audit of an interface, an accessibility audit, a user flow, interface copy. The output is findings, a design direction or a requested in-chat prototype, in the reply shape of core section 2.
- **Inside another lane:** the plan, build, and review playbooks send you here when their work touches a user interface. Read this file, then return to that playbook's own steps.
- **For visuals made for M:** not the steps below. Core section 2.4 names what to read: the display tool's own guide and `references/design/craft.md`.

Design work that changes code is never done from this playbook alone. It chains: Design -> Plan -> Build, with the sign-off and checks those playbooks require.

## Steps

1. Read `references/design/craft.md` in full before any interface edit or judgement. It is the floor.
2. Pick the row below that fits the task and read that file in full. Read further files only when it names them.
3. Every path here is relative to the skill folder, like every playbook path.
4. Before reading any file under `references/design/intent/`, read `references/design/ADAPTATIONS.md`; it adjusts those files to these rules.
5. When this playbook is the lane, present the findings, direction or requested prototype in chat. Stop for M before changing project code. Implementation goes through Plan and Build.
6. When a subagent is handed a file, give it the absolute path of that file and of `references/design/craft.md`, and, for any file under `references/design/intent/`, also of `references/design/ADAPTATIONS.md`.

## Which file for which task

| The work | File |
| --- | --- |
| The quality floor for any interface edit, and for an HTML visual made for M | `references/design/craft.md` |
| A prototype or comparison of interface alternatives | `references/prototype.md` |
| A new page (landing, competitor comparison, marketing, new app screen) or a new visual direction; page modes (deciding, doing a task, reading) | `references/design/pages.md` |
| Behavioural design, onboarding drop-off, nudges, reminders, repeat use, progress tracking, streaks or personalised suggestions | `references/design/behavior.md` |
| A critique or audit of an existing interface; interface copy (labels, errors, empty states) | `references/design/critique.md` |
| A project's `PRODUCT.md` or `DESIGN.md`; turning repeated styles into tokens and components | `references/design/project-files.md` |
| Native iOS or Android screens, a native audit, moving a design between sizes or platforms | `references/design/native.md` |
| UX reasoning: the problem, research, flows, navigation, states and edge cases, ethics, measurement, handoff | `references/design/intent/intent.md`, which routes to one file per discipline |
| Every state a screen needs and edge cases, in depth | `references/design/intent/fortify.md` |
| An accessibility audit, in depth | `references/design/intent/include.md`, then `references/design/intent/references/accessibility-foundations.md` |
| Ethics audit or deceptive patterns to refuse, with severities | the anti-pattern catalog in `references/design/intent/intent.md`, then `references/design/intent/references/ethical-design.md` |
| A heuristic review, in depth | `references/design/intent/evaluate.md` |
