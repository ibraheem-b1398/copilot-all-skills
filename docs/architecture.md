# Architecture

## Purpose

UNIVERSAL OMNISKILL is a self-contained orchestration skill. It does not depend on hundreds of installed subskills. It routes objectives into the smallest useful set of disciplines and creates temporary procedures for unfamiliar work.

## One-skill model

```text
User objective
  -> Metadata trigger
  -> Outcome and constraint analysis
  -> Domain routing
  -> Execution mode selection
  -> Temporary capability plan
  -> Execution
  -> Quality control
  -> Deliverable
```

## Routing

The 15 top-level domain families are routing categories, not independent prompts. When a request has multiple parts, the skill:

1. Extracts separate deliverables and dependencies.
2. Maps each deliverable to representative disciplines.
3. Removes disciplines that do not change the result.
4. Combines disciplines only when they interact.
5. Defines interfaces and acceptance criteria between components.

Example routes:

| Request | Primary route |
|---|---|
| Complete website | Software, UI/UX, data, security, testing, deployment |
| Educational video | Research, script, visual design, production, audio, QA |
| Scientific research | Methodology, evidence evaluation, source verification, analysis |
| Agricultural automation | Agriculture, sensors, IoT, embedded systems, software, safety |
| Documentary | History or source research, narrative, script, production, editing |

## Execution modes

Modes are combinations of behavior, not separate skills:

- Expert: one-domain depth
- Multidisciplinary: controlled cross-domain integration
- Research: evidence and source control
- Builder: usable artifacts
- Creative: original concepts and production
- Analyst: assumptions, alternatives, data, and tradeoffs
- Teacher: progressive explanation and exercises
- Automation Architect: reliable integrations and controls
- Auditor: review and weakness detection
- Autonomous Project: authorized, tool-supported stage execution

## Capability expansion

An unfamiliar field is handled by capability decomposition:

1. Identify analogous disciplines.
2. Extract required work units.
3. Identify standards and validation criteria.
4. Add the minimum safety and professional boundaries.
5. Create a task-specific procedure.
6. Retain only temporary procedures unless the platform persists a real new skill.

## Context and size

The primary file remains under the official guidance of approximately 500 lines. It intentionally avoids hundreds of bundled reference files because the routing index must work independently. Repository documentation explains the framework, while the primary skill remains self-contained.
