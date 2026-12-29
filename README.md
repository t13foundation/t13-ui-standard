# T13 UI Standard

[![License MITNC-1.1](docs/assets/license-en.svg)](LICENSE)

[PL](README.pl.md) | **EN**

Ten agent skills and 152 checks for designing, building and reviewing interfaces. Keep your product’s visual identity. Use the same questions to judge whether people can finish a task.

[Skill map](#choose-a-skill) · [Anti-patterns](docs/en/antipatterns.md) · [Releases](https://github.com/t13foundation/t13-ui-standard/releases)

Start with one task. Design with `t13-ui-design`, compare directions with `t13-ui-critique`, build with `t13-ui-implementation` and plan acceptance with `t13-ui-qa`. An agent can inspect available views and files. Behaviour needs a running interface. Spoken feedback needs a screen reader, hardware checks need a device and USE measures need participants. Leave missing evidence visible.

## Install

For version 1.1.0 export this checkout using Python 3.10 or later. Pick a new destination. If you use a release archive instead, confirm that its version matches. The archive already contains portable folders.

```sh
python3 tools/review.py export ../t13-ui-skills
```

1. Copy the exported folders you need to your agent’s skills directory. Keep references, scripts and license together. The source folders share documentation and cannot be installed individually.
2. Start a new conversation and use the exact skill name. Pick one skill for the question at hand.
3. Open [index.html](index.html) locally to browse the guide, search by rule ID and compare sizes.

## Choose a skill

- [t13-ui-design](skills/t13-ui-design/SKILL.md) plans the task, states and visual roles.
- [t13-ui-critique](skills/t13-ui-critique/SKILL.md) compares creative directions and explains what to protect, change or test.
- [t13-ui-implementation](skills/t13-ui-implementation/SKILL.md) builds the agreed design and checks its behaviour.
- [t13-ui-qa](skills/t13-ui-qa/SKILL.md) plans and combines the review. For a narrower question, choose a specialist.
  - [Visual quality](skills/t13-ui-visual-qa/SKILL.md)
  - [Usability](skills/t13-ui-usability-qa/SKILL.md)
  - [Accessibility](skills/t13-ui-accessibility-qa/SKILL.md)
  - [Responsive layout](skills/t13-ui-responsive-qa/SKILL.md)
  - [Content](skills/t13-ui-content-qa/SKILL.md)
  - [Design system](skills/t13-ui-system-qa/SKILL.md)

> Use t13-ui-critique on this event page. Does the oversized date help people find the right performance? Compare two treatments. Keep the character of the poster.

> Use t13-ui-qa to review saving an address in my application. Try an empty field, correct it and reopen the saved record. Report the steps, observations and evidence for each check. Leave the application unchanged.

## Use the checklists

Read [why the checks matter](docs/en/why.md), choose the [review method](docs/en/audit.md) and follow the [field guide](docs/en/guide.md) to prepare a sheet for your own project.

| Chapter | Checks |
|---|---:|
| [Anti-patterns and deliberate exceptions](docs/en/antipatterns.md) | 20 |
| [Usability and participant measures](docs/en/principles.md) | 13 |
| [Type, colour, spacing, shape and layout](docs/en/foundations.md) | 21 |
| [Components and their states](docs/en/components.md) | 20 |
| [Tasks, language and system consistency](docs/en/patterns.md) | 18 |
| [Web accessibility](docs/en/accessibility.md) | 55 |
| [Native applications](docs/en/platforms.md) | 5 |

A completed sheet records evidence for the declared scope. Have a reviewer verify that the evidence supports each result. Keep local requirements, exclusions and missing evidence visible.

## Contribute

Change both languages together. Preserve identifiers, give a case that passes and one that fails, and leave private captures out. Rebuild the offline catalogue and run the checks.

```sh
python3 tools/build_index.py
python3 -m unittest discover -s tests -v
```

The optional browser test requires Playwright for Python and its Chromium browser. Run `python3 tests/browser.py`.

## License

[MITNC-1.1](LICENSE) applies to the text, skills and tools. Source is available under its terms and exclusions. Keep the complete license with redistributed copies.
