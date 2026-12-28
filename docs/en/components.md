# Components in use

For each variant record purpose, anatomy, size, spacing, text role, colour, corner, focus, motion, action and owner. Repeat the checks in the host with default, hover, pressed, focused, selected, disabled, busy, invalid, empty, read-only and completed states where available. Test mouse, touch, keys and spoken output. Give each distinct outcome a row.

Also test visited links, mixed selections, dragging, invalid + focused, selected + focused, selected + disabled and busy + retry. Split a row by control or state whenever the steps or outcome differ. For UI-01, record Enter and Space separately on buttons. Test links separately with Enter.

| ID | Test | Pass when | Evidence |
|---|---|---|---|
| UI-01 | Activate a button with Enter and Space, then a link with Enter. | A button acts once. A link navigates to its stated destination. Icon and floating actions have specific names and leave content reachable. | Keys, spoken names and outcome. |
| UI-02 | Open the second half of a split button or a menu. | Opening never fires the main action. Arrows move through choices, Enter selects and Escape closes with focus restored. | Selected command and focus path. |
| UI-03 | Paste a long value into a field and a multiline editor. Correct an error. | The visible label stays. Hints and errors are linked. The cursor stays put. A newline cannot submit the form by accident. | Field name, text, cursor and error. |
| UI-04 | Type a query in a list of choices. Replace it before results arrive. | Only current results appear. Active option, selection and empty result are announced. Escape preserves the previous confirmed choice. | Query order and spoken selection. |
| UI-05 | Toggle via the label and the keyboard. | Checkboxes allow several choices. Radio groups keep one. Switches announce the new state and reflect the actual setting after failure. | Group name, states and saved setting. |
| UI-06 | Collapse navigation. Follow a breadcrumb, a tab and a page number. | Current location remains clear. Order survives collapse. Arrows move within tabs. The selected tab owns the visible panel. Pagination keeps filters. | Location and focus after each move. |
| UI-07 | Invoke command search inside an editor. Dismiss it. | Typing never triggers commands unexpectedly. Actions show their scope. Closing restores the selection. | Keystrokes and selection. |
| UI-08 | Sort a table or navigate a grid by keys. | Headers stay associated, sort direction is announced and row actions identify the row. Interactive grids retain the active cell after updates. | Header, row and cell trace. |
| UI-09 | Open a list item, card and its secondary action separately. | Repeated links identify their item. Secondary clicks never open the whole card. Decorative avatars and dividers add no repeated speech. | Targets and spoken list. |
| UI-10 | Expand an accordion or a tree. Collapse a parent. | The control reports its state. Hidden items leave the key order. Mark active choices and errors on a closed group. Following an error opens it and reaches the field. Tree arrows follow the hierarchy. | Before and after focus order. |
| UI-11 | Choose the last day of a month, cross a year boundary and type a date. | Format, blocked days, today and selection are distinct. Invalid dates have a remedy. The saved day survives the time zone change when it represents a calendar day. | Entered and reopened date. |
| UI-12 | Read a chart without colour, pointing or sight. | Series, units, trend and exact values remain available through labels, a summary and accessible data. | One comparison repeated both ways. |
| UI-13 | Delay a load, fail it and retry. | Placeholders reserve space. Progress never invents a percentage. Important alerts remain recoverable after a brief message disappears. Badges have text equivalents. | Timeline and announcement count. |
| UI-14 | Open a modal dialog, drawer or bottom sheet. Tab both ways and close. | Name and purpose are announced. Focus enters and stays inside a modal. The background stays inactive. Escape and a visible exit restore focus to the opener or a logical successor. | Focus sequence and scroll position. |
| UI-15 | Show a hint or nonmodal panel near each edge. | Keyboard and pointer can reach the same help. The hint contains no required controls. Interactive panels allow exit without trapping focus. | Edge captures and exit route. |
| UI-16 | Pick, drop, cancel and retry a file. Try a disallowed type. | Limits are known before selection. Picking works without dragging. Rejected files give reasons. Interrupted files can be removed or retried without duplicates. | File list and outcomes. |
| UI-17 | Paste a complete access code and a password. Cancel the device sign-in prompt and retry. | Digits keep their order. Paste and permitted autofill work. Cancellation returns to a usable choice without exposing secrets. | Synthetic attempts and focus path. |
| UI-18 | Change a slider or stepper at both limits. Use keys and a single tap without dragging. | The name, value, unit, step and limits are clear. Input never wraps by surprise. | Announced values and actions. |
| UI-19 | Add a duplicate tag. Remove the middle and last tags by key. | Duplicate handling is clear. Removal names the item. Focus moves to the next item or field. | List and focus trace. |
| UI-20 | Play, pause, seek and select captions without a mouse. | Controls announce state. The position survives resizing and captions leave controls usable. | Keys, time marks and spoken states. |
