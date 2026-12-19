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

## Checks by area

Each check below has a number you can confirm and a line on how to confirm it. "Read" means inspect the code or styles. "Render" means look in a browser or simulator. Report which one you did.

### Type and line length

- **Body size:** 16px or larger on the web. Check: read the computed `font-size` of body text, not the token name.
- **Line length:** 45 to 75 characters for body text. Check: render at the widest layout and count a full line, or read the text column's `max-width`.
- **Line height:** about 1.4 to 1.6 for body text. Check: read `line-height`; a unitless value scales with the font size, a fixed px value does not.
- **Scale:** 4 to 6 sizes, each step clearly larger than the last. Check: list every distinct `font-size` in the diff; more than 6 means one-off sizes crept in.
- **Resize to 200%:** text grows to 200% with no lost content or function (WCAG 2.2, 1.4.4, level AA). Check: browser zoom to 200% and look for clipped or overlapping text.

### Spacing

- **One scale:** every margin, padding, and gap comes from the spacing scale. Check: search the diff for literal px values outside the scale (for example 13px or 22px).
- **Grouping:** the gap inside a group is smaller than the gap between groups, by at least one step of the scale. Example: 8px between a label and its field, 24px between two fields.
- **Text spacing overrides (WCAG 2.2, 1.4.12, level AA):** nothing is lost or clipped when a user sets line height to 1.5 times the font size, paragraph spacing to 2 times, letter spacing to 0.12 times, and word spacing to 0.16 times. Check: apply those four values with a user stylesheet and look for clipped text. The usual cause is a fixed `height` on a box that holds text; use `min-height` instead.

### Focus

- **Focus visible (2.4.7, level AA):** every focusable element shows where focus is. Check: tab through the whole page. A rule of `outline: none` with no replacement is a failure.
- **Focus not obscured (2.4.11, level AA):** a focused element is never fully hidden by content the page adds, such as a sticky header, a sticky footer, a cookie banner, or a chat button. Check: tab down the full page with the sticky parts showing. Fix with `scroll-padding-top` and `scroll-padding-bottom` set to the sticky heights.
- **Strong focus ring (2.4.13, level AAA, a good target):** the ring is at least as large as a 2 CSS px line around the element, and its pixels change by at least 3:1 between focused and unfocused. A 2px solid outline with a 2px offset in a high-contrast colour meets this.
- **Order:** focus follows the visual reading order. Check: any positive `tabindex` value breaks source order.

### Targets

| Level | Size | Where it applies |
| --- | --- | --- |
| Minimum (2.5.8, level AA) | 24 by 24 CSS px | Every pointer target, unless an exception applies |
| Enhanced (2.5.5, level AAA) | 44 by 44 CSS px | This floor asks for it on touch screens |

- **Spacing exception:** a target smaller than 24px still passes if a 24px circle centred on it does not overlap another target or another small target's circle.
- **Other exceptions:** a link inside a sentence, a control the browser draws unchanged, or a second control on the page that does the same job at full size.
- **Check:** read the rendered box size of icon buttons, close buttons, and table row actions. These are the usual failures. Padding counts toward the target; margin does not.
- **Dragging (2.5.7, level AA):** any drag action also works with a single click or tap. Example: a sortable list also offers "Move up" and "Move down".

### Reflow and zoom

- **Reflow (1.4.10, level AA):** at 320 CSS px wide, content scrolls in one direction only and keeps all information and function. Check: set the window to 1280px and zoom to 400%, or set the viewport to 320px.
- **Allowed to scroll both ways:** data tables as a whole, maps, diagrams, video, and toolbars that must stay in view while editing. The headings, filters, and pagination around a table are not exempt.
- **Usual failures:** a fixed `width` in px on a container, a sidebar that never collapses, and long words or URLs with no `overflow-wrap: anywhere`.

### Motion

- **Reduced motion:** wrap large movement (slides, zooms, parallax, scroll-linked effects) so it stops or turns into a fade under `@media (prefers-reduced-motion: reduce)`. Check: turn on the system reduce-motion setting, or emulate it in the browser developer tools, and replay each animation.
- **Auto-playing movement (2.2.2, level A):** anything that moves on its own for more than 5 seconds next to other content has a pause, stop, or hide control. Example: a rotating carousel needs a pause button.

### Forms

- **Label (3.3.2, level A):** every field has a visible label tied to it with `<label for>` or wrapping. Check: click the label; focus should move to the field.
- **Name matches label (2.5.3, level A):** the accessible name contains the visible label text, best placed at its start. Example: a button reading "Send" must not be named "Submit form" for screen readers.
- **Autocomplete (1.3.5, level AA):** fields about the user carry the right token. Common ones: `name`, `email`, `tel`, `street-address`, `postal-code`, `country`, `username`, `current-password`, `new-password`, `one-time-code`, `bday`. Check: read each `<input>` for its `autocomplete` value.
- **Error identified in text (3.3.1, level A):** the field in error is named and the problem is written out, not only shown in red. Set `aria-invalid="true"` on the field after validation, and tie the message to it with `aria-describedby`.
- **Error suggestion (3.3.3, level AA):** when the fix is known, say it. Example: "Enter a date as DD/MM/YYYY", not "Invalid date".
- **Announced without moving focus (4.1.3, level AA):** a status that appears without focus moving (a result count, "Saved", an error summary) is in an element with `role="status"`, or `role="alert"` for urgent errors. Do not use `role="alert"` for routine updates.
- **Redundant entry (3.3.7, level A):** in one process, do not ask again for something the person already gave. Example: offer "Billing address same as delivery" instead of a second empty address form. Re-entry is allowed for security (confirming a new password) or when the old value is no longer valid.
- **Accessible sign-in (3.3.8, level AA):** sign-in never depends on remembering, transcribing, or solving something with no other way through. Allow paste and password managers in every credential and code field. A one-time code split into one box per digit must accept a full pasted code. Offer a non-puzzle route beside any text or maths challenge.
- **Costly submissions (3.3.4, level AA):** for payments, legal commitments, or changes to stored data, the person can review and correct before sending, or undo afterwards.

## Colour and theming pitfalls

- **Placeholder text as content:** placeholder grey usually fails 4.5:1. If it carries an example the person needs, move it to help text.
- **Disabled controls:** inactive controls are exempt from the contrast ratio, but a disabled button that looks active misleads. Show the state by more than a lighter colour.
- **Text on images:** check contrast at the lightest part of the image under the text, or add a solid or gradient backing.
- **Brand colour as text:** a mid-tone brand colour often passes as a button fill with white text but fails as text on white. Check both pairs.
- **Focus ring colour:** one ring colour must reach 3:1 on every surface it can sit on, in both modes. Check it on the lightest and the darkest surface.
- **Shadows and borders that vanish:** in forced-colours mode (`@media (forced-colors: active)`), the browser removes `box-shadow` and replaces colours with system colours. A control drawn only by a shadow loses its edge. Use a border, or a `transparent` outline that the browser will paint.
- **Native controls in dark mode:** set `color-scheme: light dark` on the root so scrollbars, inputs, and selects follow the theme.
- **Hard-coded colours:** a literal hex value in a component skips the dark token. Check: search the diff for hex, `rgb(`, and `hsl(` outside the token file.
- **Status colours alone:** red and green can look the same to people with red-green colour blindness. Pair each with text or an icon.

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
