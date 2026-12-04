# Editorial Guidelines

> Standards for the tone, quality, integrity, and review of written content in AM Analytica publications.

## Core Principles

### 1. Authoritative, Analytical, and Practical

Writing must be authoritative — demonstrating expertise through precision and depth. It must be analytical — examining evidence systematically rather than asserting conclusions. It must be practical — providing actionable guidance the reader can apply.

- State conclusions with appropriate confidence, backed by evidence.
- Analyze trade-offs, limitations, and alternatives rather than advocating a single approach without justification.
- Provide sufficient detail for a practitioner to evaluate, replicate, or apply the findings.

### 2. Vendor-Neutral Technical Language

Do not assume or favor any particular vendor, product, platform, or service unless the publication's subject matter is specifically about that vendor.

- Use generic terms ("cloud provider" not "AWS", "container runtime" not "Docker") unless comparing specific products.
- When mentioning specific products, identify them as examples, not recommendations.
- Avoid vendor-specific terminology when a standard term exists.

### 3. Evidence-Backed Research Claims

Every factual claim, benchmark, or result must be supported by evidence:

- Cite the source using the citation standard (`standards/citation-standards.md`).
- Distinguish between peer-reviewed research, industry reports, vendor documentation, and personal observation.
- State the context and conditions under which evidence was obtained.

### 4. Separation of Facts, Hypotheses, and Recommendations

Clearly distinguish between:

- **Facts** — verifiable, evidence-backed statements. Label explicitly when the distinction matters: "The evidence shows...".
- **Hypotheses** — proposed explanations or predictions not yet fully validated. Label: "We hypothesize..." or "This suggests...".
- **Recommendations** — actionable guidance based on judgment. Label: "We recommend..." or "Organizations should consider...".

Do not present a hypothesis as a fact or a recommendation as a finding.

### 5. No Fabricated Citations, Benchmarks, or Results

- Never invent citations, authors, publications, or DOIs.
- Never fabricate benchmark results, performance numbers, or experimental outcomes.
- Never present estimated or approximate values as measured results without explicit labeling.
- If a claim cannot be sourced, label it as an observation or hypothesis, not a fact.

### 6. Explicit Capability Identification

Every capability described in a publication must be explicitly identified as one of:

- **Conceptual** — a proposed idea, not yet designed in detail.
- **Planned** — designed but not yet implemented.
- **Implemented** — built but not yet validated or tested in production.
- **Validated** — built, tested, and verified to meet specified criteria.

Diagrams must not imply that planned capabilities have already been implemented (see `standards/diagram-standards.md`).

### 7. Disclosure of Research Limitations

Every publication must include a Limitations section that discloses:

- Assumptions made during research or analysis.
- Constraints on the scope or applicability of findings.
- Unresolved questions or open problems.
- Conditions under which the findings may not hold.

### 8. Consistent Terminology and Abbreviations

- Define every abbreviation at first use: "Continuous Integration (CI)".
- Maintain a consistent term for each concept throughout the publication.
- Use the same form in text, diagrams, tables, and code comments.
- If a glossary is needed, include it as an appendix.

### 9. Human Review Before Publication

- No publication may be approved or published by an AI agent acting alone.
- A human reviewer must verify the content, claims, and citations before approval.
- The review process is defined in `.agents/skills/validate-publication/SKILL.md`.
- The approval and release process is governed by Git governance policies (POL-GIT-004, POL-GIT-005, POL-GIT-006) — human approval, squash merge, and annotated milestone tagging.
- An AI agent must not set the publication status to `approved` or `published` — only `draft` or `in-review`.