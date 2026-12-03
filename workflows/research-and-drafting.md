# Research and Drafting Workflow

> Stage 1 of the publication lifecycle: Research → Outline → Draft.

## Overview

```
Research → Outline → Draft
```

This workflow produces a structured manuscript draft ready for technical review.

## Stage 1A — Research

**Input:** Publication topic or research question.

**Output:** Research notes, initial bibliography, key findings summary.

**Responsibilities:**
- Conduct literature search using reliable sources.
- Identify and document key references per `standards/citation-standards.md`.
- Document findings with source attribution.
- Identify the research gap or contribution.
- Label capabilities as conceptual, planned, implemented, or validated.

**Acceptance Criteria:**
- Research notes are organized by publication section.
- Every factual claim has a source citation or is labeled as the author's analysis.
- The research gap is clearly stated.
- No fabricated citations or results.

## Stage 1B — Outline

**Input:** Research notes, initial bibliography.

**Output:** Section-by-section outline of the publication.

**Responsibilities:**
- Create a structured outline following the 11-section publication structure (`standards/publication-style.md`).
- Identify which sections are needed and which may be omitted (with justification).
- Plan diagrams: list each figure with a description and intended content.
- Plan code examples: list each listing with a description and language.
- Plan tables: list each table with a description and columns.

**Acceptance Criteria:**
- The outline covers all relevant sections from the 11-section structure.
- Omitted sections are listed with justification.
- Each planned figure, listing, and table has a description.
- The outline is reviewed and approved before drafting begins.

## Stage 1C — Draft

**Input:** Approved outline, research notes, bibliography.

**Output:** Complete manuscript draft in Markdown.

**Responsibilities:**
- Write each section following `standards/editorial-guidelines.md`.
- Use the Markdown template (`templates/white-paper.md`) as the starting point.
- Insert placeholder content for figures, listings, and tables.
- Apply citation format per `standards/citation-standards.md`.
- Apply code formatting per `standards/code-formatting.md`.
- Include a Limitations section per `standards/editorial-guidelines.md` §7.
- Set `publication.yaml` status to `draft`.

**Acceptance Criteria:**
- All planned sections are present with substantive content.
- All in-text citations have corresponding reference entries.
- All figures, listings, and tables are numbered and captioned.
- The manuscript follows the editorial guidelines (authoritative, vendor-neutral, evidence-backed).
- Capabilities are explicitly labeled.
- The Limitations section discloses assumptions and constraints.
- The draft is ready for technical review (`workflows/publication-review.md`).

## Handoff

When the draft is complete:
1. Update `publication.yaml` status to `in-review`.
2. Create a pull request for human review (per POL-GIT-004).
3. Proceed to the publication review workflow (`workflows/publication-review.md`).