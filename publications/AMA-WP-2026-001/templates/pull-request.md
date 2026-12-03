# Pull Request Template

> Use this template for PR descriptions. Every section is required per STD-DOC-001.
> Mark "N/A" with a brief explanation if a section does not apply.

---

## Milestone

- **Milestone ID:** [e.g., 1.0.0]
- **Approval reference:** [link or description of the approval]

## Objective and Approved Scope

[What this PR implements and the boundaries of the approved scope.]

## Implementation Summary

[Concise description of what was done.]

## Architectural Decisions and Rationale

[Significant design choices and why they were made. Include any new dependencies.]

## Files and Dependencies Changed

**Files changed:**
- `path/to/file` — [what changed]

**Dependencies:**
- Added: [package, version, reason] (approved: yes/no)
- Removed: [package, reason]

## Build and Test Results

| Gate | Status |
|------|--------|
| Secret scan | [pass/fail/skipped] |
| Dependency install | [pass/fail] |
| Lockfile validation | [pass/fail/N/A] |
| Build | [pass/fail/N/A] |
| Existing tests | [pass/fail — N passed, N failed] |
| New tests | [pass/fail — N tests added] |
| Negative/failure tests | [pass/fail — N tests] |
| Git diff review | [done] |
| Documentation | [updated/N/A] |

## Security Validation

[Secret scan results, any security considerations, identity used.]

## Known Limitations

[What this implementation does not handle or handle well.]

## Outstanding Issues

[Unresolved problems or follow-up items.]

## Deviations from Approved Requirements

[Any differences between what was approved and what was implemented. "None" if no deviations.]

## Traceability

- **Commit SHA:** [SHA or "pending merge"]
- **PR:** #[number]
- **Milestone tag:** [tag or "pending merge"]

## Playbook Version

- **Playbook version followed:** [e.g., v1.0.0]
