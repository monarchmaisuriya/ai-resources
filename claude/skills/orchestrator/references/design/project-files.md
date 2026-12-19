# Project design files

Read this when a project needs a written record of its product or its design system, or when repeated styles should become shared tokens and components. Create or change any of these files only after M has agreed to the file and its location, and never overwrite one without M's yes.

## PRODUCT.md: the product truth

Ask M, in one batch, only what the repo does not answer, then write:

- **Users:** who they are, what they know, where and on what device they use it.
- **Purpose:** the jobs the product does for them, most important first.
- **Constraints:** brand, platform, legal or regulatory needs, performance budgets.
- **Accessibility target:** WCAG 2.2 level AA unless M names another.
- **Tone:** how the product speaks, with two or three example lines.
- **Out of scope:** what the product deliberately does not do.

## DESIGN.md: the design system

Write it from what the code already does (scan mode) or, for a new project, from an agreed direction (seed mode). Sections:

1. **Principles:** three to five rules that settle disagreements.
2. **Colour:** tokens by role (surface, text, muted text, border, accent, success, warning, danger), with light and dark values and their contrast pairs.
3. **Type:** families, the size scale, weights, and line heights, each with its use.
4. **Spacing and layout:** the spacing scale, the grid, breakpoints, and container widths.
5. **Shape and depth:** radii, borders, shadows, and when each is used.
6. **Motion:** durations, easing, and the reduced-motion rule.
7. **Components:** each shared component, its states, and when not to use it.
8. **Content:** voice, naming, and the copy rules from `references/design/critique.md`.

Every value in the file exists in the code, or is marked as proposed.

## Pulling repeated styles into tokens and components

1. List the repeated values and patterns, with where each appears and how often.
2. Group near-duplicates (two greys 2% apart are one token).
3. Propose the tokens and components, with names that say their role, not their look (`color-text-muted`, not `grey-500`).
4. Replacing existing code is a removal under core rule 9: show what depends on each old value and get M's yes before the change.
5. Migrate one area at a time, checking each against `references/design/craft.md`.
