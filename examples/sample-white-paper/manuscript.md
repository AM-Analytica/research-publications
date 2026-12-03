# A Vendor-Neutral Framework for AI-Assisted Research Publications

## Establishing reusable standards for technical white papers at AM Analytica

**Anupam Mahapatra**

AM Analytica Inc. | amanalytica.com

info@amanalytica.com

> A centralized, version-controlled framework enables consistent, governed research publications independent of any particular AI agent, LLM, or document generation tool.

Draft • Version 0.1.0

---

## 01 / Executive summary

This white paper introduces a centralized, version-controlled Research Publication Framework for AM Analytica Inc. The framework establishes reusable standards for producing technical white papers, research publications, and thought leadership articles. It is vendor-neutral, AI-agent-consumable, and independent of any particular LLM, coding harness, or document-generation tool. We describe the publication standards, editorial guidelines, citation format, diagram conventions, and lifecycle workflow that together ensure consistency, integrity, and human governance across all research outputs.

### Scope and contribution

This publication is intended for technical writers, researchers, and AI agents producing AM Analytica publications. The framework covers Milestone 1: the foundation — repository structure, standards, templates, workflows, and a sample publication. It does not introduce a document-generation engine, web application, LLM integration, or database.

### Evidence and maturity

This publication describes a **conceptual** framework whose standards, templates, and workflows have been implemented in this repository. All standards files, templates, and workflows have been verified for YAML validity, path resolution, and structural compliance against the supplied Word template. The framework is based on Markdown, YAML, reusable document templates, and static assets — no runtime dependencies are introduced. Full validation awaits human review and approval per the publication lifecycle.

## 02 / Background and problem statement

Organizations producing research publications at scale face recurring challenges: inconsistent formatting across publications, unverified citations, unclear review accountability, and dependence on specific tools or AI frameworks that may not persist [1]. Without a centralized framework, each publication becomes a bespoke effort with duplicated work and variable quality.

The AM Analytica AI Engineering Playbook [2] establishes governance policies for software development — branch protection, conventional commits, squash merge, milestone tagging — but does not extend to publication-specific standards for visual identity, editorial quality, or citation integrity. This framework bridges that gap.

## 03 / Related research and literature review

Prior work on publication standards includes the IEEE Editorial Style Manual [1], which establishes citation and formatting conventions for technical publications. The ACM Publishing Policy [3] addresses authorship ethics and review processes. However, these standards are designed for journal submissions, not organizational white papers produced with AI agent assistance.

Existing AI agent governance frameworks — including the AM Analytica AI Engineering Playbook [2] — focus on code development, not document production. They do not address visual identity, typography, editorial guidelines for research writing, or citation verification workflows specific to thought leadership content. This framework fills that gap by adapting software governance principles (version control, review gates, human approval) to the publication domain.

The research gap: no existing framework combines AI-agent-consumable metadata, vendor-neutral tooling, human governance gates, and reusable document templates in a single version-controlled repository for organizational research publications.

## 04 / Proposed approach and methodology

The framework is designed around four principles:

1. **Vendor-neutral** — standards are expressed in Markdown and YAML, not in any tool-specific format. Any AI agent, LLM, or human author can consume them.
2. **AI-agent-consumable** — a machine-readable registry (`registry.yaml`) indexes all standards, templates, and workflows. An `AGENTS.md` file provides a 9-step onboarding workflow for any AI agent.
3. **Template-based** — reusable Word and Markdown templates eliminate per-publication formatting work. No document-generation engine is needed.
4. **Human-governed** — AI agents draft and verify; humans approve and publish. No AI agent may self-approve or self-publish.

The methodology follows the AI Engineering Playbook's governance model [2]: feature branches, conventional commits, squash merge, annotated tags — extended with publication-specific review stages (technical review, citation verification, editorial review, formatting) and a human approval gate.

## 05 / Technical architecture

The framework repository is organized as follows:

**Figure 1.** Framework repository structure showing standards, templates, workflows, and examples directories.

### Technical specification

The framework consists of the following components:

```yaml
version: "1.0.0"
status: implemented
components:
  - name: registry
    enabled: true
    description: Machine-readable index of all standards, templates, workflows
  - name: standards
    enabled: true
    description: Six publication standard files covering style, editorial, diagrams, citations, code, metadata
  - name: templates
    enabled: true
    description: Word and Markdown templates with review checklist
  - name: workflows
    enabled: true
    description: Three lifecycle workflows — drafting, review, release
  - name: examples
    enabled: true
    description: Sample publication demonstrating all standards
```

**Listing 1.** Framework component inventory in YAML.

### Comparison table

| Component | Purpose | Status |
|---|---|---|
| `registry.yaml` | Machine-readable index | Implemented |
| `standards/` | Publication standards (6 files) | Implemented |
| `templates/` | Reusable document templates (4 files) | Implemented |
| `workflows/` | Publication lifecycle workflows (3 files) | Implemented |
| `examples/` | Sample white paper | Implemented |
| `assets/branding/` | Brand palette | Implemented |

**Table 1.** Framework components and their implementation status.

## 06 / Evaluation and findings

The framework was evaluated against the following criteria:

1. **All required directories and files exist** — verified by filesystem inspection. 24 files across 8 directories.
2. **All YAML files are valid** — verified by parsing with Python `pyyaml`. Four YAML files (`registry.yaml`, `templates/publication.yaml`, `assets/branding/colors.yaml`, `examples/sample-white-paper/publication.yaml`) all parse without errors.
3. **All registry source paths resolve** — verified by checking each `source:` path in `registry.yaml` against the filesystem. All paths resolve.
4. **Markdown template follows the 11-section structure** — verified by comparing section headings against the required structure.
5. **Sample publication demonstrates the standards** — this manuscript follows all standards: editorial guidelines (authoritative, vendor-neutral, evidence-backed), citation format (IEEE-inspired numbered), capability labeling (implemented), and limitations disclosure.

All evaluation criteria passed. Full validation of the framework awaits human review and approval per the publication lifecycle defined in `workflows/publication-review.md`.

## 07 / Limitations and future work

### Limitations

- The framework is based on Markdown and YAML. Publications produced as Word documents require manual application of the Word template — there is no automated document-generation engine (by design, per Milestone 1 scope).
- The framework does not include a web application or dashboard for managing publications.
- Diagrams must be created manually following `standards/diagram-standards.md`. No diagram-generation tool is provided.
- The framework depends on human reviewers for the approval gate. No automated review validation is performed.

### Future work

- **Milestone 2:** Document generation pipeline (Markdown to Word/PDF).
- **Milestone 3:** Publication registry dashboard.
- **Milestone 4:** Automated citation verification tooling.
- **Milestone 5:** Website publication pipeline with animated SVG support.

## 08 / Conclusion

The AM Analytica Research Publication Framework establishes a reusable, vendor-neutral foundation for producing governed research publications. By combining AI-agent-consumable metadata, reusable templates, structured standards, and human governance gates, the framework ensures consistency and integrity across all research outputs — without introducing tool-specific dependencies or bypassing human review.

The framework is implemented and ready for human review. Future milestones will extend it with automated tooling while preserving the human-governed, vendor-neutral design principles established here.

## 09 / References

[1] IEEE. IEEE Editorial Style Manual. 2024. https://journals.ieeeauthorcenter.ieee.org/ieee-editorial-style-manual/.

[2] AM Analytica Inc. AI Engineering Playbook. 2026. https://github.com/AM-Analytica/ai-engineering-playbook.

[3] Association for Computing Machinery. ACM Publishing Policy. 2024. https://www.acm.org/publications/policies.

## About AM Analytica

AM Analytica Inc. | amanalytica.com | info@amanalytica.com