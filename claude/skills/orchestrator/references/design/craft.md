# Craft floor

Read this just before any interface edit, and before making an HTML visual for M. It is the floor: a change that breaks a line here is not done. A project's own design system and M's stated choices come first, and this file fills the gaps they leave. The accessibility lines are a floor that no project choice lowers.

## Verify

Check each line by reading the code, and by looking at a render when one is possible. Say which way each was checked.

- **Contrast (WCAG 2.2 level AA):** body text needs at least 4.5:1 against its background. Large text (24px, or 18.66px bold), icons that carry meaning, focus rings, and control borders need at least 3:1. Check every state, not only the resting one: hover, disabled, placeholder, text on images.
- **Targets:** anything clickable is at least 24 by 24 CSS pixels, 44 by 44 on touch screens, with space between neighbours so a thumb hits one.
- **Type:** body text 16px or larger on the web; lines 45 to 75 characters long; line height about 1.4 to 1.6 for body, tighter for headings; a scale of 4 to 6 sizes with clear steps, not a new size per element.
- **Spacing:** one spacing scale (for example 4, 8, 12, 16, 24, 32, 48, 64). Related items sit closer than unrelated ones, so grouping is visible without borders.
- **Depth:** one light source; shadows and borders used for one job each (lift or separate), not stacked.
- **Tokens:** colours, sizes, radii, and shadows come from named variables, never one-off literals scattered through the code.
- **States:** every control and screen state the change can reach exists and is designed (see States below).
- **Motion:** 150 to 300 ms for small changes; animate `transform` and `opacity`, never `transition: all`; every animation is turned off or reduced under `prefers-reduced-motion`.
- **Keyboard:** every action works from the keyboard, in a sensible order, with a visible focus ring (`:focus-visible`), and focus moves into a dialog and back out when it closes.
- **Meaning without colour:** errors, status, and selection also carry text or an icon.
- **Overflow:** long names, long numbers, empty values, and translated text (about 30% longer) do not break the layout.
- **Content:** no invented numbers, quotes, logos, reviews, or people. A missing real item is a clearly marked empty slot.
- **Coverage:** state which screens, widths, and states were checked and which were not.

## Refuse

Default patterns that make an interface look generic or mislead. Do not add them; when you meet one in a diff, raise it.

- A grid of identical cards as the answer to every layout.
- A small uppercase label above every heading.
- Gradient text, glowing borders, and glass panels used as decoration.
- A thick coloured stripe on one side of a card or alert as the only signal.
- Emoji or text glyphs standing in for icons.
- Centred body text longer than two lines.
- More than one primary button in one view.
- Light or dark theme picked by product category instead of by where and when it is used.
- Placeholder text used as the only label of a field.
- A spinner for a wait that has a known shape (use a skeleton of that shape) or a known length (use progress).
- Confirmation dialogs for actions that can be undone (offer undo instead).
- Deceptive patterns: hidden costs, pre-ticked consent, a cancel path harder than the sign-up path, fake urgency or scarcity, shaming opt-out text.

## States

Every control has: default, hover, focus, active (pressed), disabled, and, where it applies, loading, selected, and error. Disabled controls stay readable and say why when the reason is not obvious.

Every screen or region that shows data has: loading, empty (first use, and no results for a filter, each with a next step), partial, error (what happened and what to do next, with a retry when retrying can help), and success. Long lists also need a "more" state and an end.

Forms:

- A visible label above each field; help text under it; the error replaces or joins the help text, says what to fix, and keeps what the person typed.
- Validate when the person leaves a field or submits, not on every key.
- Mark the optional fields when most are required, or the required ones when most are optional, never both.
- The submit button stays enabled and reports what is missing, unless the form is mid-submit.

## Responsive

- Works from 320px to 1920px wide without horizontal scrolling of the page.
- Content decides the breakpoints; check widths between them too.
- Type and spacing may scale with the viewport, within a minimum and a maximum.
- Text inside buttons and links does not wrap.
- Tables either scroll inside their own box with the first column fixed, or turn into a stacked list on narrow screens.
- Respect safe areas on phones (notches and the home bar).
- Images carry width and height, so the page does not jump as they load.

## Dark mode

- Derive every dark token from its light token by role (surface, raised surface, text, muted text, border, accent), not by inverting colours.
- Dark surfaces are dark grey, not pure black; raised surfaces get lighter, not more shadowed.
- Lower the saturation of accents slightly; re-check every contrast pair in both modes.
- Both modes get the same states and the same checks.

## Visuals made for M

An HTML visual in chat is also an interface. The floor above applies, with the page rules of core section 2.4 on top: one question, one visual, numbers labelled on the marks, no decoration.
