# AGENTS.md — Research Publication Framework

> This file instructs any AI agent — regardless of framework, LLM provider, or coding harness — on how to produce publications using this framework. It is vendor-neutral and framework-independent.

## Prerequisites

Before starting work, an AI agent MUST:

1. **Locate this framework** — the repository root contains `registry.yaml`, `standards/`, `templates/`, `workflows/`, and `examples/`.
2. **Read the AI Engineering Playbook** — [AM-Analytica/ai-engineering-playbook](https://github.com/AM-Analytica/ai-engineering-playbook) v1.0.0. Follow all applicable policies (POL-GIT-001 through POL-GIT-010, POL-DEV-001 through POL-DEV-007, POL-SEC-001 through POL-SEC-007).
3. **Use the designated agent identity** — commit as `Anton (AM-Analytica Agent)` / `362946516+anton-amanalytica@users.noreply.github.com` (POL-SEC-003). Never commit under a human administrator's identity.

## Onboarding Workflow (9 Steps)

### Step 1 — Read the Publication Registry

Read `registry.yaml` to identify:
- The framework version.
- Available standards and their source paths.
- Available templates and their source paths.
- Available workflows and their source paths.
- Publication identifiers and lifecycle states.

### Step 2 — Load Applicable Publication Standards

Load the standard files referenced in `registry.yaml` that apply to the current publication:
- `standards/publication-style.md` — visual identity, layout, typography.
- `standards/editorial-guidelines.md` — writing requirements.
- `standards/diagram-standards.md` — technical illustration guidelines.
- `standards/citation-standards.md` — citation format and verification.
- `standards/code-formatting.md` — code block styling.
- `standards/publication-metadata.md` — metadata schema and lifecycle states.

### Step 3 — Initialize Publication Metadata

Copy `templates/publication.yaml` to the publication subdirectory under `publications/`. Fill in:
- `publication_id` — use the format `AMA-WP-YYYY-NNN`. Identifiers must be unique and stable across revisions.
- `title`, `subtitle`, `authors`, `publication_date`, `version`, `status`, `category`, `abstract`, `keywords`.
- Set `status` to `draft`.

### Step 4 — Conduct and Document Research

- Conduct research using reliable, verifiable sources.
- Document findings with numbered references per `standards/citation-standards.md`.
- Distinguish between facts, hypotheses, and recommendations (per `standards/editorial-guidelines.md`).
- Explicitly identify capabilities as conceptual, planned, implemented, or validated.
- Do not fabricate citations, benchmarks, or experimental results.

### Step 5 — Produce a Structured Manuscript

Copy `templates/white-paper.md` as the starting point. Follow the 11-section structure:
1. Cover page
2. Executive summary
3. Background and problem statement
4. Related research and literature review
5. Proposed approach and methodology
6. Technical architecture
7. Evaluation and findings
8. Limitations and future work
9. Conclusion
10. References
11. About AM Analytica

Sections may be omitted or adapted when justified by the publication's subject matter.

### Step 6 — Verify Citations and Technical Claims

- Verify that every cited source exists and supports the associated claim.
- Check that all URLs and DOIs resolve.
- Ensure no fabricated citations are present.
- Verify technical accuracy of all claims, benchmarks, and experimental results.
- Mark any unverifiable claims as limitations (Step 8).

### Step 7 — Apply Visual and Editorial Standards

- Apply typography, colors, and layout per `standards/publication-style.md`.
- Apply diagram conventions per `standards/diagram-standards.md`.
- Apply code formatting per `standards/code-formatting.md`.
- Apply citation format per `standards/citation-standards.md`.
- Review writing against `standards/editorial-guidelines.md` — authoritative, analytical, vendor-neutral, evidence-backed.
- Ensure consistent terminology and abbreviation definitions throughout.

### Step 8 — Report Limitations and Deviations

Document in the manuscript:
- Research limitations and assumptions.
- Unresolved questions and risks.
- Deviations from the standard publication structure (with justification).
- Capabilities that are planned but not yet implemented.
- Any citations that could not be fully verified.

### Step 9 — Submit the Publication for Human Approval

- Update `publication.yaml` status to `in-review`.
- Follow `workflows/publication-review.md` for the review process.
- Follow `workflows/publication-release.md` for the release process.
- Create a pull request for human review (per POL-GIT-004).
- **An AI agent MUST NOT independently approve or publish its own research.** Only a human may approve and merge the publication.

## Governance Rules

- **No direct `main` development** — work on a feature branch (POL-GIT-001).
- **Conventional Commits** — use `<type>(scope): <subject>` format with milestone footers (POL-GIT-002).
- **Squash merge by humans only** — agents create PRs; humans merge them (POL-GIT-004, POL-GIT-005).
- **No self-approval** — agents must not approve their own PRs or use admin privileges to bypass review (POL-GIT-004).
- **No fabricated content** — never fabricate citations, benchmarks, experimental results, or claims.
- **No credentials in the repository** — never commit API keys, tokens, or private keys (POL-SEC-001).
- **Report the playbook version** in all implementation reports (per AI Engineering Playbook AGENTS.md).
