# How to run a review

1. Write down the decision, version, environment, task, role and limits. Use synthetic data in an isolated session. Keep private captures outside the distribution. A request to review gives no permission to edit or publish.
2. Build the inventory from real entry points. Include nested tabs, dialogs, alternate paths, error recovery and the result after returning. Compare routes with visible entries. A catalogue cannot prove the host works.
3. For each task list the supported roles, states, themes, languages, devices, input methods, data lengths and engines. Include 320, 375, 390, 768, 1024, 1440 and 1920 CSS px where supported, low height, both orientations and each layout boundary ±1 px. Measure the actual content area. A narrow preview in a wide window is a separate case.
4. Freeze the required combinations and exclusions with reasons before testing. In a full review cover every applicable combination and rule. In a focused review name the exact slice, including affected neighbours. Separate viewing a state from performing the whole task in that configuration.
5. Start from the usual entry. Record the first obstacle. Try ordinary clicks, touch and keys without forcing actions. Wait for the result, return and use it. Check the source, measure rendered values, inspect the view, replay the task and listen with a screen reader where relevant. Report these methods separately. Automated scans only cover part of the task.
6. For each rule and case give ID, setup, steps, expected result, observation and evidence location. Record PASS only with all required evidence, FAIL for a demonstrated defect, BLOCKED for missing evidence or access, N/A only for a proven absence of the condition. Split cases when results differ. Keep untested rows visible.
7. Mark harm, blocked task, extra work or polish. State who is affected. Distinguish an observed obstacle from a preference. For a judgement, show the competing cues, the mistaken action they invite and the smallest correction. Without a criterion or observation, label it a suggestion.
8. Count every status against the frozen total. Any failure, missing row, blocked check or untested case prevents acceptance of that scope. Use UNTESTED for planned cases awaiting a run. Repeats count as attempts within a case. An empty set proves nothing. Repeat the failure and a nearby valid case after repair. Record the new version and preserve the original result.

For a question about the concept, use design critique. For a measured visual issue, use visual QA. For an inspection or full review include all 20 [anti-pattern checks](antipatterns.md). Record the same underlying issue once in the summary, retaining every related row and its evidence.

## Which rule wins?

Required outcomes apply across brands. Local systems can add checks and replace starting values with named roles. A local value cannot waive access, safety or a required outcome. If two obligations conflict, record both and block the decision. For an exception give scope, reason, owner, alternative proof and a review trigger. Check the conditions of external exceptions in the original specification.

## Reading a rule

- **MUST** applies to the expected result of every applicable row. **MUST NOT** covers the prohibited outcomes in those rows, such as a duplicate charge or invisible loss of work.
- **SHOULD** marks the starting values in the profiles. Document why a different value works. **MAY** covers optional approaches and examples. A preference cannot lower a required threshold.
- A numbered A- row points to an external web requirement. UX rows are expert checks. USE rows need people. The remaining rows are T13 practice. A measurement can show the size of a gap. It cannot prove a person understood the group.

## Example finding

**VIS-02 · FAIL · extra work.** At 390 px, choose a row. Its options appear below two unrelated groups, 180 px from the row. The next group starts 12 px away. A person could edit the wrong item. Keep the options under the selected row or open a labelled panel in view. Repeat with the last row, then increase text size. Attach both measurements and the sequence. Check shared spacing values separately under SYS-02.

## Short glossary

Focus is the place where the next key will act. A breakpoint is the width where the layout changes. A screen reader speaks information from the interface. An accessible name is the label it uses for a control. A host is the real view containing a component. Reflow is how content rearranges when available space changes.

## Decide before you count

- External requirements follow their own conditions. A- uses web criteria or a labelled native adaptation. NAT covers native surfaces. Keep the date and source. For each task assign the rules to the actual views, roles and states. Record why a rule does not apply.
- Test every supported value. Cross conditions that can interact, such as language × width, theme × state and role × action. At 320 CSS px include each supported language. For right-to-left layouts check reading order, direction of navigation and mixed numbers. Group identical conditions only with proof that the same implementation and inputs apply. List untested combinations. A sample or a collection of focused reports never becomes a full run by addition.
- For an expert inspection separate the 3 USE checks. When a full report needs people or spoken output, missing evidence means BLOCKED. Never invent a pass. A missing screen stays UNTESTED.
- A required outcome can block acceptance. A starting value is advice until the product adopts it. For example, a square panel with a round button passes the shape check if both roles match and the focus outline fits. Enforce a local rule separately. A broken contract needs a finding even when all shared checks pass.

## Check each part of the task

Where one rule covers several controls, exercise each applicable control separately. For example, try tabs and pagination separately under UI-06. Do not pass both based on one. Check whether refusing or cancelling is as clear as agreeing. Try a slow connection. Record time to first usable action against the product target.

For style judgements identify an observable feature and its effect on the task or intended experience. “Fits the brand” alone is insufficient. In an AP-16 example a poster shifts from daylight to night in concert order. A flat background loses the time cue. Times must still be legible without colour. If both versions work and only the mood differs, record a suggestion.

## Hand over the result

Use one line per case and rule. Record the version, conditions, action, expected result, observed result, status, evidence file and exact location within it. Then record impact, correction and retest. For N/A explain the absent condition and how you verified it. For BLOCKED record the attempt and missing evidence. Do not copy one observation over an entire group.

Example. On a keyboard in PL at 390 px, submit an empty form. Expect the name and range. Only “Błąd” appears. Mark both A-3.3.1 and A-3.3.3 FAIL. The message omits the field, the problem and the known correction. Point to the message in the recording at 00:08. A still image cannot establish what was spoken. Leave that claim BLOCKED.

When combining reports, match version, case, conditions and rule. Keep attempts together. Resolve conflicting results by replaying the same case. Until then keep the failure or block the decision. Include local rules, exclusions, evidence gaps, totals by status and remaining risk. A reviewer must open each cited item and confirm that it proves the observation.

## Words used in the checks

- A CSS px is a unit on a page. A rem follows the page’s base text size. An em follows the current type size. A ch approximates the width of the digit zero.
- Points (pt) and density units (dp) describe different device layouts. Scalable units (sp) follow text preferences. A glyph is the visible shape of a character. A baseline is the line letters sit on.
- A token names a shared choice. An alias gives it a name for a specific job. An inset is the distance from an outer edge to an inner one.
- Contrast compares light and dark. At 1:1 they are equal. A higher ratio means a bigger difference. Measure what remains after all layers are combined.
- A modal keeps you inside until you close it. The accessibility tree is the list of controls and relationships available to assistive tools. A programmatic link lets software identify which label belongs to which field. Emulation imitates another device.
