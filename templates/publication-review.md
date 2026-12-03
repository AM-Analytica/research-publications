# Publication Review Template

> Use this template for each publication entering the review workflow. Copy to the publication subdirectory and fill in as each stage is completed.

## Publication

| Field | Value |
|---|---|
| Publication ID | `AMA-WP-YYYY-NNN` |
| Title | |
| Author(s) | |
| Version | |
| Reviewer(s) | |

## Stage 1 — Technical Review

**Reviewer:** \_\_\_\_\_\_\_\_\_

**Date:** \_\_\_\_\_\_\_\_\_

### Checklist

- [ ] Technical claims are accurate and verifiable.
- [ ] Architecture description matches the proposed design.
- [ ] Capability labels (conceptual / planned / implemented / validated) are correct.
- [ ] Code examples are syntactically valid and run as described.
- [ ] No technical errors or inconsistencies.

### Findings

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

### Outcome

- [ ] Pass — proceed to citation verification.
- [ ] Conditional pass — revisions required (listed above).
- [ ] Fail — return to author for substantial rework.

## Stage 2 — Citation Verification

**Reviewer:** \_\_\_\_\_\_\_\_\_

**Date:** \_\_\_\_\_\_\_\_\_

### Checklist

- [ ] Every in-text marker `[N]` has a corresponding reference entry.
- [ ] Every reference entry has at least one in-text citation.
- [ ] All DOIs resolve via `https://doi.org/`.
- [ ] All URLs are active and return expected content.
- [ ] No fabricated citations, authors, or DOIs.
- [ ] Each cited source supports the specific claim it is cited for.
- [ ] Reference numbering is sequential and consistent.

### Findings

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

### Outcome

- [ ] Pass — proceed to editorial review.
- [ ] Conditional pass — citation corrections required (listed above).
- [ ] Fail — return to author for substantial rework.

## Stage 3 — Editorial Review

**Reviewer:** \_\_\_\_\_\_\_\_\_

**Date:** \_\_\_\_\_\_\_\_\_

### Checklist

- [ ] Writing is authoritative, analytical, and practical.
- [ ] Language is vendor-neutral (no vendor favoritism).
- [ ] Facts, hypotheses, and recommendations are clearly separated.
- [ ] No fabricated content of any kind.
- [ ] Capabilities are explicitly labeled (conceptual / planned / implemented / validated).
- [ ] Limitations section discloses assumptions, constraints, and unresolved questions.
- [ ] Terminology and abbreviations are consistent throughout.
- [ ] Visual identity, typography, and layout match `standards/publication-style.md`.
- [ ] Diagrams follow `standards/diagram-standards.md`.
- [ ] Code blocks follow `standards/code-formatting.md`.
- [ ] Citations follow `standards/citation-standards.md`.

### Findings

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

### Outcome

- [ ] Pass — proceed to formatting.
- [ ] Conditional pass — editorial revisions required (listed above).
- [ ] Fail — return to author for substantial rework.

## Stage 4 — Formatting

**Reviewer:** \_\_\_\_\_\_\_\_\_

**Date:** \_\_\_\_\_\_\_\_\_

### Checklist

- [ ] Word/Markdown template applied correctly.
- [ ] Page margins, header, and footer match the template.
- [ ] Typography matches `standards/publication-style.md`.
- [ ] Code blocks are selectable text (not images).
- [ ] Figures are SVG or vector (not rasterized for line diagrams).
- [ ] Metadata file (`publication.yaml`) is complete and valid.

### Outcome

- [ ] Pass — ready for human approval.
- [ ] Revisions required (listed above).

## Human Approval

**Approver:** \_\_\_\_\_\_\_\_\_ (human, not AI agent)

**Date:** \_\_\_\_\_\_\_\_\_

- [ ] Approved for publication.
- [ ] Revisions required before approval.

### Comments

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

> An AI agent must not complete this section. Only a human may approve a publication for release.