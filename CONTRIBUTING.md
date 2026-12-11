# Contributing

## Principles

Build useful, bounded instructions rather than filler. Keep the central entrypoint concise, expose specialist detail progressively, avoid redundant domains, and distinguish what can be instructed from what the active product can actually execute. Respect policy, privacy, rights, and user work. Never claim unrun tests or universal compatibility.

## Add or revise a specialist

1. Inspect `manifest/modules.yaml`, domain indexes, and `docs/capability-catalog.md` for overlap.
2. Choose the correct existing domain where possible; use stable IDs and distinct scope.
3. Update the curated source in `scripts/generate_domain_modules.py` and regenerate its domain page, module, and manifests. Include the complete required specialist sections and actionable domain-specific steps.
4. Add credible official references as links only when verified; avoid embedding stale claims as current truth.
5. Update coverage docs and focused static tests/scenarios; set behavioral scenarios to `NOT RUN` until actually evaluated.
6. Run generator, package builder, and tests. Inspect `git diff`, generated ZIP paths, and any changed legacy mirror.
7. Update `VERSION`/`CHANGELOG.md` for a release and `docs/compatibility.md` if product assumptions changed.

## Quality and security

Keep dependencies minimal (the project validation scripts use Python standard library). Do not add credentials, user data, generated caches, or large unrelated artifacts. Never introduce bypass instructions, hidden harmful capabilities, unauthorized tool actions, or invented integrations. For high-impact workflows, include qualified human review and applicable disclosure/safety controls.

## Review checklist

- Does the change solve a real coverage gap without duplication?
- Are module IDs, links, manifest entries, and generated files consistent?
- Are assumptions, failure handling, output, limitations, and safety explicit?
- Are official sources and dates checked where the claim can change?
- Did all local tests actually run, and are remaining live checks labeled?
- Is the distribution archive rebuilt and validated?
