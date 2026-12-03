# Documentation and Traceability Standards

> The key words **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT**, and **MAY** in this document are to be interpreted as described in [RFC 2119](https://www.ietf.org/rfc/rfc2119.txt).
>
> **MUST** and **MUST NOT** denote mandatory governance. **SHOULD** and **SHOULD NOT** denote recommended engineering practices. **MAY** denotes optional behavior.

---

## STD-DOC-001: Implementation Documentation

**Classification:** Mandatory

Every implementation MUST include the following documentation, provided in the PR description and the milestone report (see `templates/milestone-report.md`):

1. **Objective and approved scope** — what the implementation was supposed to accomplish.
2. **Implementation summary** — what was actually done, concisely.
3. **Architectural decisions and rationale** — significant design choices and why they were made.
4. **Files and dependencies changed** — a list of changed files and any new/removed dependencies.
5. **Build and test results** — pass/fail status of all quality gates and tests.
6. **Security validation results** — secret scan results, any security considerations.
7. **Known limitations** — what the implementation does not handle or handle well.
8. **Outstanding issues** — unresolved problems or follow-up items.
9. **Deviations from approved requirements** — any differences between what was approved and what was implemented.
10. **Commit SHA, pull request reference, and milestone tag** — traceability references (see STD-DOC-002).

If a section genuinely does not apply, it MUST be present and marked "N/A" with a brief explanation. Sections MUST NOT be omitted.

**Compliance:** Behavioral. Verified through PR review — the PR description MUST contain all 10 sections.

---

## STD-DOC-002: Traceability

**Classification:** Mandatory

Every implementation MUST reference its commit SHA, pull request number, and milestone tag (where applicable).

- **Commit SHA** — the full SHA of the commit (or squashed commit after merge).
- **Pull request reference** — the PR number on GitHub (e.g., `#42`).
- **Milestone tag** — the annotated Git tag (e.g., `v1.0.0`) created after the PR is merged.

These references MUST appear in:
- The implementation report (milestone-report.md).
- CHANGELOG.md entries.
- Any documentation that references the implementation.

If a tag has not yet been created (PR not yet merged), the report MUST state "pending merge" for the tag field.

**Compliance:** Behavioral. Verified through the presence of traceability references in milestone reports and CHANGELOG.md.