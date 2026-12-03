# Milestone Completion Report Template

> Complete this report after implementation, before or at PR creation.
> Every section is required per STD-DOC-001. Mark "N/A" with explanation if not applicable.

---

# Milestone [ID] Completion Report

## Milestone Details

- **Milestone ID:** [e.g., 1.0.0]
- **Title:** [milestone title]
- **Approval reference:** [approval record]
- **Date:** [YYYY-MM-DD]

## 1. Objective and Approved Scope

[What the milestone was supposed to accomplish and the boundaries of the approved scope.]

## 2. Implementation Summary

[Concise description of what was actually implemented.]

## 3. Architectural Decisions and Rationale

[Significant design choices, new dependencies, structural changes, and why they were made. Reference any ADRs.]

## 4. Files and Dependencies Changed

**Files added:**
- `path/to/file` — [purpose]

**Files modified:**
- `path/to/file` — [what changed]

**Files removed:**
- `path/to/file` — [reason]

**Dependencies added:** [package, version, reason]
**Dependencies removed:** [package, reason]

## 5. Build and Test Results

| Gate | Status | Details |
|------|--------|---------|
| Secret scan | | |
| Dependency install | | |
| Lockfile validation | | |
| Build | | |
| Existing tests | | N passed, N failed |
| New tests | | N tests added |
| Negative/failure tests | | N tests |
| Git diff review | | |
| Documentation | | |

**Skipped tests:** [list any skipped tests with reasons]
**Known limitations in tests:** [list any]

## 6. Security Validation

- Secret scan result: [pass/fail]
- Security considerations: [any]
- Agent identity used: [identity]
- Credentials accessed: [none / list with justification]

## 7. Known Limitations

[What the implementation does not handle or handle well.]

## 8. Outstanding Issues

[Unresolved problems or follow-up items.]

## 9. Deviations from Approved Requirements

[Any differences between what was approved and what was implemented. "None" if no deviations.]

## 10. Traceability

- **Commit SHA:** [SHA or "pending merge"]
- **Pull request:** #[number or "pending"]
- **Milestone tag:** [tag or "pending merge"]

## Playbook Compliance

- **Playbook version followed:** [e.g., v1.0.0]
- **Conflicts detected:** [none / list]
- **Exceptions granted:** [none / list with approval references]
