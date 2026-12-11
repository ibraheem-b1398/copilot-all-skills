# Product Compatibility and Installation

**Checked:** 2026-12-11. Product features, plan availability, and steps can change; recheck the linked official documentation before distribution. This project is not certified by Anthropic. Shared `SKILL.md` plus ordinary Markdown references use the Agent Skills filesystem model, but a package supported by one surface is not automatically installed or enabled on another.

## Product distinction

| Surface | This package's supported path | What is not implied |
|---|---|---|
| Claude Code | Project skill at `.claude/skills/universal-omniskill/`; invoke as `/universal-omniskill` or let matching requests select it. Commit with the repository to share project-scoped source. | No automatic install in Claude.ai; project skill discovery depends on session/repository context and settings. |
| Claude.ai custom Skills | Upload a ZIP whose archive root contains `SKILL.md` and the referenced skill resources. Use the custom-skill interface available to the account/plan; enable it there. | Upload/availability is account and product dependent; not centrally deployed merely by committing files. |
| Claude API Skills | Separate API workflow: create/upload the skill through the current Skills API and configure the required code-execution/container tool as documented. | This local ZIP is not an API skill ID and is not available until separately uploaded/configured. |
| Agent SDK / other agents | Filesystem discovery and skill loading depend on SDK/product settings, tool allowlists, and configuration. Use current SDK docs. | No automatic discovery across every SDK, agent, host, or tool. |

## Install for Claude Code (project-scoped)

1. Keep the skill directory in the repository at `.claude/skills/universal-omniskill/` with `SKILL.md` and its referenced resource directories intact.
2. Commit the directory with your project if you want teammates or eligible repository sessions to receive it.
3. Start Claude Code in the repository and check `/skills`; invoke `/universal-omniskill` directly if desired. Follow current permission settings and review tool actions normally.
4. Project skill source is not a Cowork/cloud upload. For user-level install, copy the directory to `~/.claude/skills/universal-omniskill/` (personal and machine-local). Use Claude.ai account skill management for account-synced Cowork/cloud sessions instead.

## Install for Claude.ai

1. Build `dist/UNIVERSAL-OMNISKILL-FINAL.zip` with the repository packaging script.
2. Confirm the ZIP integrity and that `SKILL.md` and all linked resources are at the archive root/relative paths as validated.
3. In Claude.ai, open the custom Skills management interface documented by the current product, upload the ZIP, and enable the skill if supported on the account.
4. Test a representative request and confirm the skill is enabled. Upload changes again when updating; repository commits do not sync automatically.

Account availability and UI labels can change. If custom Skills are not offered on the current plan or workspace, do not claim installation succeeded.

## API and SDK

The API has its own Skills API and tool/container setup. Follow the current official API documentation for skill creation, versioning, identifiers, and code execution. SDK filesystem skills are distinct and may require explicitly enabling project/user settings and a Skill tool. This repository does not call an API, upload itself, provision an SDK, or contain a skill ID. Treat API/SDK deployment as unverified until completed in that environment.

## Format and authoring constraints

The entrypoint uses required lowercase hyphenated `name` and concise `description` frontmatter. Bundled resources use relative Markdown links and progressive disclosure. The package validator checks repository-defined constraints, root layout, references, and archive contents; it is not Anthropic's proprietary validator. Claude Code has additional frontmatter and invocation features; this package avoids depending on product-specific extensions. Keep the entrypoint focused and route to detail in references.

## Official sources consulted

- [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) — format, metadata, progressive disclosure, bundled references, and product-level distinction.
- [Claude Code Skills](https://code.claude.com/docs/en/skills) — current project/personal discovery, invocation, supporting files, and Claude Code-specific features.
- [Usage Policy](https://www.anthropic.com/legal/aup) — policy text shown as effective 2026-12-08 when checked; recheck for updates and applicable requirements.
- [Anthropic Legal](https://www.anthropic.com/legal) — policy and terms index.

Documentation was consulted on 2026-12-11. This is a documentation review, not a claim that each environment's upload, installation, or runtime behavior was live-tested.
