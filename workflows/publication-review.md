# Publication Review Workflow

> Stage 2 of the publication lifecycle: Technical Review → Citation Verification → Editorial Review → Formatting.

## Overview

```
Technical Review → Citation Verification → Editorial Review → Formatting
```

This workflow ensures a draft manuscript meets all quality, accuracy, and standards requirements before human approval.

## Stage 2A — Technical Review

**Input:** Draft manuscript (`status: in-review`), `publication.yaml`.

**Output:** Technical review report with pass/fail/conditional-pass outcome.

**Responsibilities:**
- Verify technical accuracy of all claims, benchmarks, and results.
- Verify architecture description matches the proposed design.
- Verify capability labels (conceptual / planned / implemented / validated) are correct.
- Verify code examples are syntactically valid.
- Identify technical errors or inconsistencies.

**Acceptance Criteria:**
- No unverified technical claims remain.
- All code examples are syntactically valid.
- Capability labels are accurate.
- Technical review report is completed using `templates/publication-review.md`.
- Outcome: pass, conditional pass (with listed revisions), or fail (return to author).

## Stage 2B — Citation Verification

**Input:** Draft manuscript, technical review report.

**Output:** Citation verification report with pass/fail outcome.

**Responsibilities:**
- Verify every in-text marker `[N]` has a corresponding reference entry.
- Verify every reference entry has at least one in-text citation.
- Verify all DOIs resolve via `https://doi.org/`.
- Verify all URLs are active.
- Verify no fabricated citations, authors, or DOIs.
- Verify each cited source supports the specific claim it is cited for.
- Verify reference numbering is sequential and consistent.

**Acceptance Criteria:**
- All citations resolve and are verified.
- No fabricated or unverifiable citations remain.
- Citation verification report is completed using `templates/publication-review.md`.
- Outcome: pass, conditional pass (with corrections), or fail (return to author).

## Stage 2C — Editorial Review

**Input:** Draft manuscript, technical review report, citation verification report.

**Output:** Editorial review report with pass/fail outcome.

**Responsibilities:**
- Review writing against `standards/editorial-guidelines.md` (9 requirements):
  1. Authoritative, analytical, practical.
  2. Vendor-neutral language.
  3. Evidence-backed claims.
  4. Clear separation of facts, hypotheses, recommendations.
  5. No fabricated content.
  6. Explicit capability identification.
  7. Limitations disclosed.
  8. Consistent terminology and abbreviations.
  9. Human review gate.
- Review visual identity compliance with `standards/publication-style.md`.
- Review diagram compliance with `standards/diagram-standards.md`.
- Review code formatting compliance with `standards/code-formatting.md`.

**Acceptance Criteria:**
- All 9 editorial requirements are satisfied.
- Visual identity, diagrams, and code formatting meet standards.
- Editorial review report is completed using `templates/publication-review.md`.
- Outcome: pass, conditional pass (with revisions), or fail (return to author).

## Stage 2D — Formatting

**Input:** Draft manuscript, all review reports.

**Output:** Final-formatted manuscript ready for human approval.

**Responsibilities:**
- Apply the Word or Markdown template correctly.
- Verify page margins, header, and footer match the template.
- Verify typography matches `standards/publication-style.md`.
- Verify code blocks are selectable text (not images).
- Verify figures are SVG or vector format.
- Verify `publication.yaml` is complete and valid.

**Acceptance Criteria:**
- The formatted manuscript is visually consistent with the template.
- All formatting checks pass.
- The manuscript is ready for human approval.
- Proceed to `workflows/publication-release.md`.

## Human Approval Gate

After all four review stages pass, the manuscript is submitted for human approval:

1. Create or update a pull request with the completed manuscript.
2. A human reviewer reviews the PR, verifies the review reports, and approves or requests changes.
3. **Only a human may approve the publication.** An AI agent must not set the status to `approved` or merge the PR (POL-GIT-004, POL-GIT-005).