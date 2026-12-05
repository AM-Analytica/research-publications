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

## [1.0.1] — 2026-12-03

### Fixed — Audit Feedback (M1)

- Removed orphan duplicate file `templates/white-paper-v1.docx` (byte-identical to `templates/white-paper.docx`).
- Fixed fabricated citation [1] in sample manuscript: removed false "S. MacDonald et al." author attribution for the IEEE Editorial Style Manual. Merged duplicate references [1] and [3] into a single correct entry; renumbered remaining references.
- Fixed `registry.yaml` STD-PUB-003 description: diagram standards use Impact Yellow accents, not "VS Code Dark+ accent colors" (which is the code formatting standard STD-PUB-005).
- Corrected capability labels in sample manuscript from "validated" to "implemented" — the framework is built but not yet human-reviewed or approved per the publication lifecycle.
- Added `LICENSE` file for explicit proprietary copyright notice.

### Audit Notes (Not Addressed in This PR)

- The `ai-engineering-playbook` repository (referenced in AGENTS.md, README.md, registry.yaml) returns 404 — it is either private or does not exist yet. Action required: make the repo public or inline the governance policies.
- The `v1.0.0` annotated Git tag was not created after the M1 merge. Action required: a human should create `git tag -a v1.0.0 3f5a79c -m "Milestone 1.0.0: Foundation and Publication Standards"` and push it.

## [1.1.0] — 2026-12-03

### Added — White Paper Production Guide

- Created `WHITEPAPER-PRODUCTION-GUIDE.md` — vendor-neutral, end-to-end procedure for producing a white paper using this framework. Designed for any AI agent (Hermes, ChatGPT, Claude, etc.) or human contributor. Includes inline reference material (brand palette, typography, citation format, governance rules, pitfalls, verification checklist) so an agent can produce a compliant white paper without reading every standards file first.
- Updated `README.md` with a "Produce a White Paper" section linking to the guide, and added the guide to the AI agent onboarding steps.
- Updated `registry.yaml` with a `guides` section indexing the new guide (GDE-PUB-001).

## [1.2.0] — 2026-12-03

### Added — Output Requirements and Publication Index

- Added "Required Outputs Per Publication" section to `WHITEPAPER-PRODUCTION-GUIDE.md` — every published white paper MUST produce `manuscript.md` (Markdown source), `white-paper.docx` (Word output from template), and `white-paper.pdf` (PDF matching Word design).
- Added Word document design requirements to the production guide — page layout, margins, typography, colors, header, footer, cover page, and code block styling per `standards/publication-style.md`.
- Added steps 8-9 to Phase 1 (generate Word and PDF), updated Phase 2 formatting review to verify Word/PDF design compliance, updated Phase 3 to include output files in commits.
- Updated verification checklist with Word/PDF checks and publication index row.
- Updated `publications/README.md` — transformed into a publication index with a table mapping white paper titles to subdirectory links, status, and version. Added expected output files (`.docx`, `.pdf`) to the directory convention.
- Updated `README.md` repo structure tree to show expected per-publication output files (manuscript.md, white-paper.docx, white-paper.pdf).
- Updated "Produce a White Paper" summary in README to include "Generate Word and PDF outputs" as step 4.

## [1.3.0] — 2026-12-04

### Added — Versioned Templates and PDF Template

- Created `templates/white-paper-v1.docx` — versioned Word template (copy of the original `white-paper.docx`).
- Created `templates/white-paper-v1.pdf` — versioned PDF template rendered to match all design guidelines in `standards/publication-style.md` (US Letter, margins, Arial typography, Charcoal/Body Text/Caption Grey colors, blank header, footer with page number, cover page, VS Code Dark+ code blocks). 11 pages.
- Updated `registry.yaml` with versioned template entries (TPL-WP-001, TPL-WP-001-PDF, TPL-WP-001-SRC).

### Changed — Explicit Design Guideline Requirements

- Updated `WHITEPAPER-PRODUCTION-GUIDE.md` "Required Outputs" section to explicitly state that Word and PDF outputs MUST follow ALL design guidelines — not just text and section structure, but full visual design (page layout, margins, typography, colors, header, footer, cover page, code block styling).
- Added "Design Guidelines (Must Follow — Not Optional)" subsection with complete inline specification.
- Updated Phase 1 steps 3, 8-9 to reference versioned templates and explicitly require design guideline compliance.
- Updated `publications/README.md` creation instructions to use versioned templates and explicitly require design guideline compliance.
- Updated `README.md` repo structure tree and onboarding to reference versioned templates.
- Updated quick reference table with versioned template copy commands.

## [1.4.0] — 2026-12-04

### Changed — Section-by-Section Iterative Workflow

Replaced the monolithic "write all 11 sections in one go" approach with an iterative, human-in-the-loop section-by-section workflow:

- **Phase 1 (Setup):** Clone, branch, copy templates, fill metadata (rough). No writing yet.
- **Phase 2 (Section-by-Section Drafting):** For each section in a specified writing order:
  - **Step A — Propose:** Agent drafts the section and presents it for review
  - **Step B — Human Review:** Human approves, requests revisions, or rejects and redirects
  - **Step C — Ripple Check:** Agent checks whether the new content requires changes to any previously approved section; if so, proposes those changes for human approval
  - **Step D — Commit:** Section committed individually with conventional commit format
- **Phase 3 (Generate Outputs and Self-Review):** After all sections are approved, run the 4-stage review and generate Word/PDF outputs
- **Phase 4 (Submit):** Open PR for human approval

**Section writing order:** 02 → 03 → 04 → 05 → 06 → 07 → 09 → 01 → 08 → About. The executive summary (01) and conclusion (08) are written last because they depend on all body sections.

This approach conserves tokens, catches direction issues early before they compound, and ensures each section builds on approved prior content with a ripple-check mechanism to prevent drift.

## [2.0.0] — 2026-12-04

### Added — Agentic Repository Enablement (Milestone 2)

Refactored the repository for native AI agent consumption using two open standards: [AGENTS.md](https://agents.md/) and [Agent Skills](https://agentskills.io/).

- **Rewrote `AGENTS.md`** to follow the agents.md open format: repository purpose, structure, skill discovery table, global publication rules, research and citation requirements, branding and formatting requirements, expected deliverables, security and integrity requirements, Git governance. Delegates task-specific execution to Agent Skills.
- **Created `.agents/skills/generate-whitepaper/SKILL.md`** — specification-compliant Agent Skill for end-to-end white paper generation. Contains the 4-phase section-by-section iterative workflow, ripple check, verification checklist, and error handling. Content moved from the former `WHITEPAPER-PRODUCTION-GUIDE.md`.
- **Created `.agents/skills/validate-citations/SKILL.md`** — independently reusable skill for citation verification in an existing manuscript.
- **Created `.agents/skills/build-publication/SKILL.md`** — independently reusable skill for generating Word (.docx) and PDF (.pdf) outputs from a completed manuscript, following the design template.
- **Created `.agents/skills/validate-publication/SKILL.md`** — independently reusable skill for running the 4-stage review (technical, citation, editorial, formatting) on a draft manuscript.
- **Added "Using This Repository with AI Agents" section to `README.md`** — explains AGENTS.md, Agent Skills, skill discovery and activation, prerequisites, inputs/outputs, validation, and includes a ready-to-use example prompt and a customizable prompt template.
- **Updated `registry.yaml`** with `skills` section indexing all 4 skills (SKL-WP-001 through SKL-WP-004) and updated `guides` section to reference AGENTS.md.

### Changed

- **Deleted `WHITEPAPER-PRODUCTION-GUIDE.md`** — content moved to `.agents/skills/generate-whitepaper/SKILL.md`. The production guide is now a skill, not a standalone file.
- **Updated `README.md`** repository structure tree, onboarding sections, and all references to point to the new `.agents/skills/` structure instead of the deleted production guide.
- **Updated `AGENT-PROMPT.md`** to reference `AGENTS.md` and the `generate-whitepaper` skill.

### Standards Compliance

- AGENTS.md follows the [agents.md](https://agents.md/) open format.
- All 4 SKILL.md files follow the [Agent Skills specification](https://agentskills.io/specification): valid YAML frontmatter with required `name` and `description` fields, `name` matches directory name, lowercase with hyphens, no consecutive hyphens.
- All skills are under 500 lines.
- All referenced file paths resolve correctly.
- Progressive disclosure: SKILL.md files reference standards/templates rather than inlining them.

## [2.1.0] — 2026-12-04

### Changed — Remove workflows/ duplication

Deleted the `workflows/` directory entirely. The Agent Skills in
`.agents/skills/` are now the single source of truth for all
agent-executable publication procedures. The three workflow files
were Milestone 1 legacy that duplicated content already in the skills:

- `workflows/research-and-drafting.md` → superseded by
  `.agents/skills/generate-whitepaper/SKILL.md`
- `workflows/publication-review.md` → superseded by
  `.agents/skills/validate-publication/SKILL.md`
- `workflows/publication-release.md` → human-only process (approve,
  merge, tag) now documented inline in `AGENTS.md` Git governance
  section and `standards/publication-metadata.md` lifecycle rules.

### Updated references

All files that referenced `workflows/` paths were updated to point
to the corresponding Agent Skill or governance section:

- `registry.yaml` — removed `workflows` section entirely
- `AGENTS.md` — removed `workflows/` from structure tree, updated
  delegation section
- `README.md` — removed `workflows/` from structure tree, updated
  onboarding and publication workflow sections
- `publications/README.md` — updated creation steps to reference skills
- `standards/publication-metadata.md` — updated lifecycle transition
  references
- `standards/editorial-guidelines.md` — updated review/release references
- `.agents/skills/validate-publication/SKILL.md` — removed workflow
  file references, made self-authoritative
- `.agents/skills/generate-whitepaper/SKILL.md` — removed workflow
  references from repo layout and self-review step
- `examples/sample-white-paper/manuscript.md` — updated evaluation
  references

## [2.2.0] — 2026-12-04

### Added — Publication Request Template and Meta-Prompt

Two-layer prompt system: the publication request defines *what* to produce;
the repository governance defines *how* to produce it.

- **Created `.agents/skills/generate-whitepaper/references/PUBLICATION-REQUEST-TEMPLATE.md`** — a fillable template with 9 sections (Repository and Skill Activation, Publication Inputs, Central Thesis, Content Requirements, Research Requirements, Visual Requirements, Source Material, Additional Requirements, Execution Workflow). The content section structure refines the repository's 11-section template rather than replacing it. Includes publication metadata fields (ID, category, keywords, version) and human reviewer field.
- **Created `.agents/skills/generate-whitepaper/references/META-PROMPT.md`** — a meta-prompt for ChatGPT/Claude that takes a topic and notes, and generates a completed publication request template. The output is then given to an executing agent.
- **Created `.agents/skills/generate-whitepaper/references/WORKFLOW-DIAGRAM.md`** — a text flow diagram showing the end-to-end process from user topic to published white paper, explicitly showing all review cycles (section review, ripple check, 4-stage self-review, human approval gate). Includes a quick-reference table of all review cycles and a governance gates summary.
- **Created `.agents/skills/generate-whitepaper/references/workflow-diagram.svg`** — an SVG version of the workflow diagram following the repository's diagram standards (Impact Yellow `#F2D64B` accents, Charcoal `#161616` labels and borders, Caption Grey `#595959` for secondary text).
- **Updated `generate-whitepaper/SKILL.md`** — added "Publication Request Templates" section explaining the two-layer system and referencing all reference files including the workflow diagram.
- **Updated `AGENTS.md`** — skill table updated to mention the references including the workflow diagram.
- **Updated `README.md`** — "Customizable Prompt Template" section rewritten to explain the two-layer system, link to the workflow diagram SVG, and provide quick-start prompts for both direct execution and meta-prompt-based design.
- **Updated `registry.yaml`** — added `references` to the generate-whitepaper skill entry, including the SVG file.