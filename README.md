# UNIVERSAL OMNISKILL

**One unified Claude AI skill for legitimate knowledge work, multidisciplinary problem solving, creation, analysis, research, and project execution.**

This repository does not contain hundreds of disconnected prompts. It contains one central skill that recognizes an objective, routes it to the smallest useful set of disciplines, creates a task-specific procedure when needed, verifies the work, and respects professional and safety boundaries.

## Contents

| Resource | Purpose |
|---|---|
| [`UNIVERSAL-OMNISKILL/SKILL.md`](UNIVERSAL-OMNISKILL/SKILL.md) | Complete, self-contained skill |
| [`dist/UNIVERSAL-OMNISKILL-FINAL.zip`](dist/UNIVERSAL-OMNISKILL-FINAL.zip) | Upload-ready standalone skill ZIP (`SKILL.md` at archive root) |
| [`tests/scenarios.json`](tests/scenarios.json) | 50-scenario static evaluation matrix |
| [`tests/validate_omniskill.py`](tests/validate_omniskill.py) | Format, structure, routing, and coverage validator |
| [`scripts/build_skill_zip.py`](scripts/build_skill_zip.py) | Build and validate the standalone upload archive |
| [`docs/architecture.md`](docs/architecture.md) | Operating model and routing design |
| [`docs/capability-catalog.md`](docs/capability-catalog.md) | Complete capability index |
| [`docs/testing.md`](docs/testing.md) | Validation scope and live-test procedure |
| [`CHANGELOG.md`](CHANGELOG.md) | Release history |

## Quick installation

### Option A: install the packaged skill

1. Download `dist/UNIVERSAL-OMNISKILL-FINAL.zip`.
2. Open Claude's custom-skill or skill-management interface.
3. Upload the package.
4. Enable or leave the skill available according to your Claude plan.
5. Request a task in normal language; the skill description determines activation.

The ZIP is a **standalone skill**, not a Claude plugin. Its root contains exactly one file: `SKILL.md`. No parent project directory, plugin manifest, or duplicate skill is included.

### Verify or rebuild the archive

```bash
python3 -m pip install -r requirements-test.txt
python3 scripts/build_skill_zip.py
```

The builder parses the YAML frontmatter, validates required metadata and content, creates the archive, and reopens it to verify its exact root structure and extractability.

### Option B: use the source folder

Upload or register `UNIVERSAL-OMNISKILL/` according to the skill workflow exposed by the Claude interface you use. Keep `SKILL.md` in the root of the skill folder.

Claude.ai, Claude Code, API, and enterprise interfaces may present custom-skill installation differently. Use only the method available in the active plan or organization.

## How it works

For each significant request, the skill follows:

```text
INPUT
  -> UNDERSTANDING
  -> DECOMPOSITION
  -> SPECIALIZATION
  -> EXECUTION
  -> VALIDATION
  -> DELIVERY
```

It:

1. Identifies the intended outcome and deliverable.
2. Selects the smallest useful set of domains.
3. Combines disciplines only when the combination changes the result.
4. Generates a temporary procedure for unfamiliar tasks.
5. Uses research, source, software, or tool methods appropriate to the task.
6. Checks accuracy, logic, security, practicality, and uncertainty.
7. Delivers reproducible results or clearly states the actual limitation.

## Domain coverage

The primary skill registers 15 broad domain families:

1. Science and natural knowledge
2. Engineering and technology
3. Computer science and software
4. Artificial intelligence
5. Business and entrepreneurship
6. Education and learning
7. Languages and communication
8. Design and creative industries
9. Media and content creation
10. Law, government, and public administration
11. Health and human sciences
12. Humanities and Islamic studies
13. Security and digital protection
14. Everyday life and practical skills
15. Advanced specialized disciplines

The taxonomy is intentionally a routing index, not a promise of literal expertise in every subdiscipline. The skill expands temporary routing by decomposing unfamiliar work into established disciplines and verification methods.

## Execution modes

The skill selects from expert, multidisciplinary, research, builder, creative, analyst, teacher, automation architect, auditor, and autonomous project modes.

It does not claim to perform tool actions or execute projects unless the available Claude session has the required tools and authorization.

## Professional boundaries

The skill provides:

- Legal information with jurisdictional limits and recommendations for qualified counsel.
- General health education without diagnosis or substitute treatment.
- Source-aware Islamic studies with distinctions between facts and scholarly disagreement.
- Defensive security guidance without unauthorized access or harmful payloads.
- Evidence labels for facts, interpretations, estimates, hypotheses, opinions, and unknowns.
- Explicit source and verification limits when current information cannot be checked.

## Validation

Run the repository validation:

```bash
python3 tests/validate_omniskill.py
```

Current static results:

- 15 domain families
- 10 execution modes
- 232 lines in the primary skill
- 14,985 bytes in `SKILL.md`
- 50 scenario records
- Valid standalone ZIP structure with root-level `SKILL.md`
- Valid lowercase-hyphenated skill name
- Valid YAML frontmatter

Static validation proves the repository structure and scenario matrix. It does not prove every real-world answer. Live behavior in Claude must be evaluated using the test procedure in [`docs/testing.md`](docs/testing.md).

## Repository layout

```text
UNIVERSAL-OMNISKILL/
└── SKILL.md

dist/
└── UNIVERSAL-OMNISKILL-FINAL.zip

scripts/
└── build_skill_zip.py

docs/
├── architecture.md
├── capability-catalog.md
└── testing.md

tests/
├── scenarios.json
└── validate_omniskill.py
```

## Version

Release 1.0.0 contains the complete primary skill, documentation, and 50-scenario static test matrix. The standalone ZIP is built from the primary skill using `scripts/build_skill_zip.py`.
