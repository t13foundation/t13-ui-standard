# Web accessibility · 2.2

Use these probes for levels A and AA. Follow each linked criterion for its full conditions, definitions and exceptions. Record the exact exception and evidence or leave the check blocked. Check [whole pages and complete processes](https://www.w3.org/TR/WCAG22/#conformance-reqs), supported technologies and interference from optional content. Passing a checklist alone cannot establish conformance.

## Perception

| ID | Test | Pass when | Evidence |
|---|---|---|---|
| A-1.1.1 | [A](https://www.w3.org/TR/WCAG22/#non-text-content) Hide images and listen | Meaning and control purpose survive. Decoration is silent. | Spoken output |
| A-1.2.1 | [A](https://www.w3.org/TR/WCAG22/#audio-only-and-video-only-prerecorded) Play audio or silent video recordings | An equivalent text or permitted audio alternative conveys the content. | Matching passages |
| A-1.2.2 | [A](https://www.w3.org/TR/WCAG22/#captions-prerecorded) Mute a recorded video | Timed captions cover dialogue, speakers and relevant sounds. | Time codes |
| A-1.2.3 | [A](https://www.w3.org/TR/WCAG22/#audio-description-or-media-alternative-prerecorded) Skip the picture in a recording | A description or full alternative covers visual events. | Event pairs |
| A-1.2.4 | [AA](https://www.w3.org/TR/WCAG22/#captions-live) Mute a live video | Live captions carry speech and significant sounds. | Timed sample |
| A-1.2.5 | [AA](https://www.w3.org/TR/WCAG22/#audio-description-prerecorded) Listen to the complete recording | Audio description covers essential visual details missing from speech. | Audio track notes |
| A-1.3.1 | [A](https://www.w3.org/TR/WCAG22/#info-and-relationships) Remove styling and inspect structure | Headings, groups, labels and table relations remain available. | Structure and speech |
| A-1.3.2 | [A](https://www.w3.org/TR/WCAG22/#meaningful-sequence) Read linearly | The sequence preserves meaning across panels. | Reading order |
| A-1.3.3 | [A](https://www.w3.org/TR/WCAG22/#sensory-characteristics) Follow instructions without sight or sound cues | Instructions identify controls without relying solely on shape, position, size or sound. | Instruction and name |
| A-1.3.4 | [AA](https://www.w3.org/TR/WCAG22/#orientation) Rotate both ways | Both orientations work unless one is essential. | Two views |
| A-1.3.5 | [AA](https://www.w3.org/TR/WCAG22/#identify-input-purpose) Inspect fields about the user | Supported personal data purposes are machine readable. | Field metadata |
| A-1.4.1 | [A](https://www.w3.org/TR/WCAG22/#use-of-color) Remove colour | Links, states, errors and series have other cues. | Monochrome view |
| A-1.4.2 | [A](https://www.w3.org/TR/WCAG22/#audio-control) Wait for automatic audio | Sound longer than 3 s can be paused, stopped or independently quieted. | Duration and control |
| A-1.4.3 | [AA](https://www.w3.org/TR/WCAG22/#contrast-minimum) Measure text over actual backgrounds | At least 4.5:1 including placeholders. For large text (at least 24 CSS px or 18⅔ CSS px bold) require 3:1. Never round up. Document exceptions such as inactive controls. | Worst colour pairs |
| A-1.4.4 | [AA](https://www.w3.org/TR/WCAG22/#resize-text) Resize text through 200% | Content and functions remain usable. | Size and final action |
| A-1.4.5 | [AA](https://www.w3.org/TR/WCAG22/#images-of-text) Inspect lettering inside images | Use live text where the effect can be reproduced unless exempt. | Text inventory |
| A-1.4.10 | [AA](https://www.w3.org/TR/WCAG22/#reflow) For vertical scrolling test at 320 CSS px wide. For horizontal scrolling test at 256 CSS px high. | No lost content or function. No two-axis scroll except within regions that need both dimensions. | Scroll dimensions |
| A-1.4.11 | [AA](https://www.w3.org/TR/WCAG22/#non-text-contrast) Measure required graphics and control cues against adjacent colours | At least 3:1 for required visual information subject to exceptions. | Adjacent pairs |
| A-1.4.12 | [AA](https://www.w3.org/TR/WCAG22/#text-spacing) Override all spacing together | No loss with line height 1.5, paragraph gap 2em, letters 0.12em and words 0.16em. | Computed values and view |
| A-1.4.13 | [AA](https://www.w3.org/TR/WCAG22/#content-on-hover-or-focus) Reveal additional content by hover and focus | It can be dismissed, hovered and kept visible as required. | Pointer and key paths |

## Operation

| ID | Test | Pass when | Evidence |
|---|---|---|---|
| A-2.1.1 | [A](https://www.w3.org/TR/WCAG22/#keyboard) Unplug the mouse and finish | All functions work by key without precise timing except inherently path-based input. | Key sequence |
| A-2.1.2 | [A](https://www.w3.org/TR/WCAG22/#no-keyboard-trap) Enter and leave each widget | Keys allow exit. Unusual methods are explained. | Exit keys |
| A-2.1.4 | [A](https://www.w3.org/TR/WCAG22/#character-key-shortcuts) Type unmodified shortcut characters | Disable, remap or limit each to its focused control. | Shortcut settings |
| A-2.2.1 | [A](https://www.w3.org/TR/WCAG22/#timing-adjustable) Approach each time limit | Before use, turn off the limit or adjust to at least 10 times the default. Alternatively, get a warning and at least 20 seconds for a simple extension, at least 10 times. Document any exception. | Warning and extension times |
| A-2.2.2 | [A](https://www.w3.org/TR/WCAG22/#pause-stop-hide) Watch automatic motion and updates beside content | Control motion lasting over 5 s and automatic updates at any interval as required. | Durations and pause |
| A-2.3.1 | [A](https://www.w3.org/TR/WCAG22/#three-flashes-or-below-threshold) Analyse frames before playback | At most three flashes in any second or verified below both flash thresholds. | Frame analysis |
| A-2.4.1 | [A](https://www.w3.org/TR/WCAG22/#bypass-blocks) Bypass repeated navigation | A working mechanism reaches main content. | Destination |
| A-2.4.2 | [A](https://www.w3.org/TR/WCAG22/#page-titled) Compare page titles | Each identifies the topic or task. | Title list |
| A-2.4.3 | [A](https://www.w3.org/TR/WCAG22/#focus-order) Tab forward and back after updates | Order preserves meaning and operation. | Focus trace |
| A-2.4.4 | [A](https://www.w3.org/TR/WCAG22/#link-purpose-in-context) Read links with programmatic context | The destination or purpose can be inferred where possible for all users. | Link and context |
| A-2.4.5 | [AA](https://www.w3.org/TR/WCAG22/#multiple-ways) Locate a page twice | Two routes exist within the set except steps or results of a process. | Routes |
| A-2.4.6 | [AA](https://www.w3.org/TR/WCAG22/#headings-and-labels) Read headings and labels alone | They describe topic or purpose. | Names |
| A-2.4.7 | [AA](https://www.w3.org/TR/WCAG22/#focus-visible) Move with keys | Keyboard focus is visible. | Focused views |
| A-2.4.11 | [AA](https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum) Tab past pinned bars and overlays | Author content never entirely hides the focused component. Aim for full visibility. | Visible bounds |
| A-2.5.1 | [A](https://www.w3.org/TR/WCAG22/#pointer-gestures) Replace a path or multipoint gesture | A simple single pointer works unless the gesture is essential. | Alternative action |
| A-2.5.2 | [A](https://www.w3.org/TR/WCAG22/#pointer-cancellation) Press, slide away and release | Completion on release supports cancellation or an allowed alternative applies. | Event sequence |
| A-2.5.3 | [A](https://www.w3.org/TR/WCAG22/#label-in-name) Compare visible and spoken names | The accessible name contains the visible label. | Name pairs |
| A-2.5.4 | [A](https://www.w3.org/TR/WCAG22/#motion-actuation) Disable motion input | A control replaces device or user movement and accidental activation can be disabled unless exempt. | Settings and control |
| A-2.5.7 | [AA](https://www.w3.org/TR/WCAG22/#dragging-movements) Replace dragging | A single pointer without dragging completes the action unless exempt. | Click sequence |
| A-2.5.8 | [AA](https://www.w3.org/TR/WCAG22/#target-size-minimum) Measure active bounds | A 24 × 24 CSS px square fits inside the target or an exception holds. For spacing, centre a 24 px diameter circle on each small target’s bounding box. It must not intersect other targets or other such circles. | Geometry and exception |

## Understanding

| ID | Test | Pass when | Evidence |
|---|---|---|---|
| A-3.1.1 | [A](https://www.w3.org/TR/WCAG22/#language-of-page) Inspect the page language | The declared language matches the main text. | Language code |
| A-3.1.2 | [AA](https://www.w3.org/TR/WCAG22/#language-of-parts) Read passages in another language | Language changes are marked where required. | Markup and speech |
| A-3.2.1 | [A](https://www.w3.org/TR/WCAG22/#on-focus) Focus each control | Focus alone does not change context. | Focus log |
| A-3.2.2 | [A](https://www.w3.org/TR/WCAG22/#on-input) Change a setting | Context changes only with prior warning or explicit action. | Warning and effect |
| A-3.2.3 | [AA](https://www.w3.org/TR/WCAG22/#consistent-navigation) Compare repeated navigation | Relative order stays the same unless changed by the user. | Ordered items |
| A-3.2.4 | [AA](https://www.w3.org/TR/WCAG22/#consistent-identification) Compare identical functions | Identification is consistent across the set. | Pairs |
| A-3.2.6 | [A](https://www.w3.org/TR/WCAG22/#consistent-help) Find repeated help options | Help keeps its relative position unless moved by the user. | Page sequence |
| A-3.3.1 | [A](https://www.w3.org/TR/WCAG22/#error-identification) Submit an invalid value | Text names the field and the detected problem. | Error text |
| A-3.3.2 | [A](https://www.w3.org/TR/WCAG22/#labels-or-instructions) Start every input | Labels or instructions explain expected input. | Field and hint |
| A-3.3.3 | [AA](https://www.w3.org/TR/WCAG22/#error-suggestion) Make a correctable mistake | A known safe correction is suggested. | Correction |
| A-3.3.4 | [AA](https://www.w3.org/TR/WCAG22/#error-prevention-legal-financial-data) Test consequential submissions on sample data | Covered commitments, changes and test answers can be reversed, checked with correction or reviewed and confirmed. | Recovery route |
| A-3.3.7 | [A](https://www.w3.org/TR/WCAG22/#redundant-entry) Repeat data within a process | Earlier entries are offered or filled unless an exception applies. | Repeated fields |
| A-3.3.8 | [AA](https://www.w3.org/TR/WCAG22/#accessible-authentication-minimum) Follow every sign-in step | No required memory test or puzzle without permitted assistance, alternative or exception. Test paste and autofill. | Sign-in methods |

## Compatibility

| ID | Test | Pass when | Evidence |
|---|---|---|---|
| A-4.1.2 | [A](https://www.w3.org/TR/WCAG22/#name-role-value) Inspect every control with a reader, including built-in controls | Name and role are exposed. A user can operate adjustable values and states. Changes reach assistive tools. | Tree and speech |
| A-4.1.3 | [AA](https://www.w3.org/TR/WCAG22/#status-messages) Trigger a status update without moving focus | The reader announces the result without requiring focus. | Spoken transcript |
