# Project design files

Read this when a project needs a written record of its product or its design system, or when repeated styles should become shared tokens and components. Create or change any of these files only after M has agreed to the file and its location, and never overwrite one without M's yes.

## PRODUCT.md: the product truth

Ask M, in one batch, only what the repo does not answer, then write:

- **Users:** who they are, what they know, where and on what device they use it.
- **Purpose:** the jobs the product does for them, most important first.
- **Constraints:** brand, platform, legal or regulatory needs, performance budgets.
- **Accessibility target:** the checks in `references/design/craft.md` plus any stricter project requirements.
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

## Reading an existing design system before adding to it

Do this before proposing any new token, component, or page style. A new value that duplicates an old one is the most common way a system decays.

1. **Find where values live.** Search for a token file (CSS custom properties on `:root`, a theme object, a design-tokens JSON file) and a component folder. Note the naming pattern.
2. **List what exists for the job.** Before adding a colour, list every colour token by role. Before adding a component, search for one with the same purpose under another name (a "Modal" may already exist as "Dialog" or "Sheet").
3. **Check how it is used, not only how it is defined.** Count uses of each token. A token defined but never used is a candidate to reuse or remove; a literal value used 30 times is a missing token.
4. **Note the exceptions.** Search for literal hex values, px sizes off the scale, and inline styles. Each is either a gap in the system or a mistake; say which.
5. **Reuse, then extend, then add.** Use an existing token or component if it fits. Add a variant to an existing component before making a new one. Add a new token only for a new role, and name the role.
6. **Write down what you found** in the plan: the files read, the tokens and components reused, and any new value with its reason.

## A minimal token set

A small set that covers most screens. Names say the role; values are placeholders to replace with the project's own.

| Group | Tokens | Note |
| --- | --- | --- |
| Colour | `color-surface`, `color-surface-raised`, `color-text`, `color-text-muted`, `color-border`, `color-accent`, `color-on-accent`, `color-focus`, `color-success`, `color-warning`, `color-danger` | Each has a light and a dark value; each text and surface pair is checked for contrast |
| Space | `space-1` to `space-8` mapped to 4, 8, 12, 16, 24, 32, 48, 64 px | One scale for padding, margin, and gap |
| Type | `font-body`, `font-heading`, `text-sm`, `text-base`, `text-lg`, `text-xl`, `text-2xl`, `leading-body`, `leading-heading` | `text-base` is at least 16px |
| Shape | `radius-sm`, `radius-md`, `radius-full`, `border-width` | One radius per size of element |
| Depth | `shadow-raised`, `shadow-overlay` | One light source |
| Motion | `duration-fast`, `duration-base`, `easing-standard` | Durations within 150 to 300 ms; all set to near zero under reduced motion |

In CSS, light and dark values can sit together:

```css
:root {
  color-scheme: light dark;
  --color-surface: light-dark(#ffffff, #121417);
  --color-text: light-dark(#1b1d21, #e6e8eb);
  --color-text-muted: light-dark(#5b616b, #a4abb6);
  --color-accent: light-dark(#2457d6, #7fa3ff);
  --space-2: 8px;
  --space-4: 16px;
}
```

In this sample, each text colour reaches at least 6:1 on its surface, and the accent reaches 6:1 against white. The values are placeholders: re-check every pair against `references/design/craft.md` after replacing them. `light-dark()` only works where `color-scheme` allows both modes.

## Pulling repeated styles into tokens and components

1. List the repeated values and patterns, with where each appears and how often.
2. Group near-duplicates (two greys 2% apart are one token).
3. Propose the tokens and components, with names that say their role, not their look (`color-text-muted`, not `grey-500`).
4. Replacing existing code is a removal under core rule 9: show what depends on each old value and get M's yes before the change.
5. Migrate one area at a time, checking each against `references/design/craft.md`.
