# Universal Omniskill

A modular, installable Agent Skill for Claude: one clear orchestration entrypoint, 25 domain playbooks, 75 specialist modules (including 24 individually maintained language specialists), shared professional methods, safety guidance, and executable repository/package validation. It routes work using progressive disclosure rather than loading every playbook on every request.

This project provides instructions and reference assets; it does not grant model credentials, tool access, persistent memory, professional qualifications, or universal product compatibility. It is not Anthropic-certified.

## What is implemented

- **One master skill:** `.claude/skills/universal-omniskill/SKILL.md`, with valid compact Agent Skills metadata and focused routing instructions.
- **25 indexed domains / 75 specialist modules:** see `manifest/domains.yaml`, `manifest/modules.yaml`, and `manifest/capabilities.yaml` (JSON syntax, valid YAML subset), plus each `domains/<domain>/README.md`.
- **Shared execution system:** intake/routing, multidisciplinary coordination, research integrity, software delivery, continuity, templates, quality review, privacy, safety, and human oversight.
- **Cross-surface package:** ZIP with entrypoint at archive root and linked resources preserved.
- **Tests:** 20 static acceptance checks, a 50-prompt routing scenario catalog, a reference-integrity/package builder, and clear separation from live behavioral evaluation.

Read [`docs/capability-catalog.md`](docs/capability-catalog.md) for the coverage index, [`docs/architecture.md`](docs/architecture.md) for design choices, and the skill's [`docs/compatibility.md`](.claude/skills/universal-omniskill/docs/compatibility.md) for installation distinctions and official source links.

## How it works

```text
Request -> outcome/constraints -> primary specialist + minimal collaborators
        -> dependency-aware execution -> evidence-based validation -> handoff
```

The entrypoint points to relevant resources only as needed. Domain modules share common safety, research, and quality requirements, and define distinct inputs, workflows, output expectations, failure handling, and integration criteria. No module is an independent agent: the model and environment determine actual execution and tools.

## Install and activate

### Claude Code — project scope

This repository's skill is already at the project discovery path:

```text
.claude/skills/universal-omniskill/SKILL.md
```

Open the repository with Claude Code, check `/skills`, then invoke `/universal-omniskill` or make a request that matches its description. Commit the `.claude/skills/universal-omniskill/` directory to share project-scoped files. A personal install is a copy of that entire directory to `~/.claude/skills/universal-omniskill/`; it is machine-local. Cowork/cloud account skills are managed separately. Follow current Claude Code docs and local permission controls.

### Claude.ai — custom Skill upload

1. Build the package using the commands below.
2. Upload `dist/UNIVERSAL-OMNISKILL-FINAL.zip` in the custom Skills management interface available to your account.
3. Enable it there and try a representative prompt.

The archive contains a root `SKILL.md` and all supporting resources. Repository changes do not automatically sync to a Claude.ai account. Plan and workspace feature availability can vary; this repository cannot install or enable it on your behalf.

### Claude API / Agent SDK

This is not an API skill ID. Use the separate current API Skills workflow to create/upload the package and configure the required code-execution tool. For filesystem skills in an Agent SDK, configure the supported setting sources and Skill tool according to the SDK documentation. Neither integration has been live-tested here.

**Do not confuse these install paths:** a Claude Code filesystem skill, a Claude.ai uploaded custom Skill, an API Skill, and an SDK-discovered file are separately configured surfaces.

## Validate and package

No third-party Python dependencies are required.

```bash
python3 scripts/generate_domain_modules.py  # regenerate curated module pages/manifests
python3 scripts/build_skill_zip.py          # validate resources and build the ZIP
python3 tests/validate_omniskill.py         # run 20 static acceptance checks
```

The packaging validator checks metadata constraints, Markdown links, machine-readable manifests, safe archive paths, root-level `SKILL.md`, exact source/package bytes, and ZIP integrity. The test suite validates structural and documented behavior. Neither proves how a live model will respond. Do not call a test pass a live Claude certification.

## Extend or update

1. Check `manifest/modules.yaml` and the domain catalog for an existing equivalent.
2. Choose a stable domain ID (`D01`–`D25`) and unique specialist ID; keep scope distinct.
3. Add actionable scope, capabilities, inputs, workflow, decisions, outputs, quality, errors, safety, limits, references, integration, evaluation criteria, and an example.
4. Update the curated `DOMAINS` / `LANGUAGES` source in `scripts/generate_domain_modules.py` or carefully update the generated specialist and manifests together. The generator currently owns the registry source of truth.
5. Update `docs/capability-catalog.md`, routing scenarios, and tests when coverage changes.
6. Run generator, builder, and test suite; inspect the diff and ZIP contents. Record a version/changelog entry for releases.
7. For policy, standards, or runtime-sensitive changes, verify current authoritative sources and note the review date.

Do not add placeholder modules to increase counts. For a major schema change, update the module template/rendering and validator together. Deprecate by documenting replacement and migration before removing an ID.

## Layout

```text
.claude/skills/universal-omniskill/
├── SKILL.md
├── core/                  # orchestration and reusable workflows
├── domains/               # 25 domain indexes + 75 specialist modules
├── manifest/              # YAML-compatible JSON registries
├── shared/                # research, software, templates, continuity
├── quality/               # evaluation and review checklists
├── safety/                # policy, privacy, human oversight
└── docs/compatibility.md  # per-product setup and official sources
UNIVERSAL-OMNISKILL/SKILL.md  # synchronized legacy source path
scripts/                    # deterministic generation and packaging
 tests/                     # static checks and routing scenarios
 dist/                      # built upload archive
```

## Test status and limitations

The test report in [`docs/testing.md`](docs/testing.md) records what was actually run. Static checks cover repository structure, metadata, reference integrity, routing catalog, safety statements, language guidance, and packaging. Live Claude.ai, Claude Code, API, SDK, external integrations, and all 50 response scenarios have **not** been behaviorally certified. Current tool availability and policy must be checked in the active product.

## License and versioning

No `LICENSE` file is included because no license grant was supplied or verified. Do not infer redistribution or reuse rights from the presence of these files; clarify rights with the repository owner before public redistribution. Release details are tracked in [`CHANGELOG.md`](CHANGELOG.md), and the current ecosystem version is in [`VERSION`](VERSION). Specialist modules declare their module version; changes should keep generator output, package, tests, and documentation consistent.
