# Development Workflows

> The key words **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT**, and **MAY** in this document are to be interpreted as described in [RFC 2119](https://www.ietf.org/rfc/rfc2119.txt).
>
> **MUST** and **MUST NOT** denote mandatory governance. **SHOULD** and **SHOULD NOT** denote recommended engineering practices. **MAY** denotes optional behavior.

---

## WF-DEV-001: Milestone Implementation Workflow

**Classification:** Mandatory

End-to-end workflow for implementing an approved milestone.

1. **Research Phase** (POL-DEV-001) — Explore approaches, read documentation, investigate feasibility. Present findings as a proposal, not implementation. Production code MUST NOT be written during research.

2. **Approval** (POL-DEV-002) — Obtain explicit human approval for the milestone, including scope and acceptance criteria. Record the approval reference.

3. **Branch Creation** (POL-GIT-001) — Inspect repository status. Ensure `main` is up to date. Create a feature branch from `main`.

4. **Implementation** (POL-DEV-003) — Implement only the approved scope. If architectural changes or new dependencies are needed, stop and request approval (POL-DEV-004). Report risks and assumptions as they arise (POL-DEV-005).

5. **Quality Gates** (STD-TST-001, WF-DEV-003) — Run all quality gates. If any gate fails, fix or report — gates MUST NOT be bypassed (POL-DEV-007).

6. **Documentation** (STD-DOC-001) — Complete the implementation report with all required sections. Include traceability references (STD-DOC-002).

7. **Commit** (POL-GIT-002) — Review staged changes. Commit with Conventional Commit format.

8. **Push** (POL-GIT-003) — Push to the feature branch.

9. **Pull Request** (POL-GIT-004) — Create a PR with the implementation report as the description. Use the PR template.

10. **STOP — Human Review and Merge** — Wait for human review. Human squash-merges the PR (POL-GIT-005). Agent MUST NOT merge.

11. **Tag** (POL-GIT-006, POL-GIT-010) — After merge, pull latest `main`. Verify the exact merged commit SHA. Create annotated tag. Push tag to `origin`.

12. **Update CHANGELOG** (WF-REL-001) — Record the milestone in CHANGELOG.md.

**Compliance:** Mandatory. Verified through the presence of each step's output (research proposal, approval record, feature branch, quality gate results, PR, merge, tag).

---

## WF-DEV-002: Feature Branch Workflow

**Classification:** Mandatory

Workflow for creating, working on, and finalizing feature branches.

1. **Inspect repository** — `git status` (ensure clean or stash changes). `git checkout main && git pull origin main` (ensure main is current).

2. **Create feature branch** — `git checkout -b feat/<milestone>-<description>`. Branch name MUST be descriptive with `feat/`, `fix/`, or `docs/` prefix.

3. **Implement changes** — Make atomic, meaningful changes. Follow all development policies (POL-DEV-001 through POL-DEV-007).

4. **Stage changes** — `git add <specific-files>`. Review with `git diff --staged`.

5. **Commit** — Use Conventional Commit format (POL-GIT-002). One logical change per commit.

6. **Push** — `git push -u origin feat/<milestone>-<description>`. Only after quality gates pass (POL-GIT-003).

7. **Create PR** — Use the PR template (`templates/pull-request.md`). Include full implementation documentation (STD-DOC-001).

8. **Wait for review** — Do not merge. Human reviews and squash-merges.

**Compliance:** Mandatory. Verified through Git history and PR records.

---

## WF-DEV-003: Quality Gate Workflow

**Classification:** Mandatory

Sequential quality gate checks that MUST pass before commit and push.

**Gate order:**

1. **Secret scan** (STD-SEC-001) — Scan changeset for secrets. If found, STOP.
2. **Dependency installation** (STD-TST-001) — Install from lockfile. If fails, STOP.
3. **Lockfile validation** (STD-TST-001) — Verify lockfile consistency. If fails, STOP.
4. **Build** (STD-TST-001) — Build the project. If fails, STOP.
5. **Existing tests** (STD-TST-001) — Run all existing tests. If any fail, STOP.
6. **New tests** (STD-TST-001) — Run tests for new functionality. If any fail, STOP.
7. **Negative/failure tests** (STD-TST-003) — Run negative and failure-path tests. If any fail, STOP.
8. **Git diff review** (STD-TST-001) — Review staged diff for completeness and correctness.
9. **Documentation check** (STD-TST-001) — Verify documentation is updated per STD-DOC-001.

**Rules:**
- If any gate fails, the agent MUST fix the issue or report the failure and STOP.
- The agent MUST NOT proceed to commit with a failed gate.
- Gates MUST NOT be skipped without explicit human approval (POL-DEV-007).
- The agent MUST report which gates passed, which failed, and which were skipped.

Live paid API tests are NOT part of the default gate sequence. They require explicit human approval (STD-TST-004) and are run separately.

**Compliance:** Mandatory. Verified through CI/CD results and the implementation report's build/test results section.