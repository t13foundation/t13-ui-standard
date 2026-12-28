# Decisions you can measure

Use these starting values when the product has no equivalent. A token is a named value shared across views. For example, 16 px → space between fields → address form gap. A profile is a set of choices for one kind of task. Record it before testing. A different brand may use square corners throughout.

## Starting profiles

- Web app. Start with a 40 px control, a 32rem form and an 80rem page. Keep labels next to the values they describe.
- Dense work. Allow 32 px controls with a precise pointer and 14/20 text for rows. Let data reach 96rem or fill the window. Keep a touch mode on hybrid devices.
- Reading. Try 16/24 body text and 65ch lines. Count actual letters, spaces and punctuation across five full lines. Aim for 50–75 characters where space permits.
- Public page. Reserve 40/48 for the opening message. Keep the offer, cost and action together even if the image disappears.
- Mobile web. Start at 320 CSS px, design at 390. Keep 16/24 text, try 48 px controls with at least 44 × 44 px of active space for touch actions.
- Native. Use system text styles and scaling. For layouts measured in points, try 44 × 44 pt targets and 17 pt body. For density units try 48 × 48 dp targets and 16 sp body. Never convert these numbers directly to web pixels.

## Type

16/24 means a 16 px font with 24 px between baselines at default settings. Use relative sizes and allow scaling. Start with 12/16 for secondary notes, 14/20 for labels, 16/24 for reading and 20/28, 24/32, 32/40 for headings. Use 400 and 600 first. Try 500 for labels or 700 for emphasis. Leave normal letter spacing for body text.

| ID | Test | Pass when | Evidence |
|---|---|---|---|
| TYPE-01 | Inspect rendered fonts for every role. Disable the preferred file. | One main family. Each display or fixed-width addition has a distinct job. Fallback keeps all labels readable. | Actual families and fallback capture. |
| TYPE-02 | Read I l 1, O 0, ąęłż, prices and codes. | Characters can be told apart. Decimal places align in comparisons. No missing glyphs. | Sample in both languages. |
| TYPE-03 | List computed size, weight, line height and letter spacing by role. | Each combination matches its role. Main instructions never use the smallest note style. Every weight comes from a loaded font. | Role inventory and loaded weights. |
| TYPE-04 | Read a full paragraph and enlarge headings. | Measure fits the reading profile. No lost last line, clipped accents, hidden units or forced narrow column on wide screens. | Line counts and wraps. |
| TYPE-05 | Compare both themes at normal size and enlarged. | The same roles remain distinct. Adjust weight or leading only after checking glare, collisions and contrast. | Paired crops and ratios. |

## Space and shape

Use a 4 px step and an 8 px rhythm. Try 0, 2, 4, 6, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80 and 96 px. Reserve 2 and 6 for small optical corrections. Start with 4 px corners on tags, 8 on controls, 12 on cards and 16 on dialogs. Use square joins for adjoining edges and full rounding for circles. Try a 1 px border and a 2 px focus outline with a 2 px gap.

| ID | Test | Pass when | Evidence |
|---|---|---|---|
| VIS-01 | Hide colour and read the view in order. | Purpose, current object and next action stand out. Competing accents each have a reason. | First three items noticed and intended order. |
| VIS-02 | Measure gaps within and between groups. | Related items sit closer than unrelated ones or have an equally clear boundary. Compare repeated gaps in the same context. Check token origins separately in SYS-02. | Gap pairs and a view of the groups. |
| VIS-03 | Overlay guides on titles, fields, numbers and icons. | Shared edges and baselines align. Explain optical corrections. Button contents look centred even with accents. | Coordinates and enlarged crop. |
| VIS-04 | Inspect nested arcs, borders and focus outlines. | For parallel arcs use max(0, outer radius − inset including border). A 16 px corner inset by 4 px gives 12 px. No clipped ring. | Measured inset, radii and focus crop. |
| VIS-05 | Remove shadows. Compare hover, pressed, selected, disabled, busy and error states. | Layers remain distinct. Icons keep meaning and stroke. Every state has a visible cue and the correct action. | State strip and layer order. |
| VIS-06 | Crop each image at both width extremes. Disable images. | The subject stays visible. Text remains legible. Space is reserved and essential facts survive. | Crops and loading sequence. |

## Layout

Try 4, 8 and 12 columns, outer margins of 16, 24 and 32 px and gaps of 16, 20 and 24 px. Switch when content stops fitting its container. A single column is enough for a short form.

| ID | Test | Pass when | Evidence |
|---|---|---|---|
| LAY-01 | Resize the window and each panel independently. Test one pixel below, at and above each change. | Reading order stays clear. Check both edges, hidden overflow, wrapping and local scrolling inside each parent. | Widths and bounding boxes. |
| LAY-02 | Rotate, shrink height and open the on-screen keyboard. | Active field, error and final action can be reached without losing data. Fixed bars leave space for device edges. | Recording through submission. |
| LAY-03 | Tap the edges of adjacent actions, then switch to a mouse. | Active areas match the input profile. They never overlap or trigger a neighbour. Essential actions work without hover. | Hit map and actual recipients. |
| LAY-04 | Use a long unbroken identifier and doubled labels. | The value can be read or copied in full. Tables scroll locally with headers attached. Menus escape clipped cells. | Full value and open menu. |
| LAY-05 | Turn on reduced motion and system colours. Increase native text size. | No information relies on motion, custom colour or a fixed font size. Interrupted transitions settle in the right state. | Settings and final state. |
