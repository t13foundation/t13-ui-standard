# A first review

Open [the examples](../../examples/index.html#en) from disk. Choose **Form**. Leave **Introduce a fault** unchecked.

1. Press Tab until you reach **Number of seats (1–4)**. Leave the field empty and press Enter. Does the message name the field and the allowed range?
2. Enter 2, choose **Review**, then **Edit**. Check that the field still shows 2.
3. Choose **Review** again, then **Reserve**. Check the number on the confirmation screen.
4. Turn on **Introduce a fault**. Use Shift+Tab to return to the empty field and press Enter. The word “Error” leaves you guessing which field to fix and how.

## Prepare a sheet

Run the two commands below in the repository folder to try the sample. Choose a new sheet path. Use the same language for both commands.

```sh
python3 tools/review.py plan examples/scope.json ../trial.csv --lang en
python3 tools/review.py check examples/scope.json ../trial.csv --lang en
```

The first check should show 4 UNTESTED. For each row, follow the test and fill in just four cells.

- `status` records the [outcome](audit.md). Use PASS only with proof.
- `steps` lists what you did.
- `observation` describes what actually happened.
- `evidence` points to a file that lets someone check the result.

Use a comma separator, UTF-8 and plain text cells. Keep private data out of the sheet. Use an evidence path relative to the sheet, such as `proof/01.txt`. A text file can index multiple captures. Include time, environment, measured values and the exact step. A blocked row needs the attempted steps and the obstacle. N/A needs a reason and proof.

Run `check` again. Exit 0 means the declared rows reconcile with at least one PASS and only supported exclusions. Exit 1 means incomplete work or a failed check. Exit 2 means invalid input, changed columns, duplicate rows or missing files. The tool checks file presence and size. Review the content yourself. A screenshot cannot prove spoken output, persistence or keyboard operation.

## Review your product

Copy [the sample scope](../../examples/scope.json) to a private folder. Replace `examples/scope.json` in **both commands** with the path to your copy. Keep the approved copy unchanged during the review. For a different configuration, create a new scope and a new sheet.

- Set `version` to the build under review. Use `scope` set to `focused` for the rules listed in `checks`. For all 116 rules per case, use `full` and remove `checks`.
- Give each combination its own entry in `cases`. Use exactly three fields. Put a unique name in `id`, the task and expected result in `task`, and the conditions in `setup`. Describe the starting view, data, role, language, theme, input method, device, width, height, environment and fault setting there. Extra fields and duplicate keys are rejected.
- Compare this list with the real screens and record reasons for exclusions. The tool cannot find a missing screen. Running every check on one screen still covers just that screen.
- Keep the scope file, results and evidence separate. A report or the scope definition cannot serve as its own evidence. The checker verifies file presence and size. Decide whether the contents support the result.

## Test the tests

```sh
python3 -m unittest discover -s tests -v
python3 -m http.server 8000 --bind 127.0.0.1
```

Open [the local test page](http://127.0.0.1:8000/tests/examples.html). Expect 40 passing combinations. The plus sign means regular mode. The minus sign means a deliberate fault must be caught. The tests compare row totals, error details, form state and paragraph contrast on white. They also check page width and a short table heading. Stop the server with Ctrl+C.

Repeat the examples with real keys and touch. Test larger text and spacing. Check the focus after going back. Listen to the error with a screen reader. A script that directly activates a control cannot establish that a person can reach it.

## Measure a control

Open the local sample and choose **Form**. In the page’s developer console, take the [measurement function](../../tools/measure.js) and append `(document.querySelector("#seats"))` to its closing parenthesis in the same expression. Await the result. Compare the field and the action below it. The four values in `box` are left, top, width and height in CSS pixels. To measure a vertical gap, subtract the first box’s top and height from the next box’s top. Check the visible result as well. A transparent background needs the layers behind it for contrast checks.
