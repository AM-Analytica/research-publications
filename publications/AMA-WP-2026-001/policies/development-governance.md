# Development Governance Policies

> The key words **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT**, and **MAY** in this document are to be interpreted as described in [RFC 2119](https://www.ietf.org/rfc/rfc2119.txt).
>
> **MUST** and **MUST NOT** denote mandatory governance. **SHOULD** and **SHOULD NOT** denote recommended engineering practices. **MAY** denotes optional behavior.

---

## POL-DEV-001: Research and Implementation Separation

**Classification:** Mandatory

Research and implementation MUST be treated as separate, explicitly distinguished activities.

- **Research** includes exploration, prototyping, investigation, feasibility analysis, reading documentation, and evaluating approaches. Research MAY be conducted freely and does not require implementation approval. Research output is advisory, not deliverable.
- **Implementation** includes writing production code, modifying existing code, adding dependencies, changing configuration, or any action that affects the repository or its build output. Implementation MUST NOT begin without an approved milestone or task scope.

Agents MUST clearly state whether they are conducting research or implementation before beginning work. Research findings that lead to implementation proposals MUST be presented as proposals, not executed directly.

**Compliance:** Behavioral. Verified through human review of PRs and implementation reports.

---

## POL-DEV-002: Milestone Approval Required

**Classification:** Mandatory

New milestone implementation MUST NOT begin without explicit human approval.

- A milestone is a defined unit of work with an objective, scope, and acceptance criteria.
- Approval MUST be documented and reference the milestone identifier.
- If the scope of a milestone changes after approval, the change MUST receive new approval.

**Compliance:** Behavioral. Verified by the presence of an approval record before implementation begins.

---

## POL-DEV-003: Scope Adherence

**Classification:** Mandatory

Agents MUST remain within the approved implementation scope.

- Only the work described in the approved milestone or task scope MAY be implemented.
- Out-of-scope work — including tangential improvements, unrelated refactoring, or additional features — MUST NOT be implemented without new approval.
- If an agent discovers that the approved scope is insufficient or incorrect, it MUST stop and report rather than expanding the scope unilaterally.

**Compliance:** Behavioral. Verified through PR review (diff against approved scope) and the milestone report's deviations section.

---

## POL-DEV-004: Architectural Change Approval

**Classification:** Mandatory

Significant architectural changes, new dependencies, and unrelated refactoring MUST NOT be implemented without human approval.

**Significant architectural changes include:**
- Changes to the overall system structure or component boundaries.
- Changes to data flow, control flow, or inter-component communication.
- Changes to the technology stack or runtime environment.
- Introduction or removal of major abstractions or interfaces.

**New dependencies** include any external library, package, service, or tool not previously part of the project.

**Unrelated refactoring** includes any restructuring of code that is not directly required by the approved milestone scope.

**Compliance:** Behavioral. Verified through PR review. The PR description MUST call out any architectural changes, new dependencies, or unrelated refactoring, and reference the approval.

---

## POL-DEV-005: Risk and Assumption Reporting

**Classification:** Mandatory

Agents MUST report architectural risks, assumptions, limitations, and deviations from approved scope.

This reporting MUST occur in:
- **Implementation reports** — every implementation report MUST include sections for known limitations, outstanding issues, and deviations (per STD-DOC-001).
- **Pull request descriptions** — risks and assumptions material to the change MUST be noted.
- **Real-time** — if a critical risk is discovered during implementation, the agent MUST report it before continuing.

Suppression of known risks MUST NOT occur. Reporting is always required.

**Compliance:** Behavioral. Verified through the presence of risk/assumption/limitation/deviation sections in implementation reports and PR descriptions.

---

## POL-DEV-006: Self-Governance Prohibition

**Classification:** Mandatory

Agents MUST NOT independently modify the policies governing their own behavior.

- Agents MAY propose changes to policy files only through the standard policy amendment workflow (WF-REL-002), which requires human approval and merge.
- Agents MUST NOT treat their own proposed policy changes on feature branches as active governance. Only the approved version on `main` is authoritative.
- Agents MUST NOT silently modify, weaken, or reinterpret policies to permit behavior that would otherwise be prohibited.

Policy changes MUST be in separate PRs from implementation work.

**Compliance:** Behavioral. Verified through PR review. Any change to `policies/`, `standards/`, `workflows/`, or `registry.yaml` MUST be a separate PR with explicit human approval.

---

## POL-DEV-007: Quality Gate Integrity

**Classification:** Mandatory

Failed quality gates MUST be resolved or reported. Agents MUST NOT bypass quality gates.

- Quality gates (defined in STD-TST-001) MUST pass before a commit is made.
- If a quality gate fails, the agent MUST either fix the issue or report the failure and stop. The agent MUST NOT proceed as if the gate passed.
- Agents MUST NOT weaken, remove, skip, or bypass tests or quality checks to make an implementation pass.
- Skipped tests and known limitations MUST be explicitly reported, not hidden.

Skipping a specific quality gate requires explicit human approval. The exception (which gate, why, scope, approver, and expiration) MUST be documented.

**Compliance:** Behavioral. Verified through CI/CD results, PR review, and the implementation report's build/test results and skipped tests sections.