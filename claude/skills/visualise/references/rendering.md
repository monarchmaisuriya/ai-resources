# Rendering: the ladder, widget limits, the layout, the artifact ask, the ASCII tables

Read this file in full at workflow step 6 of `SKILL.md`.

## The ladder

Check which tools this session has, by name, before the first render. Use the highest rung that works. No rung writes a standalone HTML file or starts a local server.

| Rung | Use it when | How |
| --- | --- | --- |
| 1. Inline widget | A widget or page tool is present: in the Claude desktop app, `mcp__visualize__show_widget` (call `mcp__visualize__read_me` first); in Paseo, `html_render` (call `html_guide` first) | An HTML fragment or page with its script, rendered in the chat |
| 1b. Private artifact | The picture does not fit the widget limits below, and M said yes to the ask under "Artifact" | A page published with the `claude-artifacts` tools |
| 2. Mermaid | No widget tool, and the surface is known to render Mermaid (core section 2.4) | Walk: a state or sequence diagram, plus the step table below. Map: a flowchart of the same boxes and arrows, plus the box list below |
| 3. ASCII table | No widget tool, or you cannot tell, or you are a subagent | Walk: the table under "ASCII step table". Map: the list under "ASCII box list" |

- The tool names above are the ones this client offers. Another client may offer the same tools under another prefix, or none (for example a terminal session). When no widget tool is found, say so in one line and use rung 2 or 3.
- A widget that fails to render, or that M says they cannot see: drop a rung and say so (core section 2.4).

## Before the first widget of a session

1. Call `mcp__visualize__read_me` with the modules the picture needs: `interactive` always, plus `diagram` for a map or any picture with boxes and arrows. Follow its rules; they are the design system of that surface.
2. Read, in full: `~/.claude/skills/orchestrator/references/design/ADAPTATIONS.md` and the quality floor `~/.claude/skills/orchestrator/references/design/impeccable/reference/craft-floor.md` (core section 2.4). If a path cannot be read, continue with the tool's own guide alone and say so.

## Widget limits that shape the model

These come from `read_me`. Read it again in each session; it is the source, and this list is only what shapes a picture.

- About 680 px wide; the height fits the content. No nested scroll areas, no `position: fixed`, no full-screen.
- An HTML fragment only: no `<html>`, `<head>`, or `<body>`. Scripts run after the fragment finishes streaming, so build the controls in script.
- External scripts only from the CDNs `read_me` allows (for example `cdnjs.cloudflare.com`, `esm.sh`, `cdn.jsdelivr.net`, `unpkg.com`). No local files. The engine is written inline.
- Colours through the CSS variables `read_me` names; it must read well in dark mode.
- Round the numbers you display.
- `sendPrompt(text)` puts text in M's message box on click. Use it for the Ask buttons ("Reading the widget back"); M decides whether to send.

## Widget layout

Every widget uses this layout, top to bottom, in both views. A walk shows behaviour over time (`models.md`); a map shows structure at one level (`maps.md`). The reader is an engineer new to the code: the layout lets them see what is shown, follow one step or one box at a time, and see how sure each part is.

```
+------------------------------------------------------------+
| Question line: what is being shown                         |
| Watch line (walk) or level line (map): what to look for    |
+------------------------------------------------------------+
| Picture: walk = timeline; reached steps solid, rest faint   |
|          map  = boxes and arrows at one level              |
+------------------------------------------------------------+
| Detail card: walk = current step; map = selected box/arrow |
|   Step 4 of 6 . head . 60 s     or     worker . container  |
|   One plain sentence: what happened, or what it does       |
|   Walk: Now: <plain sentence> (was: <plain sentence>)      |
|   <tag> . <file:line | basis | check>   [Ask about this]   |
+------------------------------------------------------------+
| Controls: walk = Back Next | Scenario                      |
|           compare also: Jump to the difference             |
|           map  = Clear selection                           |
+------------------------------------------------------------+
| List (folded): walk = all steps; map = every box and arrow |
| Legend: one line, only when marks or colour carry meaning  |
+------------------------------------------------------------+
```

1. **Question line and second line.** Visible labels, one line each, at most about 12 words. The question restates M's question. In a walk, the watch line names the scenario in plain words and the one thing to look for. In a map, the level line names the level (`maps.md`) and the one thing to look for. Explanations stay in the chat text.
2. **Picture.** Walk: the form from `models.md`, "Choosing a form". Every step is drawn from the start: steps reached so far solid, later steps as faint marks with no text, so the reader sees the whole run and where it is in it. With the Predict toggle on, later steps are not drawn at all. Map: boxes and arrows at the named level, drawn as `maps.md` says. Every box and every arrow label is focusable. An SVG that holds focusable parts uses `role="group"` with an `aria-label`, never `role="img"`, which hides its parts from screen readers.
3. **Detail card.** Walk: the current step, with its position, side, and clock; one plain sentence (`models.md`, "Writing steps"); the state this step changed, as a plain sentence, "Now: the worker is running (was: not created)" (`models.md`, "Writing steps"); in a comparison, one line for the other lane's state at the same clock time, never "no event here"; the evidence, one line per side, with the side in words before the path ("Before the PR: server/workers.ts:122, verified"), never a side name joined to a path; the Ask button. Map: the selected box or arrow, with its name and level; one plain sentence on what it does; in a diff map, its mark (`changed`, `new`, or `removed`); the evidence; the Ask button. In both views the card is the only place the full evidence shows (`models.md`, "Evidence disclosure").
4. **Controls.** Each group has 4 or fewer choices.
   - Walk, main: Back and Next, with Next as the one primary button. The left and right arrow keys do the same.
   - Walk, secondary, set apart: the scenario picker and, in a comparison only, Jump to the difference (`compare.md`). Starting over is the scenario picker or a "Start over" button in the detail card at the last step. Play is added only when the question needs it (`models.md`, "Controls").
   - Map: Clear selection; the Escape key does the same. The level is named in the level line only. Another level is a new question, asked through the Ask button (`maps.md`).
5. **List.** Folded by default, in a `<details>` element named "Steps so far (n of total)" for a walk or "List view" for a map, so it does not repeat the picture on screen. Walk: every step reached, one row each: step number, short title, tag word. Map: every box and arrow, one row each: name, tag word, and in a diff map its mark. Each map row is a button that selects its item. The current step or selected box is marked with the word `current` or `selected`, never by colour alone.
6. **Outcome.** Walk only. Shown in the detail card at step 0 as where the run ends ("Ends: before the PR, reply at 20.7 s; after, the same"), so the reader knows what to watch for, and again at the last step. With the Predict toggle on, it shows at the last step only.
7. **Legend.** One line, only when colour, a mark, or a line style carries meaning, and it names each one ("dashed arrow: inferred"), including every marker drawn on the picture, such as a time-limit line.
8. **Accessibility.** Use the pre-styled controls from `read_me`, and never shrink one below 24 by 24 CSS px. Colour only through the `read_me` variables, never as the only signal. Text under 14 px uses `--text-secondary`, never `--text-muted`, to keep 4.5:1 contrast. Every click target, in HTML or SVG, is at least 24 by 24 CSS px at the 680 px width. Keyboard focus looks different from selection (for example a dashed outline for focus, a solid accent border for selection), so a keyboard user can tell where they are from what is chosen. Announce changes with `aria-live` on the position line and the plain sentence only, not on the evidence. Keep the screen-reader heading `read_me` asks for. An icon inside a button gets `aria-hidden`; an icon-only button gets `aria-label`.
9. **Self-check before rendering.** With the question line covered, could a newcomer say within 10 seconds what changed and why (walk), or what the main parts are and how they connect (map)? If not, cut until they could. For a map, also: is every box at the named level? A function or class on a container map is a defect: group it or remove it. Then check rules 1 to 8 by reading the widget code, and say in the chat text that these checks were done by reading, not by viewing.

States at the edges:

| Case | Behaviour |
| --- | --- |
| Walk, step 0, before Next | The detail card says "Press Next to start" and shows where the run ends (rule 6). Later steps show as faint marks (rule 2). With Predict on, neither shows |
| Walk, Back at step 0, Next at the last step | The control stays enabled and the card says "first step" or "last step"; a greyed-out button would give no reason |
| Walk, scenario changed mid-run | Back to step 0; the card says "Scenario changed: back to the start" |
| Map, nothing selected | The detail card says "Select a box or an arrow label to see what it is and where it comes from" |
| Diff map, no structure changed at this level | The card and the chat text say "This change touches no structure at this level" |

## Safety in the widget

- Text read from the repo, a PR, or a commit (names, comments, payloads, titles) enters the widget only through `textContent` or an escaped string, never `innerHTML` or template HTML (`~/.claude/skills/orchestrator/references/misuse-patterns.md`, "LLM and agent tools").
- No secrets, tokens, or real customer data in the widget. Use the shape of the data with dummy values.
- Keep the text clear of proxy-filter triggers (core rule 18): no database keyword right after a quote and a semicolon on one line.

## Artifact

A private artifact uploads the page, and any code it quotes, to a claude.ai link that only M can see at first. That is the one way code leaves the conversation, so it is never automatic, whatever the artifacts server's own default says.

Ask, in these words, and wait for a yes:

> This picture is too large for an inline widget. Publish it as a private artifact? The page, including the code it quotes from `<repo>`, goes to a claude.ai link that only you can see until you share it.

On yes: call the `claude-artifacts` `guide` tool with intent `other`, then with topic `pages`, before the first publish of the session, follow its page rules, and give M the link. On no: split into smaller widgets, or use rung 3.

## Reading the widget back

A widget's state reaches the agent only when the widget sends it. `mcp__ccd_session__read_widget_context` returns nothing for a widget that never shared anything, so do not rely on it alone.

- Give every widget an Ask button in the detail card that calls `sendPrompt` with these fields only:
  - Walk, "Ask about this step": the scenario, the side, the step number, the clock, and the step's `file:line` and tag. In a comparison, the side is the lane of the current event, or `both` when the step pairs an event on both sides.
  - Map, "Ask about this box" ("Ask about this arrow" when an arrow is selected): the view, the level, the box or arrow id, and its `file:line` and tag. Each id is a short token the agent assigns, such as `b3` or `a2`, never a box name, a label, or any other text from the repo.
- Never put step or box text, code, or comments from the source into the payload: once M sends it, it arrives as M's message. The text lands in M's message box; M sends it.
- When M asks about the state they reached without using the button, call `mcp__ccd_session__read_widget_context` if it is present. If it returns nothing, ask M which scenario and step, or which box, they are on.

## ASCII step table

Used for a walk at rung 3, by a subagent, and next to a Mermaid diagram at rung 2. One row per step. The rows below are an illustration of the format, not a real system:

```
scenario: consumer times out twice   seed: 42   side: head
#  | event            | state after                      | tag        | evidence
1  | receive msg-1    | in_flight=msg-1 attempt=1        | verified   | src/consumer.ts:31
2  | timeout (30 s)   | in_flight=none  visible_at=+30 s | verified   | src/consumer.ts:58
3  | receive msg-1    | in_flight=msg-1 attempt=2        | inferred   | steps 1-2 + queue redelivers on visibility expiry
4  | send to DLQ      | dlq=[msg-1]                      | unverified | check: read the queue's redrive policy
```

(DLQ: dead-letter queue, where a message goes after its last failed attempt.)

Below the table, list the assumptions and every `unverified` check, as in the chat text for a widget.

## ASCII box list

Used for a map at rung 3, by a subagent, and next to a Mermaid flowchart at rung 2. One row per box, then one line per arrow. The rows below are an illustration of the format, not a real system:

```
view: map   level: containers   question: what runs the order flow
box        | what it does               | tag        | evidence
api        | takes orders over HTTP     | verified   | deploy/api.yaml:3
worker     | sends confirmation emails  | verified   | deploy/worker.yaml:3
orders-db  | stores orders              | inferred   | DATABASE_URL in .env.example:4
arrows
api -> orders-db   writes orders   verified     src/api/orders.ts:22
api -> worker      queues a job    unverified   check: find the queue publish call
```

In a diff map, add a mark column (`changed`, `new`, `removed`). Below the list, list the assumptions and every `unverified` check, as for the step table.
