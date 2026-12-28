# Review your own interface

Choose a task that someone can finish. Record the starting state, intended result and a way to check it. For a required address, try an empty field first. Check whether the error names the field and explains the correction. Enter a valid value. Return and inspect the saved result.

## Without a tool

Open the [review procedure](audit.md). Copy the relevant rules to a sheet. For each combination write the case, rule, steps, expected result, observation, status and evidence. Keep local requirements and exclusions beside the sheet. Include them in the verdict.

## With the repository

The repository includes an optional checker. Create a private folder next to the repository. Save the following as `../review/scope.json` and replace the version, goal and conditions with your own. Keep the approved copy unchanged.

```json
{
  "scope": "focused",
  "version": "1.0.0",
  "checks": ["A-3.3.1", "A-3.3.3"],
  "cases": [
    {"id": "form-01", "task": "Correct a missing address", "setup": "EN, web, 390 × 844, keyboard, light, editor, empty field"}
  ]
}
```

Use a unique case ID for each combination of task, data, role, device, width, height, input, language, theme and environment. Compare the list with actual screens.

- `focused` runs the listed checks.
- `inspection` plans 129 checks per case without the 3 participant measures.
- `full` plans all 132 per case. Remove `checks` for both larger scopes.

From the repository folder run the first command once. The second checks the sheet.

```sh
python3 tools/review.py plan ../review/scope.json ../review/report.csv --lang en
python3 tools/review.py check ../review/scope.json ../review/report.csv --lang en
```

The initial sheet has 2 UNTESTED rows. Import as comma-separated UTF-8 text. Edit only `status`, `steps`, `observation` and `evidence`. Give a relative path such as `proof/error.txt` inside the review folder. For N/A start the observation with `Reason: ` and describe the absent condition. For BLOCKED record the attempt and obstacle. Run check again.

Exit 0 means every case has a PASS and the rest of the rows are PASS or documented N/A. Exit 1 means missing work, a failure or no PASS for a case. Exit 2 means invalid input. A plan identifier detects changes to the scope. It cannot prove the original list was complete. Verify shared evidence, exclusions and product rules yourself. A file can exist and still prove nothing.

## Measure a gap

In a local test page open the browser console, select a field in the element inspector and run the code below. Repeat for the next field. Subtract the first bottom from the second top. A bottom of 80 and a top of 96 give a gap of 16 CSS px.

```js
$0.getBoundingClientRect()
```
