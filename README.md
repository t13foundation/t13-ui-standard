# T13 UI Standard

[Polski](README.pl.md) · EN

Bilingual UI design principles, agent skills, and practical tests for usability, accessibility, and visual consistency.

**Try it in two minutes.** Open [the examples](examples/index.html#en) locally. Choose **Table**, show open tasks and add the costs. Turn on **Introduce a fault**, filter again and compare. Both versions look convincing. Only one gives you the right total.

## What to use

1. **Design a task.** Start with [T13 UI Principles](docs/en/principles.md). Pick a [profile](docs/en/foundations.md) for the work people do. Keep the product’s own style.
2. **Build the states.** Choose [components](docs/en/components.md), then connect them into [complete tasks](docs/en/patterns.md). Include failure and return paths. Apply the [web accessibility checks](docs/en/accessibility.md) as you go.
3. **Review a result.** Follow the [review procedure](docs/en/audit.md). Write down the scope before testing. Use the [field guide](docs/en/guide.md) to prepare a sheet, attach evidence and check for gaps.

The 116 checks have the same identifiers in both languages. A product can add brand and platform checks. Keep the shared outcomes, even if the typography, colours or spacing change.

## Agent skills

Run this from the repository root with a 3.10+ interpreter available as `python3`. The built-in modules are enough.

```sh
python3 tools/review.py export ../t13-ui-skills
```

Choose a new destination. Copy any **complete exported folder** into the skill directory supported by your agent. Keep its references and license. Each folder works independently. Source folders in this repository share the same documents. The optional report tool stays in this repository.

- [Design](skills/t13-ui-design/SKILL.md) · [Implementation](skills/t13-ui-implementation/SKILL.md) · [Full review](skills/t13-ui-qa/SKILL.md)
- [Visual quality](skills/t13-ui-visual-qa/SKILL.md) · [Usability](skills/t13-ui-usability-qa/SKILL.md) · [Accessibility](skills/t13-ui-accessibility-qa/SKILL.md)
- [Responsive layout](skills/t13-ui-responsive-qa/SKILL.md) · [Content](skills/t13-ui-content-qa/SKILL.md) · [Design system](skills/t13-ui-system-qa/SKILL.md)

> Use `t13-ui-qa` on the sample booking form. Test an empty field, 5 and 2 in both languages. Compare both fault settings with the keyboard. Limit the review to A-3.3.1 and A-3.3.3. Return steps, observations and counts. Keep the files unchanged.

## Changes and license

For a contribution, give a case that passes and one that fails. Update both languages together, preserve rule identifiers and run the [checks](docs/en/guide.md). Use invented data. Keep private captures out of contributions.

[MITNC-1.1](LICENSE) applies to the text, skills, examples and tools. Source is available under the terms and exclusions in the license. Keep the complete license with redistributed copies.
