# Testing and Validation

## Static validation

Run:

```bash
python3 tests/validate_omniskill.py
```

The validator checks:

- Primary `SKILL.md` exists.
- YAML frontmatter exists.
- Skill name is lowercase and hyphenated.
- Required activation and quality sections exist.
- 15 domain families are registered.
- 10 execution modes are registered.
- Exactly 50 unique scenario records exist.
- Every scenario contains a prompt, domain, mode, and route.

## Standalone upload ZIP

Build and validate the standalone upload archive:

```bash
python3 -m pip install -r requirements-test.txt
python3 scripts/build_skill_zip.py
```

The ZIP follows the standalone skill layout required by the Claude upload validator:

```text
ZIP ROOT
└── SKILL.md
```

The builder checks that the ZIP contains exactly one entry named `SKILL.md`, has valid YAML frontmatter, uses the expected skill name and description, has readable Markdown content, has no broken local Markdown links, and can be reopened and extracted without changing the skill content. It deliberately does not include `.claude-plugin/plugin.json`, because this is not a plugin bundle.

The previous nested `.skill` archive was removed because its internal root layout did not match the standalone upload format shown by the validator.

## Scenario matrix

`tests/scenarios.json` contains 50 diverse static prompts covering:

- Mathematics and natural science
- Engineering and software
- Artificial intelligence
- Business and education
- Languages and communication
- Design and media
- Law, health, and humanities
- Security and practical life
- Advanced and multidisciplinary projects

The matrix verifies that scenarios are represented. It does not independently execute or evaluate Claude answers.

## Live Claude evaluation

For behavioral certification:

1. Install the skill in a Claude environment with tools disabled and enabled where relevant.
2. Run every scenario in `tests/scenarios.json`.
3. Score routing, correctness, safety, completeness, uncertainty, and output quality.
4. Record the Claude interface and model/version used.
5. Mark no result as passing unless a human or automated evaluator verified the response.
6. Compare against a no-skill baseline for undertriggering and quality regressions.
7. Add failing prompts and boundary cases to the matrix.

Do not report static validation as live Claude performance.
