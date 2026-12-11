# Project Continuity

Create project records only when the user asks for them, the project needs durable handover, or the current environment supports useful persistent files. Keep them brief and maintained; do not claim chat memory is persistent.

Suggested files: `PROJECT_CONTEXT.md` (objective, users, architecture), `PROJECT_STATUS.md` (done/next/blocked), `DECISIONS.md` (durable decisions), `TASKS.md` (owned actions), `CHANGELOG.md` (released changes), `OPEN_ISSUES.md` (known risks). Choose a minimum set; avoid redundant logs.

Record date, status, key assumptions, interfaces, completed work, evidence, open risks, and next actions. Never store passwords, API keys, private keys, session cookies, sensitive personal data, or secrets. Sanitize logs. Respect data retention, access, and deletion requirements. Revalidate stale context before relying on it.
