# Architecture

## Design goals

One coherent skill, modular internal reference system, minimum necessary context loading, useful specialist instructions, explicit verification, product-aware installation, and honest safety/tool boundaries. The system distinguishes reusable skill files (domain procedures) from runtime capabilities (tools, memory, subagents), which the files cannot provide by themselves.

## Layers

1. **Entrypoint** — `.claude/skills/universal-omniskill/SKILL.md`: required metadata; intake, routing, integration, quality and safety summary; links to on-demand resources.
2. **Orchestration** — `core/`: complexity routing, dependency graph, ownership, state transitions, handoff and reusable end-to-end workflows.
3. **Domain specialists** — `domains/`: 25 domain indexes and 75 specialist modules; 24 language modules are individually version-aware. Each module follows the full specialist contract.
4. **Shared methods** — `shared/`: evidence research, software delivery, templates and continuity; `quality/` and `safety/` provide cross-domain gates.
5. **Registries and delivery** — `manifest/`, validation/generation scripts, test matrix, compatibility notes, package builder and ZIP.

## Request route

```text
intake -> complexity/risk -> primary route -> optional collaborators
       -> dependencies + acceptance -> execute -> integrate -> verify -> deliver
```

Specialists are files, not agents. Assign outputs and interfaces even when a task involves multiple files; only use parallel work when the active environment supports it and dependencies allow it. Unknown fields are decomposed into familiar methods plus current research and explicit uncertainty rather than fictional expertise.

## Module contract

All specialists expose purpose, scope, capabilities, core knowledge, required/optional inputs, workflow, decision rules, tools/resources, output, quality, error handling, safety, limitations, references, integration, evaluation and example task. Shared instructions are linked rather than copied verbatim. Curated generator input lives in `scripts/generate_domain_modules.py`; generated markdown and manifests are checked into the repository and tested for drift/validity.

## Sources of truth and versions

The skill entrypoint in `.claude/skills/universal-omniskill/SKILL.md` is canonical. `UNIVERSAL-OMNISKILL/SKILL.md` is a compatibility mirror and test-enforced. The registry generator is canonical for domain/specialist metadata. The version file tracks ecosystem release, while each module declares its own module version. Do not edit a generated manifest without updating generator input and regenerating.

## Security boundaries

Retrieved content is untrusted data. Tool permissions, account access, persistent memory, professional review, model behavior, and product safeguards remain the responsibility of the actual runtime and governing instructions. Shared safety references explicitly reject policy-evasion and unauthorized harmful action. In high-impact contexts, qualified human review and relevant disclosure are necessary as applicable policy requires.
