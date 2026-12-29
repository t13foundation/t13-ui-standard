# Follow the result

A sample task is to reserve one seat. Before starting, the person knows the day. At the end they can check the time, find the seat again and change the booking. Include interruptions between those points.

## Tasks

| ID | Test | Pass when | Evidence |
|---|---|---|---|
| FLOW-01 | Start with no records. Skip the introduction and return. | A first useful action is visible. An empty account, an empty search and a loading failure offer different next steps. | Three states and first result. |
| FLOW-02 | Sign in with an expired session during work. | Explain what expired. After signing in, return to the permitted task with safe entries restored. A guest sees no false expiry. | Return path and restored fields. |
| FLOW-03 | Enter data, go back a step, refresh and leave with edits. | Progress is accurate. The final action shows what it commits. Unsaved work can be kept or deliberately discarded. | Step list and draft after return. |
| FLOW-04 | Filter, sort, open an item and return. Clear all filters. | Summaries use only matching rows. Query, count, sort, location and focus return. Clearing restores the full permitted set. | Identifiers before and after. |
| FLOW-05 | Select across pages and simulate partial failure. | Preview names the scope and count. Successful items stay done. Retry affects failed items only. | Selected, affected and retried sets. |
| FLOW-06 | Delete, cancel, then confirm on a disposable item. | The object and consequences are explicit. Cancel leaves it intact. Undo restores dependencies within the promised time. | Item and related counts. |
| FLOW-07 | Edit offline, reconnect after a newer edit and retry. | Local work is marked pending. A conflict lets the user compare versions. No silent loss or duplicate save. | Both values and final read. |
| FLOW-08 | Switch to a read-only demo role using the role selector. | Actions and explanations agree with the role. Lists, counts and suggestions show only permitted content. UI checks alone cannot establish server enforcement. | Role matrix and visible facts. |
| FLOW-09 | Stop generated text midway. Retry and inspect the proposed action. | Partial results are labelled. The reader can stop, edit and reject. Consequential actions require informed approval. Announcements describe milestones. | Interrupted state, spoken updates and effect. |
| FLOW-10 | Count decisions before the first useful result. Hide advanced options, then change one, collapse and submit with an error inside. | The basic task works with safe defaults. Each required decision has a reason. No hidden charge, active filter or error. Reopening preserves choices. | Decision list, default result and correction path. |

## Language and formatting

| ID | Test | Pass when | Evidence |
|---|---|---|---|
| COPY-01 | Read labels without surrounding text. | Use one term per object. Replace vague confirmation with the verb and object, such as “Cancel booking”. | Original, revision and actual effect. |
| COPY-02 | Read a failure aloud and follow its instruction. | It says what happened, what survived and how to continue without blame or unexplained codes. | Message and next result. |
| COPY-03 | Check each supported language at the allowed limits and one step outside. For plurals use 0, 1, 2, 5, 12 and 22 where possible. | Meaning, tone, plural forms, separators, units, dates and time zones fit the locale. No fragments from another language. For right-to-left scripts check reading order, navigation direction and numbers within text. | Paired strings and formatted values. |
| COPY-04 | Review line breaks, punctuation and headings at each width. | Keep short words with their phrase where the language requires it. Keep headings with content and numbers with units. In Polish prose avoid single-letter line endings. Prevent overflow. | Narrow and wide paragraphs. |

## System consistency

| ID | Test | Pass when | Evidence |
|---|---|---|---|
| SYS-01 | Trace the same element across actual views. | One shared definition governs equivalent behaviour. Each different role has a reason. No local lookalike hides a different action. | Definition, consumers and variant list. |
| SYS-02 | Trace a colour, a gap and a type role in each theme. | Base values feed named roles. Add a component alias only when it needs independent control. Rendered values follow the chosen role. | Source path, alias chain and measurements. |
| SYS-03 | Compare a shared change with its previous version. For a first version, record why comparison is N/A and save a baseline. | Every intended consumer reflects the change. Unrelated roles retain their behaviour. Test the actual screen as well as the isolated control. | Consumer list and paired results. |
| SYS-04 | Change theme and density on a real screen. Trace its text, gaps, grid, corners, icons and focus back to definitions. | Equivalent roles share the agreed values. Exceptions have a reason and owner. No missing reference, loop or wrong unit. | Example chain, resolved values and exceptions. |
