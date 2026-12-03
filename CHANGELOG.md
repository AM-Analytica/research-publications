# Changelog

All notable changes to the AM Analytica Research Publication Framework are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] — 2026-12-03

### Added — Milestone 1: Foundation and Publication Standards

- Established repository structure with `standards/`, `templates/`, `assets/`, `workflows/`, `examples/`, and `publications/` directories.
- Created `README.md` with complete onboarding instructions for human contributors and AI agents.
- Created `AGENTS.md` with vendor-neutral AI agent onboarding instructions (9-step workflow).
- Created `registry.yaml` — machine-readable index of all standards, templates, workflows, and publication lifecycle states.
- Created `standards/publication-style.md` — visual identity, brand palette, page layout, margins, typography, headers, footers, and cover-page formatting extracted from the supplied Word template.
- Created `standards/editorial-guidelines.md` — authoritative, analytical, vendor-neutral editorial standards with evidence-backed requirements.
- Created `standards/diagram-standards.md` — minimalist, monochromatic technical illustration guidelines with VS Code Dark+ code formatting.
- Created `standards/citation-standards.md` — IEEE-inspired numbered citation format with verification requirements.
- Created `standards/code-formatting.md` — VS Code Dark+ code styling palette with multi-language support.
- Created `standards/publication-metadata.md` — YAML metadata schema with 6 lifecycle states (draft, in-review, approved, published, revised, archived).
- Preserved original Word template at `templates/white-paper.docx`.
- Created `templates/white-paper.md` — Markdown white paper template following the 11-section publication structure.
- Created `templates/publication.yaml` — blank publication metadata template.
- Created `templates/publication-review.md` — publication review checklist and template.
- Created `assets/branding/colors.yaml` — machine-readable brand palette (Impact Yellow, Charcoal, Body Text, Paper White).
- Created `assets/branding/README.md` — branding assets directory description.
- Created `workflows/research-and-drafting.md` — Research → Outline → Draft workflow with inputs, outputs, responsibilities, and acceptance criteria.
- Created `workflows/publication-review.md` — Technical Review → Citation Verification → Editorial Review → Formatting workflow.
- Created `workflows/publication-release.md` — Human Approval → Publication → Release Tagging workflow.
- Created `examples/sample-white-paper/publication.yaml` — filled sample metadata demonstrating the schema.
- Created `examples/sample-white-paper/manuscript.md` — sample white paper manuscript demonstrating all standards.
- Created `publications/README.md` — directory convention for published white papers.

### Governance

- Follows the AM Analytica AI Engineering Playbook v1.0.0 (POL-GIT-001 through POL-GIT-010, POL-DEV-001 through POL-DEV-007, POL-SEC-001 through POL-SEC-007).
- Feature branch: `feat/milestone-1-foundation`.
- Squash merge to `main` by human approver only.
- Annotated tag `v1.0.0` on merged commit.