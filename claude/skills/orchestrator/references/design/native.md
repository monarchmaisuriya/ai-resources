# Native iOS and Android screens

Read this for native app screens, a native accessibility or quality audit, or moving a design between phone, tablet, and platforms. The floor in `references/design/craft.md` still applies, with these platform rules on top.

## Both platforms

- Use the platform's own controls, navigation, and gestures before custom ones; people already know them.
- Text scales with the system text size setting (Dynamic Type on iOS, font scale on Android) up to at least 200% without clipping.
- Touch targets: 44 by 44 points on iOS, 48 by 48 dp on Android.
- Respect safe areas, the keyboard, and system bars; content never sits under them.
- Support light and dark mode from system colours or tokens with both values.
- Every interactive element has an accessibility label, role, and state for the screen reader (VoiceOver on iOS, TalkBack on Android), in a logical reading order.
- Haptics and motion are short and meaningful, and honour the reduce-motion setting.

## iOS

- Navigation: a tab bar for top-level areas (up to five), a navigation stack for depth, sheets for focused tasks.
- Use the system font and its text styles rather than fixed sizes.
- Back is a swipe from the left edge and a button at the top left; do not block either.
- Destructive actions use the system destructive style and an action sheet or alert with the action named.

## Android

- Navigation: a navigation bar or rail for top-level areas, a top app bar, and the system back gesture, which must always do the expected thing.
- Follow the platform's type scale and colour roles, and support dynamic colour where the product allows it.
- Floating action buttons only for the single most common action on a screen.
- Snackbars for brief feedback with an optional undo; dialogs only for decisions that block.

## Moving between sizes and platforms

- Phone to tablet: use the width; list and detail side by side, not a stretched phone layout.
- Orientation and foldables: layouts reflow without losing state or scroll position.
- iOS to Android and back: translate navigation, controls, and type to each platform's own patterns; keep the brand in colour, imagery, and voice.
- Web to native: replace hover-only interactions, add offline and slow-network states, and use the platform's share, permissions, and notification flows.

## Native audit

Check and report each area with severity from `references/design/critique.md`:

1. Accessibility: labels, reading order, text scaling, contrast, targets.
2. Performance: launch time, scroll smoothness, image sizes, work on the main thread.
3. Theming: both colour modes, no hard-coded colours.
4. Platform fit: navigation, controls, gestures, and back behaviour.
5. Adaptivity: sizes, orientations, keyboards, and safe areas.
