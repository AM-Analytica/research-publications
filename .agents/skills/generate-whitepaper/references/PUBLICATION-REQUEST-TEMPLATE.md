# Publication Request Template

> Copy this template and fill in the placeholders to create a publication prompt for the AM Analytica research-publications repository. The executing agent consumes the repository, reads `AGENTS.md`, activates the `generate-whitepaper` skill, and follows this prompt to produce the white paper. The repository governs *how* to produce it; this prompt specifies *what* to produce.

---

## Repository and Skill Activation

Consume the following repository:

https://github.com/AM-Analytica/research-publications

Read the root AGENTS.md file to understand the repository purpose, governance, standards, and available capabilities.

Discover the available Agent Skills in .agents/skills/ and activate the generate-whitepaper skill.

## Publication Inputs

Generate a professional technical white paper using the following inputs:

- Publication ID: [AMA-WP-YYYY-NNN or "assign next available"]
- Title: [Publication title]
- Subtitle: [Optional subtitle]
- Publisher: AM Analytica Inc.
- Authors: [Author names, or use repository defaults: Anupam Mahapatra, Mona Lisa Senapati]
- Human reviewer: [Name of the person who will review each section, default: Anupam Mahapatra]
- Target audience: [Intended readership]
- Objective: [Educate, establish thought leadership, frame a solution, support a proposal, or evaluate an opportunity]
- Target length: [Word count range, excluding references]
- Tone: [Authoritative, analytical, technical, practical, etc.]
- Category: [technical-white-paper | research-publication | thought-leadership | case-study]
- Keywords: [Comma-separated keywords]
- Publication date: [Current date or specified date]

## Central Thesis

[Describe the central argument that the white paper should establish.]

[Explain the problem, why it matters, and the proposed perspective or solution.]

## Content Requirements

The section structure below refines the repository's 11-section template in
`templates/white-paper.md`. Sections may be added, merged, or omitted as the
topic demands, but the References section is always required. Justify any
omissions.

Cover the following topics:

### 1. Executive Summary
[Key points to establish.]

### 2. Background and Context
[Foundational concepts, definitions, historical context, and relevant developments.]

### 3. Problem Statement
[Existing challenges, limitations, business problems, and why they matter.]

### 4. Core Argument and Opportunity
[Central argument, emerging trends, commercial opportunities, and supporting reasoning.]

### 5. Target Market and Business Context
[Potential customers, market segments, business challenges, competitive landscape, and commercial implications, where applicable.]

### 6. Proposed Solution or Framework
[Proposed capabilities, methodology, solution, framework, or AM Analytica's perspective.]

### 7. Business Architecture and Operational Flow
[Business processes, customer lifecycle, stakeholders, operating model, and commercial delivery mechanisms, where applicable.]

### 8. Technical Architecture
[Architectural components, integrations, data flows, technologies, design principles, and technical considerations, where applicable.]

### 9. Practical Applications and Use Cases
[Examples, verified case studies, or clearly labeled hypothetical scenarios.]

### 10. Measurement and Evaluation
[Success metrics, evaluation framework, performance indicators, and validation methodology.]

### 11. Risks, Limitations, and Governance
[Technical limitations, operational risks, regulatory considerations, security, privacy, and governance.]

### 12. Recommendations and Implementation Roadmap
[Recommended actions, implementation phases, deliverables, dependencies, and acceptance criteria.]

### 13. Conclusion
[Final argument, implications, and recommended next steps.]

### References
[Required. IEEE-inspired numbered citations per standards/citation-standards.md.]

Adapt, consolidate, expand, or omit sections according to the publication's
subject matter. Avoid unnecessary sections that do not contribute to the
central thesis. The References section is always required.

## Research Requirements

Conduct independent research covering:

- [Primary research domains.]
- [Specific academic publications.]
- [Official technical documentation.]
- [Industry research.]
- [Market or government research.]
- [Relevant standards and regulatory frameworks.]
- Target reference count: [Suggested number or range]
- Source recency: [Current research, historical foundations, or specific date range]
- Geographic scope: [Global, regional, country-specific, or local]
- Research methodology: [Literature review, comparative analysis, case study, architectural evaluation, etc.]

Prioritize primary, authoritative, and independently verifiable sources.

Distinguish peer-reviewed research from preprints, industry publications, vendor claims, and proposed hypotheses.

Verify that each reference exists and supports its associated claim.

Use IEEE-inspired numbered citation format per the repository's
`standards/citation-standards.md`.

Do not fabricate citations, statistics, quotations, market data, or research findings.

## Visual Requirements

Generate publication-quality visuals covering:

- [Conceptual diagrams.]
- [Process or business flow diagrams.]
- [Technical architecture diagrams.]
- [Sequence or interaction diagrams.]
- [Comparison tables.]
- [Research-backed charts.]
- [Implementation roadmap.]
- [Other topic-specific illustrations.]

Use the repository's diagram standards in `standards/diagram-standards.md` for
all visuals: Impact Yellow (`#F2D64B`) accents (max 20%), Charcoal (`#161616`)
labels and borders, dashed borders for planned components, SVG or vector format
preferred.

Prefer simple, readable illustrations. Retain editable source files where supported.

Clearly identify the source and status of each visual.

## Source Material and Supporting Inputs

Use the following source material where applicable:

- [User-provided documents.]
- [Reference URLs.]
- [Existing GitHub repositories.]
- [Architecture documents.]
- [Verified business data.]
- [Research notes.]
- [Case study material.]
- [Previous AM Analytica publications.]

Distinguish supplied source material from independently researched information.

## Additional Requirements

- [AM Analytica-specific perspective or positioning.]
- [Required terminology.]
- [Required technical depth.]
- [Technologies or vendors to include or exclude.]
- [Commercial or geographic considerations.]
- [Topics that must be covered.]
- [Topics that must not be covered.]
- [Confidentiality and intellectual property constraints.]
- [Other publication-specific requirements.]

Clearly distinguish established facts, research findings, hypotheses, illustrative examples, and proposed solutions.

## Execution Workflow

- Execution mode: [Outline-first with human approval / Direct publication]
- Required deliverables: [Repository defaults or explicitly requested formats]
- Validation requirements: Run the repository's verification checklist
  (`.agents/skills/generate-whitepaper/SKILL.md` — Verification Checklist) and
  report all results.

Follow all repository-defined publication standards, branding guidelines,
research requirements, governance policies, and templates.

If operating in outline-first mode, produce the following before drafting:
- Detailed publication outline.
- Preliminary bibliography.
- Source-to-claim mapping.
- Proposed diagram inventory.
- Key assumptions and unresolved research questions.

Stop and obtain explicit human approval from [reviewer name] before proceeding
with manuscript development.

Use the repository's existing build and validation mechanisms to generate the
final deliverables.

Do not unnecessarily modify shared templates, publication standards, or
repository infrastructure.

Report all validation results, unresolved limitations, assumptions, and final
publication artifacts.

Follow repository-defined Git governance and publication workflows.

Do not merge pull requests without explicit human approval.