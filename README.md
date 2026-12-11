# Universal Omniskill

This repository contains one unified Claude Agent Skill: **UNIVERSAL OMNISKILL**.

## Primary deliverable

`UNIVERSAL-OMNISKILL/SKILL.md`

The skill is self-contained and uses the standard Claude/Agent Skills layout:

```text
UNIVERSAL-OMNISKILL/
└── SKILL.md
```

## Installation in Claude

1. Use `dist/UNIVERSAL-OMNISKILL.skill`, or the `UNIVERSAL-OMNISKILL` directory.
2. Keep `UNIVERSAL-OMNISKILL/SKILL.md` at the top level of the packaged skill.
3. Upload the package or add the folder through the custom-skills interface available in your Claude plan.
4. Use normal language requests. The skill activates from the description and routes work automatically; do not activate unrelated skills manually.

Claude interfaces can differ. Use the upload or custom-skills method shown in the current Claude settings for your plan.

## Scope

The skill organizes 15 broad knowledge domains and 10 execution modes, including science, engineering, software, AI, business, education, communication, design, media, law, health, humanities, security, practical life, and advanced disciplines.

It is an orchestration and quality framework, not a claim that every specialized professional problem can be solved without domain expertise, tools, sources, or human review.

## Delivery metrics

- Domain families: 15
- Execution modes: 10
- Static scenario records: 50
- Primary skill size: 14,985 bytes
- Primary skill length: 232 lines
- Official package: `dist/UNIVERSAL-OMNISKILL.skill`

## Known limitations

- Claude plan interfaces and upload procedures can change.
- The `.skill` package and source folder cover Claude Agent Skills format, but live behavior depends on the Claude interface and its available tools.
- Static validation confirms structure and scenario coverage; it does not replace real behavioral testing in Claude.
- Specialized professional outputs may require authoritative sources, local tools, licensed data, or qualified human review.

## Validation

The repository includes a static scenario suite for format, routing coverage, frontmatter, and safety requirements:

```bash
python3 tests/validate_omniskill.py
```

The suite currently defines 50 scenarios. It verifies the skill file and scenario matrix; it does not independently prove answers for every real-world domain. Live Claude response evaluation remains necessary for behavioral certification.
