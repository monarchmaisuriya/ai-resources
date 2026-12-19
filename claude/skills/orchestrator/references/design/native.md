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
- Tabs move between sections; actions on the current screen go in a toolbar. Every tab has a short label, stays visible outside modals, and never hides when its section is empty. Avoid so many tabs that the last becomes "More".
- Dynamic Type: the default body style is 17 pt and the smallest text is 11 pt. Use the built-in text styles (`.body`, `.headline` and the rest) so text scales. At the largest accessibility sizes, stack side-by-side items vertically and let labels wrap instead of truncating. Check: Settings, Accessibility, Display and Text Size, Larger Text, at the maximum.
- Targets: 44 by 44 pt is the default; the platform allows down to 28 by 28 pt for dense controls. Pad the tappable area rather than enlarging the icon.
- Safe areas: lay out against the safe area so the Dynamic Island, the status bar, and the home indicator never cover content or controls. Full-bleed backgrounds may extend under bars; text and controls may not.

## Android

- Navigation: a navigation bar or rail for top-level areas, a top app bar, and the system back gesture, which must always do the expected thing.
- Follow the platform's type scale and colour roles, and support dynamic colour where the product allows it.
- Floating action buttons only for the single most common action on a screen.
- Snackbars for brief feedback with an optional undo; dialogs only for decisions that block.
- Navigation bar for 3 to 5 destinations of equal importance in compact windows. Window width decides the layout, not the device: compact is under 600 dp, medium is 600 dp up to 840 dp, expanded is 840 dp and wider. Use a navigation rail and a two-pane list and detail from medium width up.
- Edge to edge: apps that target SDK 35 draw behind the system bars on Android 15 and later. Pad tappable views by the system bar insets and the display cutout insets. Keep swipeable views (carousels, bottom sheets) out of the system gesture insets at the screen edges. Check the last list item scrolls clear of the navigation bar.
- Back: predictive back previews where the back gesture goes. Use `OnBackPressedCallback` or the Compose `BackHandler`, enabled only while the screen has something to intercept (such as unsaved form input). Never use a back callback to log or run business logic; it blocks the system animation.
- Text: sizes in `sp`, including `lineHeight`. Android 14 scales fonts up to 200% on a non-linear curve, so large text grows less than small text. Do not use `sp` for padding. Check: Settings, Accessibility, Display size and text, Font size at the maximum.
- Targets: at least 48 by 48 dp for every touch target. Material components already meet this; custom ones need `sizeIn(minWidth = 48.dp, minHeight = 48.dp)` or the equivalent.
- Content descriptions: say the purpose, not the look; do not repeat the role ("Share", not "Share button"); give each list item a unique description; mark decorative images so screen readers skip them.

## Permission prompts

Both platforms show a system dialog the app cannot change. The design work is when to ask and what happens after "no".

- **Ask at the moment of use.** Example: ask for the camera when the person taps "Scan receipt", not at launch. Ask at launch only when the app cannot work at all without it.
- **Explain first only when the screen does not.** On iOS, a screen before the system alert has one button, titled "Continue" or "Next", never "Allow", and no cancel. On Android, show an explanation when `shouldShowRequestPermissionRationale()` returns true, and include a "No thanks" path.
- **iOS purpose strings** are one plain sentence in active voice that says how and why the data is used: "The app uses the camera to scan receipts you add to an expense."
- **After a denial,** keep the rest of the feature working, show a specific message where the missing result would appear, and do not nag. On Android, a second denial stops the system dialog for that permission, so asking too early can lose it for good.
- **Notifications** on Android 13 and later are off for new installs until the person allows them. Ask after an action that shows the value, such as following an order.
- **Never** offer a reward for allowing, mimic the system dialog, or point arrows at its buttons.

## Haptics

- Use the system patterns for their stated meaning. On iOS: notification (success, warning, error) for an outcome, impact for something snapping into place, selection while a value changes. On Android: the constants in `HapticFeedbackConstants`.
- Keep them short and tied to one event. A haptic that plays on every scroll step or repeats for a long time tires the hand. On Android, choose no haptic over a long buzzy one.
- Haptics add to visible feedback and never carry meaning alone. The app works fully with them turned off.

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

| Area | Check | iOS | Android |
| --- | --- | --- | --- |
| Accessibility | Text at the largest size wraps, no truncation of content | Larger Text at maximum | Font size at maximum (200%) |
| Accessibility | Every control is announced with a name, role, and state | VoiceOver walk of each screen | TalkBack walk of each screen |
| Accessibility | Targets meet the platform size | 44 by 44 pt default | 48 by 48 dp |
| Theming | Both modes, increased contrast, no literal colours | Dark Mode, Increase Contrast | Dark theme, dynamic colour where used |
| Platform fit | Back works everywhere and keeps state | Edge swipe and top-left button | System back and predictive back preview |
| Platform fit | Top-level navigation fits the count and size | Tab bar, no "More" overflow | Navigation bar (3 to 5) or rail at medium width |
| Adaptivity | Nothing under bars, cutouts, or the keyboard | Safe area at all edges | System bar, cutout, and keyboard insets |
| Adaptivity | Rotation and resizing keep input and scroll position | Rotate mid-form | Rotate, fold, and split screen mid-form |
| Permissions | Asked at the moment of use; denial handled | Purpose string, no "Allow" pre-screen | Rationale path, degraded feature after denial |
