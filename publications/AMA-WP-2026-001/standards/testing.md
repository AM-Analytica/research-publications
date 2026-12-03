# Testing and Quality Standards

> The key words **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT**, and **MAY** in this document are to be interpreted as described in [RFC 2119](https://www.ietf.org/rfc/rfc2119.txt).
>
> **MUST** and **MUST NOT** denote mandatory governance. **SHOULD** and **SHOULD NOT** denote recommended engineering practices. **MAY** denotes optional behavior.

---

## STD-TST-001: Build and Quality Gates

**Classification:** Recommended

The following language-independent quality gates SHOULD be run before every commit:

1. **Reproducible dependency installation** — dependencies install cleanly from the lockfile or equivalent.
2. **Dependency lockfile validation** — the lockfile is up to date and consistent with the manifest (where applicable).
3. **Build and packaging validation** — the project builds and packages without errors (where applicable).
4. **Existing regression tests** — all existing tests pass.
5. **Automated tests for new functionality** — new code includes automated tests.
6. **Negative and failure-path tests** — tests cover error cases, not only happy paths (see STD-TST-003).
7. **Secret scanning** — no secrets are present in the changeset (see STD-SEC-001).
8. **Git diff review** — the staged diff is reviewed before committing.
9. **Documentation updates** — documentation affected by the changes is updated (see STD-DOC-001).
10. **Reporting of skipped tests and known limitations** — any skipped test or known limitation is explicitly reported, not hidden.

Technology-specific commands (e.g., `uv run pytest`, `npm test`, `cargo build`) belong in `profiles/`, not in this standard. Technology-specific preferences MUST NOT be elevated to universal mandatory policies.

**Compliance:** Behavioral. Verified through PR review and CI/CD results. Technology-specific enforcement is configured in profiles and project CI/CD.

---

## STD-TST-002: Test Integrity

**Classification:** Mandatory

Agents MUST NOT weaken, remove, or skip tests merely to make an implementation pass.

**Prohibited:**
- Deleting or commenting out failing tests.
- Changing test expectations to match broken output.
- Marking tests as `@skip`, `pytest.mark.skip`, `xtest`, or equivalent without a documented reason.
- Reducing test coverage to avoid failures.
- Making tests trivially pass (e.g., `assert True`).

**Permitted:**
- Fixing tests that are testing incorrect behavior (with explanation in the PR).
- Refactoring tests for clarity without reducing coverage.
- Adding new tests that supersede old ones (with the old tests removed and the new tests documented).

Removing or skipping a test requires explicit human approval. The reason MUST be documented in the PR description.

**Compliance:** Behavioral. Verified through PR review — test file changes are scrutinized for weakening. The diff of test files is always reviewed.

---

## STD-TST-003: Negative and Failure-Path Tests

**Classification:** Recommended

Implementation SHOULD include relevant negative and failure-path tests, not only positive cases.

Tests SHOULD cover:
- Invalid input (wrong type, empty, null, out-of-range, malformed).
- Error responses and exceptions.
- Resource exhaustion (disk full, connection timeout, rate limiting).
- Edge cases (empty collections, single element, maximum size).
- Permission denial and authorization failures.
- Concurrent access issues where applicable.

The specific set of relevant negative tests depends on the feature being implemented. If certain negative tests are not relevant, the agent SHOULD state which scenarios were considered and why they were excluded.

**Compliance:** Behavioral. Verified through PR review — the reviewer checks whether failure paths are tested.

---

## STD-TST-004: Live API Test Approval

**Classification:** Mandatory

Live paid API tests MUST NOT be executed without explicit human approval.

- Tests that call real paid APIs (e.g., OpenAI, Anthropic, cloud provider APIs) incur cost and MAY have rate limits.
- Before running any live API test, the agent MUST:
  1. State which API will be called.
  2. Estimate the number of calls and cost.
  3. Obtain explicit human approval.
- Mock-based or recorded-response tests are preferred and do not require approval.
- If a test suite includes both mocked and live tests, the live tests MUST be isolated and explicitly flagged.

Free-tier or mock API tests do not require approval but SHOULD be labeled as such.

**Compliance:** Behavioral. Verified through the implementation report — any live API test MUST reference the approval.

---

## STD-SEC-001: Secret Scanning

**Classification:** Recommended

Secret scanning SHOULD be part of the quality gate pipeline for all implementations.

- A secret scanning tool SHOULD run on the changeset before commit and in CI/CD on every PR.
- Recommended tools include: `gitleaks`, `trufflehog`, `detect-secrets`, or GitHub's built-in secret scanning.
- The specific tool and configuration belong in the project's profile or CI/CD configuration, not in this standard.

If no secret scanning tool is available, the agent MUST manually review the diff for potential secrets (API keys, tokens, passwords) before committing. Skipping both automated and manual scanning requires explicit human approval.

**Compliance:** Behavioral. The playbook recommends scanning but does not enforce it technically. Technical enforcement requires CI/CD configuration by humans.