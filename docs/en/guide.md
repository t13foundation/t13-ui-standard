# A first review

Open [the examples](../../examples/index.html#en) from disk. Choose **Form**. Keep the fault off, leave the field empty and press Enter. There should be a message naming the field and the allowed range. Enter 2, review, go back, then confirm. The number must survive. With the fault on, “Error” leaves the next step unclear.

## Prepare a sheet

Copy [the scope](../../examples/scope.json) to a private directory outside the repository. Replace the version with your build identifier. Use one case per task and setting. Give each a unique ID. Include the entry point, role, data, expected state, language, theme, input, device, width, height and environment. Record any excluded combinations separately. Freeze the reviewed scope before running the first case.

Use `focused` for explicitly listed checks. To run every rule per case change `scope` to `full` and remove `checks`. The tool cannot discover missing cases. Compare the list to the product inventory. A full catalogue on a sample still covers only that sample.

Try the included scope from the repository root. Choose a new sheet path. The default language is English. Use the same language for both commands.

```sh
python3 tools/review.py plan examples/scope.json ../trial.csv --lang en
python3 tools/review.py check examples/scope.json ../trial.csv --lang en
```

The first check should show 4 UNTESTED. Edit only `status`, `steps`, `observation` and `evidence`. Use a comma separator, UTF-8 and plain text cells. Keep private data out of the sheet. Use an evidence path relative to the sheet, such as `proof/01.txt`. A text file can index multiple captures. Include time, environment, measured values and the exact step. A blocked row needs the attempted steps and the obstacle. N/A needs a reason and proof.

Run `check` again. Exit 0 means the declared rows reconcile with at least one PASS and only supported exclusions. Exit 1 means incomplete work or a failed check. Exit 2 means invalid input, changed columns, duplicate rows or missing files. The tool checks file presence and size. Review the content yourself. A screenshot cannot prove spoken output, persistence or keyboard operation.

## Test the tests

```sh
python3 -m unittest discover -s tests -v
python3 -m http.server 8000 --bind 127.0.0.1
```

Open [the local test page](http://127.0.0.1:8000/tests/examples.html). Expect 40 passing combinations. The plus sign means regular mode. The minus sign means a deliberate fault must be caught. The tests compare row totals, error details, form state and paragraph contrast on white. They also check page width and a short table heading. Stop the server with Ctrl+C.

Repeat the examples with real keys and touch. Test larger text and spacing. Check the focus after going back. Listen to the error with a screen reader. A script that directly activates a control cannot establish that a person can reach it.

## Measure a control

Open the local sample and choose **Form**. In the page’s developer console, take the [measurement function](../../tools/measure.js) and append `(document.querySelector("#seats"))` to its closing parenthesis in the same expression. Await the result. Compare the field and the action below it. The four values in `box` are left, top, width and height in CSS pixels. To measure a vertical gap, subtract the first box’s top and height from the next box’s top. Check the visible result as well. A transparent background needs the layers behind it for contrast checks.
