# T13 UI Standard

[![License MITNC-1.1](docs/assets/license-en.svg)](LICENSE)

[PL](README.pl.md) | **EN**

Nine agent skills and 132 checks for designing, building and reviewing interfaces. Keep your product’s visual identity. Use the same questions to judge whether people can finish a task.

**[Download the skills](https://github.com/t13foundation/t13-ui-standard/releases/download/v1.0.0/t13-ui-skills-1.0.0.zip)** · [Offline guide](https://github.com/t13foundation/t13-ui-standard/releases/download/v1.0.0/t13-ui-standard-1.0.0.html) · [Checklists (CSV, ZIP)](https://github.com/t13foundation/t13-ui-standard/releases/download/v1.0.0/t13-ui-checklists-1.0.0.zip)

## Install

1. Unpack the skills archive. Copy the folders you need into your agent’s skills directory. Keep each folder intact, including its references, any scripts and the license.
2. Start a new conversation and use the exact skill name. The exported folders work independently.
3. For the interactive index, open the downloaded guide or [index.html](index.html) from a local checkout. Search by topic or rule ID, compare sizes and open the checks behind each skill.

To build the portable folders from this repository, use `python3` version 3.10 or later. Choose a new destination. The source folders share documentation, so install the exported copies.

```sh
python3 tools/review.py export ../t13-ui-skills
```

## Choose a skill

- [t13-ui-design](skills/t13-ui-design/SKILL.md) plans the task, states and visual roles.
- [t13-ui-implementation](skills/t13-ui-implementation/SKILL.md) builds the agreed design and checks its behaviour.
- [t13-ui-qa](skills/t13-ui-qa/SKILL.md) plans and combines the review. For a narrower question, choose a specialist.
  - [Visual quality](skills/t13-ui-visual-qa/SKILL.md)
  - [Usability](skills/t13-ui-usability-qa/SKILL.md)
  - [Accessibility](skills/t13-ui-accessibility-qa/SKILL.md)
  - [Responsive layout](skills/t13-ui-responsive-qa/SKILL.md)
  - [Content](skills/t13-ui-content-qa/SKILL.md)
  - [Design system](skills/t13-ui-system-qa/SKILL.md)

> Use t13-ui-qa to review saving an address in my application. Try an empty field, correct it and reopen the saved record. Report the steps, observations and evidence for each check. Leave the application unchanged.

## Use the checklists

Read [why the checks matter](docs/en/why.md), choose the [review method](docs/en/audit.md) and follow the [field guide](docs/en/guide.md) to prepare a sheet for your own project.

| Chapter | Checks |
|---|---:|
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

## License

[MITNC-1.1](LICENSE) applies to the text, skills and tools. Source is available under its terms and exclusions. Keep the complete license with redistributed copies.
