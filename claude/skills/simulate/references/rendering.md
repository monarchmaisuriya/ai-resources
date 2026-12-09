# Rendering: the ladder, widget limits, the artifact ask, the step table

Read this file in full at workflow step 6 of `SKILL.md`.

## The ladder

Check which tools this session has, by name, before the first render. Use the highest rung that works. No rung writes a standalone HTML file or starts a local server.

| Rung | Use it when | How |
| --- | --- | --- |
| 1. Inline widget | A widget tool is present: in the Claude desktop app, `mcp__visualize__show_widget` (call `mcp__visualize__read_me` first) | An HTML fragment with its script, rendered in the chat |
| 1b. Private artifact | The simulation does not fit the widget limits below, and M said yes to the ask under "Artifact" | A page published with the `claude-artifacts` tools |
| 2. Mermaid | No widget tool, and the surface is known to render Mermaid (core section 2.4) | A state or sequence diagram, plus the step table below |
| 3. ASCII step table | No widget tool, or you cannot tell, or you are a subagent | The table under "ASCII step table" |

- The tool names above are the ones this client offers. Another client may offer the same tools under another prefix, or none (for example a terminal session). When no widget tool is found, say so in one line and use rung 2 or 3.
- A widget that fails to render, or that M says they cannot see: drop a rung and say so (core section 2.4).

## Before the first widget of a session

1. Call `mcp__visualize__read_me` with the modules the simulation needs: `interactive` always, plus `diagram` when it draws boxes and arrows. Follow its rules; they are the design system of that surface.
2. Read, in full: `~/.claude/skills/orchestrator/references/design.md`, `~/.claude/skills/orchestrator/references/design/ADAPTATIONS.md`, and the quality floor `~/.claude/skills/orchestrator/references/design/impeccable/reference/craft-floor.md` (core section 2.4). If a path cannot be read, continue with the `read_me` rules alone and say so.

## Widget limits that shape the model

These come from `read_me`. Read it again in each session; it is the source, and this list is only what shapes a simulation.

- About 680 px wide; the height fits the content. No nested scroll areas, no `position: fixed`, no full-screen.
- An HTML fragment only: no `<html>`, `<head>`, or `<body>`. Scripts run after the fragment finishes streaming, so build the controls in script.
- External scripts only from the CDNs `read_me` allows (for example `cdnjs.cloudflare.com`, `esm.sh`, `cdn.jsdelivr.net`, `unpkg.com`). No local files. The engine is written inline.
- Colours through the CSS variables `read_me` names; it must read well in dark mode.
- Round the numbers you display.
- `sendPrompt(text)` puts text in M's message box on click. Use it for "ask about this step" buttons; M decides whether to send.

## Safety in the widget

- Text read from the repo, a PR, or a commit (names, comments, payloads, titles) enters the widget only through `textContent` or an escaped string, never `innerHTML` or template HTML (`~/.claude/skills/orchestrator/references/misuse-patterns.md`, "LLM and agent tools").
- No secrets, tokens, or real customer data in the widget. Use the shape of the data with dummy values.
- Keep the text clear of proxy-filter triggers (core rule 18): no database keyword right after a quote and a semicolon on one line.

## Artifact

A private artifact uploads the page, and any code it quotes, to a claude.ai link that only M can see at first. That is the one way code leaves the conversation, so it is never automatic, whatever the artifacts server's own default says.

Ask, in these words, and wait for a yes:

> This simulation is too large for an inline widget. Publish it as a private artifact? The page, including the code it quotes from `<repo>`, goes to a claude.ai link that only you can see until you share it.

On yes: call the `claude-artifacts` `guide` tool with intent `other`, then with topic `pages`, before the first publish of the session, follow its page rules, and give M the link. On no: split into smaller widgets, or use rung 3.

## Reading the widget back

A widget's state reaches the agent only when the widget sends it. `mcp__ccd_session__read_widget_context` returns nothing for a widget that never shared anything, so do not rely on it alone.

- Give every widget an "Ask about this step" button that calls `sendPrompt` with the scenario, the side, the step number, the clock, and the step's `file:line` and tag only. Never put step text, code, or comments from the source into the payload: once M sends it, it arrives as M's message. The text lands in M's message box; M sends it.
- When M asks about the state they reached without using the button, call `mcp__ccd_session__read_widget_context` if it is present. If it returns nothing, ask M which scenario and step they are on.

## ASCII step table

Used at rung 3, by a subagent, and next to a Mermaid diagram at rung 2. One row per step. The rows below are an illustration of the format, not a real system:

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
