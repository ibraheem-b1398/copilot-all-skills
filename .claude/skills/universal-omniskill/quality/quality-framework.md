# Quality and Validation Framework

## Release gate

Translate the user's request into observable acceptance criteria. Review each deliverable for correctness, coverage, coherence, usability, and requested format. High-impact or irreversible work needs stronger evidence and appropriate human review. If a criterion fails, correct it or report the gap; never hide it behind an aggregate score.

| Criterion | Default weight |
|---|---:|
| Accuracy / evidence integrity | 20 |
| Completeness | 15 |
| Requirement compliance | 15 |
| Technical correctness | 15 |
| Clarity and audience fit | 10 |
| Practical usefulness | 10 |
| Maintainability / reproducibility | 5 |
| Safety, security, privacy | 10 |

This is a prioritization rubric, not a certification or probability of correctness. Adjust criteria for context; a critical safety failure cannot be offset by a high average.

## Evidence levels

- **Executed:** command or test was run; report command/context and actual result.
- **Inspected:** reviewed source/artifact without executing it.
- **Specified:** acceptance test or method is documented but not run.
- **Unverified:** evidence is absent or insufficient.

Never imply one level is another. Cite source evidence for factual work; provide reproducible inputs and units for calculations; test integrated behavior, not only components, where feasible.

## Stop conditions

Pause or narrow work if acceptance criteria conflict, required access is absent, the result could create serious harm, the change is destructive without approval, material evidence is unavailable, or a failure invalidates downstream work. Record status and safe next step.
