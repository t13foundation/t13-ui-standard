# Test on the intended device

For a web page use the A- rows. For native software test the same outcomes with native controls, units and tools. Use the [mapping guidance](https://www.w3.org/TR/wcag2ict-22/) to interpret each A- row and mark its result as a native adaptation. No blanket exemption. A missing accessible name on a native button fails NAT-01 and the adapted A-4.1.2. Report web and native results separately. Test both sides of any embedded page, including the handoff of focus. This is a product review, not a certificate.

Record device, system version, input, font setting, locale, theme, assistive tool and the dated platform guidance used. Label simulation. Missing device evidence stays BLOCKED where required.

- **Point layouts.** Check [system accessibility settings](https://developer.apple.com/design/human-interface-guidelines/accessibility) and [touch guidance](https://developer.apple.com/design/tips/). Use system text roles. Try 44 × 44 pt on a phone. Compare compact and regular layouts, largest accessibility text, bold text and reduced transparency. Test the edge swipe, sheet dismissal and spoken traits.
- **Density-based layouts.** Check [target guidance](https://developer.android.com/guide/topics/ui/accessibility/apps) and [window classes](https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes). Try 48 × 48 dp for touch. Use sp for text and dp for layout. Test the relevant window boundaries, including 600 and 840 dp where used. Follow a selected item from a bottom bar to a rail or drawer. Check selected and pressed overlays on every surface, edge-to-edge content and system back.

- **Desktop windows.** Open another window, shrink the first and switch by keyboard. Check which document receives a shortcut, where focus returns after closing and whether the task works without a mouse. Record the active window, document and result.

| ID | Test | Pass when | Evidence |
|---|---|---|---|
| NAT-01 | Traverse and activate controls with the system reader and supported alternative input. | Names, roles, values, order and changes are spoken. A labelled action replaces complex gestures. | Actual speech, input and resulting state. |
| NAT-02 | Increase text and display size. Use a split window, rotate and type near the bottom edge. | Text wraps. The keyboard, cutout and system bars leave a route to the field, its error and the action. | Device settings and completed task. |
| NAT-03 | Use system back, cancel a gesture, dismiss a sheet and resume the app. | Focus, selection, draft and navigation history return as promised. No accidental save or loss. | Before and after values. |
| NAT-04 | Measure and tap each target edge with neighbouring controls present. | The agreed platform area works in its own units. Each tap reaches only the intended action. | Size, unit and actual recipient. |
| NAT-05 | Switch theme, reduce motion and transparency, increase contrast and interrupt a transition. | Every layer, status and action remains identifiable. No lost result or trapped input. | Settings, sequence and final state. |
