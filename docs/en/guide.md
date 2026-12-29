# Review your own interface

Choose a task that someone can finish. Record the starting state, intended result and a way to check it. For a required address, try an empty field first. Check whether the error names the field and explains the correction. Enter a valid value. Return and inspect the saved result.

## Without a tool

Open the [review procedure](audit.md). Copy the relevant rules to a sheet. For each combination write the case, rule, steps, expected result, observation, status and evidence. Keep local requirements and exclusions beside the sheet. Include them in the verdict.

## With the repository

The repository includes an optional checker. Create a private folder next to the repository. Save the following as `../review/scope.json` and replace the version, goal and conditions with your own. Keep the approved copy unchanged.

```json
{
  "scope": "focused",
  "version": "build-42",
  "checks": ["A-3.3.1", "A-3.3.3", "UX-01"],
  "cases": [
    {"id": "form-01", "task": "Correct the address, save and reopen", "setup": "EN, web, 390 × 844, keyboard, light, editor, empty field"}
  ]
}
```

Use a unique case ID for each combination of task, data, role, device, width, height, input, language, theme and environment. Compare the list with actual screens.

- `focused` covers the listed checks.
- `inspection` covers 149 checks without the 3 participant measures.
- `full` covers all 152 checks. Remove the top-level `checks` field for both larger scopes.

The `version` field identifies the product build. The tool fills in the `standard` column. The checklist archive contains manual worksheets. Always start a separate tool-compatible sheet with `plan`. Keep previous results and start a fresh plan when changing versions.

From the repository folder run the first command once. The second checks the sheet. In the portable `t13-ui-qa` folder replace `tools/review.py` with `scripts/review.py`. Use Python 3.10 or later.

```sh
python3 tools/review.py plan ../review/scope.json ../review/report.csv --lang en
python3 tools/review.py check ../review/scope.json ../review/report.csv --lang en
```

The sheet starts with 3 UNTESTED rows. Import as UTF-8 text. The tool reads comma or semicolon delimiters. Complete `status`, `steps`, `observation` and `evidence`. Give paths relative to the sheet folder, one per line in the same cell. Fill in `location`, `impact`, `correction`, `retest` and `finding` (shared issue ID) as applicable. Preserve all other fields. For N/A start the observation with `Reason: `. For BLOCKED record the attempt and obstacle.

## Worked example

Sample data. Submit an empty form, correct the address, slow the save and disconnect. Retry and reopen the same record.

- **A-3.3.1 · PASS.** “Address missing” appears beside the field. Evidence in `proof/form.txt`, line 1.
- **A-3.3.3 · PASS.** “Enter your street and house number” lets you correct the entry. Evidence in the same file, line 2.
- **UX-01 · FAIL.** “Saved” appears before confirmation. Reopening shows the old address. Evidence in `proof/save.mp4` from 00:08 to 00:16. A delivery could go to the wrong address. Wait for confirmation before announcing success. Repeat with an interrupted and a normal connection. Issue F1.

Hold the change. Two successful prompts cannot offset the save failure. Use your own evidence. The example does not include a recording.

## When a form changes

For a change to how an address is saved, start with the risk of losing data. Here is a sample `focused` review with 12 checks.

- Enter a long address, find the button and use the keyboard. Check UI-03, UI-01, A-2.1.1 and A-2.4.7.
- Trigger an error and correct the entry. Check A-3.3.1, A-3.3.3 and COPY-02.
- Interrupt the save, retry and return. Check UX-01, FLOW-03 and A-4.1.3.
- Repeat in a narrow window. Check LAY-01 and A-1.4.10.

Expand based on the change. For a new status badge add AP-04 and A-1.4.1. For offline saving add FLOW-07. If a shared component changes, check its hosts too. List what remains outside the review.

## Allocate checks

By default each case gets the entire selected set. To distribute work, add `checks` inside cases. For example, assign `["A-3.3.1", "A-3.3.3"]` to form validation and `["UX-01"]` to saving. Assign each selected rule at least once. One assignment alone does not establish coverage. Repeat checks wherever conditions can affect the outcome. Justify grouping in `setup`. For full reviews assign USE to cases representing participant groups.

If results diverge during a review, keep the original plan. If Enter works but Space fails, mark the combined UI-01 trial FAIL and record both outcomes. Create a supplemental `focused` plan for UI-01 with separate cases for each key. Use the same issue ID in `finding` across sheets. Check each sheet separately. Combine conclusions by issue ID and keep each plan’s scope visible. An extra sheet cannot erase a failure or automatically extend the original review’s coverage.

To include a product requirement add a top-level `local` field with the value below. In focused mode also include its ID in the top-level list. Assign it to the relevant cases.

```json
{"LOCAL-ADDRESS": {"test": "Change address", "expected": "History records the change", "proof": "History entry"}}
```

Exit 0 means every case has a PASS and all rows are PASS or documented N/A. Exit 1 means missing work, a failure or no PASS for a case. Exit 2 means invalid input. The tool checks structure and file presence. Verify content, exclusions, scope coverage and descriptive columns yourself.

The portable `t13-ui-qa` skill includes the sheet checker. If you have only a specialist skill, use a manual worksheet or install `t13-ui-qa` alongside it.

## Measure a gap

In a local test page open the browser console, select a field in the element inspector and run the code below. Repeat for the next field. Subtract the first bottom from the second top. A bottom of 80 and a top of 96 give a gap of 16 CSS px.

```js
$0.getBoundingClientRect()
```
