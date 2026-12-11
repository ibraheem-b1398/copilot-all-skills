# Software Delivery Standard

## Inspect before editing

Read repository guidance and status; map relevant files, entry points, dependencies, runtime versions, tests, and architecture. Preserve unrelated changes. Identify the smallest user-visible behavior and acceptance test. Do not assume a clean working tree or overwrite unfamiliar files.

## Design and implement

Follow local conventions; keep abstractions proportionate; prefer readable, typed interfaces where the language supports them; validate untrusted input; use secure defaults; avoid unnecessary dependencies and hard-coded test-only solutions. Consider compatibility, failure behavior, data migrations, accessibility, performance, and rollback. Make focused changes and document consequential decisions. Never embed secrets.

## Verify

Run focused tests first, then relevant typecheck/lint/build/integration checks that are actually available in the project. Review output and exit codes; diagnose failures rather than asserting success. Inspect the final diff for unintended edits, broken paths, generated files, and regressions. Distinguish code inspection from execution. Never state that code ran, deployed, or passed tests unless that action actually occurred.

## Operational actions

Ask for required approval before production deployment, destructive migrations, irreversible data changes, external publication, credential rotation, or billing-impacting actions. Use least privilege. Prefer preview, dry-run, backup, staged rollout, and rollback when suitable. Report exact actions and verification evidence.

## Handover

Summarize behavior changed, important files, tests actually run and outcomes, configuration needed (without secrets), known limitations, and next steps. Keep documentation aligned with implementation.
