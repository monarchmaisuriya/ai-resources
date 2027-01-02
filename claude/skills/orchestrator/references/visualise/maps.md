# Maps: structure at one zoom level

Read this file in full at step 4 of `references/visualise.md` when the view is a map: how the code is put together. Behaviour over time is a walk (`references/visualise/models.md`). The evidence rules in `references/visualise/models.md` ("Evidence in the model", "Evidence disclosure") apply to maps too. The layout, controls, and fallbacks are in `references/visualise/rendering.md`.

## Rules

1. **Name the level first.** Pick one, and write it in the level line:
   - **system:** the system as one box, with the people and outside systems it talks to;
   - **containers:** the pieces that run or store on their own: services, processes, databases, queues, plugins loaded by a host;
   - **components:** the modules inside one container;
   - **data model:** the entities and how they link.

   Code level (functions and classes) only when M asks for it.
2. **Find the boxes from the source, read-only.** Containers come from deploy files, manifests, and start scripts; components from folders and module entry points; the data model from schema files or type definitions. Each box has a name, one plain sentence on what it does (`references/visualise/models.md`, "Writing steps"), a tag, and its evidence.
3. **Find the arrows.** An arrow is `verified` when the source directly establishes the labelled relationship (`file:line`), such as a call, import or declared foreign key; `inferred` when it follows from config (a service name in a deployment template, a host loading a plugin by its manifest); `unverified` otherwise, with the check that would settle it. Each arrow has a short plain label ("writes orders").
4. **Check the level.** Before rendering, compare every box with the named level. A box one level too deep (a function on a container map, a class on a component map) is grouped into its parent or removed. Reason: drawn structure views tend to drift down to code level; this check stops that.
5. **Size: at most 12 boxes.** More than 12: group them into one box per folder or deployable piece, say so in the chat text, and let "Ask about this box" open a group as the next map. Reason: the widget is about 680 px wide (`references/visualise/rendering.md`, "Widget limits that shape the model"), and every label must stay readable at that width.
6. **Draw.** Boxes and arrows in SVG inside the widget, through the `read_me` `diagram` module.
   - Each box shows its name and, under it, what it does in 5 words or fewer. The tag word shows in the detail card and the list, and through the line style: solid for `verified`, dashed for `inferred`, dotted for `unverified`, named in the legend.
   - Arrow labels never overlap a box, and never cover more than half of their own line: the gap between two boxes is at least twice the label's width, or the label is shortened ("lists", not "lists memories"; the card gives the full sentence), or it sits beside the line.
   - The empty card names everything that can be selected ("Select a box or an arrow label"), and the arrow of a selected link takes the selection colour too.
   - Each box and each arrow label is focusable, with a hit area of at least 24 by 24 CSS px, and selects into the detail card. Tab order follows reading order: boxes first, then arrow labels (draw lines in a back layer and the focusable labels in a layer after the boxes). The folded list (`references/visualise/rendering.md`, "Widget layout", rule 5) mirrors them.
7. **Diff map, for a change.** Same level, same layout as the map of the base. Find the changed files with `git diff --name-only <base> <head>` (the base as `references/visualise/compare.md` defines it) and map each file to its box:
   - a box whose files changed is `changed`;
   - a box that exists only at head is `new`; only at base, `removed`;
   - an arrow added or dropped is `new` or `removed`.

   The mark is a word on the box and in the list, never colour alone. A change that touches no structure at the named level says so (`references/visualise/rendering.md`, "States at the edges").

## Tracing a user action

For a project overview, pick one representative action from an actual entry point. For a library or command-line tool, use a public call or command. Follow it to an observable result. Keep the same names for these parts in a later walk or lesson.

- Give each part a useful starting file in its evidence when available. In the detail card, use the arrows to show who calls it and what it uses. Separate imports from runtime calls. An installed package alone proves neither a live integration nor a call.
- Highlight the connections used by the action without moving the boxes. Keep unrelated parts readable. If the question is about ordering, state changes or retries, show those in a walk.
- Check each hop against a directed arrow. For example, when an API publishes a job and a worker polls the queue, both calls point **to** the queue. Describe the job passing through it without inventing a direct API-to-worker call or reversing the poll. End the trace at an unknown boundary and name the missing evidence.
- Before drawing, check that IDs are unique, every arrow resolves to visible boxes, and each cited line supports the claim at the chosen revision. After grouping, merge duplicate links with the same meaning and omit links that became internal to a group. Preserve distinct operations and genuine recursion. Check each side of a diff independently.

## Moving between levels

A map shows one level. To see inside a box, M asks about it ("Ask about this box" sends its id and level), and the next map is the level below, for that box only. A question that spans structure and behaviour gets the map first, then a walk.

## Example (illustration of the format, not a real system)

The rows follow the format in `references/visualise/rendering.md`, "ASCII box list". For example, a containers map of an order flow lists `api`, `worker`, `orders-db`, and `mail-queue`, each with its role, tag, and `file:line`, then the arrows between them.

Not on this map, because they are a level too deep: the `createOrder` handler and the retry helper. They belong on a components map of `api`.
