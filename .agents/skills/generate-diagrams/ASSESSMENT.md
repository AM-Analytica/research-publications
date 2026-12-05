# Diagram Generation Subsystem — Assessment & Proposal

> **Status: PROPOSED — Awaiting Human Approval**
>
> This document presents the current-state assessment, identified problems, proposed architecture, dependencies, directory structure, implementation milestones, acceptance criteria, and risks for the diagram generation subsystem. No implementation has been done yet. Human approval is required before proceeding.

## 1. Current-State Assessment

### What exists today

- **`standards/diagram-standards.md`** — defines visual design principles for diagrams (minimalist, Impact Yellow accents, dashed borders for planned components, SVG preferred, reduced-motion accessibility). This is a **style guide**, not a generation system.
- **`assets/branding/colors.yaml`** — machine-readable brand palette (Impact Yellow, Charcoal, Body Text, Paper White, Caption Grey).
- **`standards/publication-style.md`** — includes a "Code Block Syntax Highlighting" section with VS Code Dark+ color runs, but no diagram-specific rendering guidance beyond "SVG preferred."
- **The workflow diagram** (`references/workflow-diagram.svg` in the generate-whitepaper skill) — hand-written SVG, not generated from a declarative source. This is the only SVG in the repo today.
- **No rendering tools installed** — D2 is not installed, Mermaid CLI (mmdc) is available via npx, Matplotlib is not installed in the venv.

### What the generate-whitepaper skill says about diagrams

The skill instructs agents to "plan diagrams per `standards/diagram-standards.md`" and include them in sections. But there is no mechanism to:
1. Define diagrams declaratively (semantic content separated from visual presentation)
2. Render them deterministically (instead of LLM-generated raw SVG)
3. Validate visual quality (rendering success, readability, branding compliance)
4. Reproducibly regenerate them

## 2. Identified Diagram-Generation Problems

1. **Inconsistent visual quality** — LLM-generated raw SVG varies in style, spacing, typography, and branding. No two diagrams look the same.
2. **No declarative source** — diagrams are written as final SVG, not as a semantic specification that can be re-rendered or updated. There is no editable source to preserve.
3. **No rendering pipeline** — there is no mechanism to take a D2 or Mermaid source file and produce a branded SVG/PNG with AM Analytica visual standards applied.
4. **No visual quality validation** — no checks for rendering success, text readability at publication size, or branding consistency.
5. **No reusable templates** — common diagram types (architecture, flow, sequence, roadmap) start from scratch each time.
6. **No separation of semantic content from visual presentation** — the agent writes SVG directly, conflating "what the diagram means" with "how it looks."
7. **No reproducibility** — the same diagram cannot be regenerated from source after edits to the manuscript.

## 3. Proposed Architecture

### Overview

```
Agent defines semantic diagram spec
        │
        ▼
┌───────────────────────────┐
│  generate-diagrams skill    │
│                             │
│  1. Parse diagram spec      │
│  2. Select rendering engine │
│     (D2 / Mermaid / Python) │
│  3. Apply AM Analytica theme│
│  4. Render SVG + PNG        │
│  5. Validate visual quality │
│  6. Output to publication   │
└───────────────────────────┘
        │
        ▼
┌───────────────────────────┐
│  Deliverables               │
│                             │
│  • .d2 / .mmd / .py source  │  (editable, reproducible)
│  • .svg  (vector output)    │  (publication-ready)
│  • .png  (preview)          │  (review thumbnail)
│  • .yaml (diagram spec)     │  (semantic metadata)
└───────────────────────────┘
```

### Skill interaction

- `generate-whitepaper` skill **defines what diagrams are needed** (semantic content: figure ID, title, purpose, components, relationships, diagram type)
- `generate-diagrams` skill **handles how to produce them** (engine selection, theme application, rendering, validation, output)
- No duplication of responsibilities between skills

### Rendering engine selection

| Diagram Type | Engine | Why |
|---|---|---|
| System architecture | D2 | Declarative, clean layout, container support |
| Multi-agent architecture | D2 | Component hierarchy, connectors |
| Business process flow | D2 | Flow direction, decision branches |
| Customer lifecycle | D2 | Sequential stages, containers |
| Data flow | D2 | Directed flow, labeled edges |
| Sequence diagrams | Mermaid | Purpose-built for time-ordered interactions |
| State machines | Mermaid | Native state diagram syntax |
| Entity relationships | Mermaid | ER diagram syntax |
| Continuous feedback loops | Mermaid | Cyclic flow support |
| Roadmaps | D2 | Sequential timeline layout |
| Research charts | Python + Matplotlib | Quantitative data, axes, labels |
| Comparison charts | Python + Matplotlib | Bar/line comparison, data-driven |

## 4. Recommended Dependencies

| Dependency | Version | Purpose | Install |
|---|---|---|---|
| D2 | latest | Declarative diagram rendering | `brew install d2` (macOS) / `go install oss.terrastruct.com/d2/d2@latest` |
| Mermaid CLI (mmdc) | latest | Mermaid diagram rendering | `npm install -g @mermaid-js/mermaid-cli` or `npx` |
| Python + Matplotlib | 3.x | Quantitative charts | `pip install matplotlib` |
| `@mermaid-js/mermaid-cli` | pinned | Mermaid rendering | Documented in skill prerequisites |

All dependencies are **local rendering tools** — no cloud API calls required. They are documented as prerequisites in the SKILL.md `compatibility` field.

## 5. Proposed Directory Structure

```
research-publications/
├── .agents/skills/generate-diagrams/
│   ├── SKILL.md                          # Skill definition
│   ├── references/
│   │   ├── DESIGN-SYSTEM.md             # AM Analytica visual design system
│   │   ├── DIAGRAM-SPECIFICATION.md     # Diagram spec format reference
│   │   ├── D2-THEME.md                   # D2 theme configuration
│   │   ├── MERMAID-THEME.md              # Mermaid theme configuration
│   │   └── MATPLOTLIB-STYLE.md           # Matplotlib style configuration
│   ├── templates/
│   │   ├── system-architecture.d2        # D2 template
│   │   ├── multi-agent-architecture.d2   # D2 template
│   │   ├── business-process-flow.d2      # D2 template
│   │   ├── customer-lifecycle.d2         # D2 template
│   │   ├── data-flow.d2                  # D2 template
│   │   ├── sequence-diagram.mmd          # Mermaid template
│   │   ├── state-machine.mmd             # Mermaid template
│   │   ├── entity-relationship.mmd       # Mermaid template
│   │   ├── feedback-loop.mmd             # Mermaid template
│   │   ├── roadmap.d2                    # D2 template
│   │   ├── research-chart.py             # Matplotlib template
│   │   └── comparison-chart.py           # Matplotlib template
│   ├── scripts/
│   │   ├── render-d2.sh                  # D2 rendering script
│   │   ├── render-mermaid.sh             # Mermaid rendering script
│   │   ├── render-matplotlib.py          # Matplotlib rendering script
│   │   ├── validate-svg.py               # SVG validation script
│   │   └── render-all.sh                 # Unified rendering pipeline
│   └── examples/
│       ├── system-architecture/          # Example: rendered + source
│       ├── business-process-flow/
│       ├── sequence-diagram/
│       └── research-chart/
└── ... (existing repo structure unchanged)
```

### Per-publication diagram output

Each publication's `publications/<id>/` directory gets a `diagrams/` subdirectory:

```
publications/AMA-WP-2026-001/
├── manuscript.md
├── white-paper.docx
├── white-paper.pdf
├── publication.yaml
└── diagrams/
    ├── fig-01-system-architecture/
    │   ├── spec.yaml              # Semantic diagram spec
    │   ├── source.d2             # Editable D2 source
    │   ├── output.svg            # Rendered SVG (publication-ready)
    │   └── preview.png           # PNG preview for review
    ├── fig-02-business-flow/
    │   ├── spec.yaml
    │   ├── source.d2
    │   ├── output.svg
    │   └── preview.png
    └── ...
```

## 6. Implementation Milestones

### Milestone 2A: Foundation
- Create `.agents/skills/generate-diagrams/SKILL.md` (skill definition)
- Create `references/DESIGN-SYSTEM.md` (AM Analytica visual design system)
- Create `references/DIAGRAM-SPECIFICATION.md` (diagram spec format)
- Create D2 and Mermaid theme configurations
- Create Matplotlib style configuration

### Milestone 2B: Templates & Scripts
- Create diagram templates (D2, Mermaid, Matplotlib)
- Create rendering scripts (render-d2.sh, render-mermaid.sh, render-matplotlib.py)
- Create validation script (validate-svg.py)
- Create unified rendering pipeline (render-all.sh)

### Milestone 2C: Examples
- Create representative example diagrams for each template
- Render examples using the rendering pipeline
- Validate visual quality

### Milestone 2D: Integration
- Update `generate-whitepaper/SKILL.md` to delegate diagram generation to `generate-diagrams`
- Update `AGENTS.md` skills table
- Update `registry.yaml` with the new skill
- Update `README.md` with the new skill in the skills table

### Milestone 2E: GEO White Paper Test
- Use the GEO white paper as a test scenario
- Generate architecture, business flow, and agent interaction diagrams
- Validate rendering, branding, and readability
- Document results

## 7. Acceptance Criteria

1. ✅/⬜ Successful rendering of representative D2 diagrams
2. ✅/⬜ Successful rendering of representative Mermaid diagrams
3. ✅/⬜ Successful generation of Matplotlib charts
4. ✅/⬜ Consistent AM Analytica branding across all diagram types
5. ✅/⬜ Reproducible rendering (same source → same output)
6. ✅/⬜ Editable source preservation (.d2, .mmd, .py files retained)
7. ✅/⬜ Successful integration with the existing white paper build mechanism
8. ✅/⬜ Readability within the final PDF (text legible at publication dimensions)
9. ✅/⬜ Documented visual review and validation results
10. ✅/⬜ All referenced file paths resolve
11. ✅/⬜ SKILL.md has valid YAML frontmatter, name matches directory, under 500 lines

## 8. Risks and Compatibility Considerations

| Risk | Impact | Mitigation |
|---|---|---|
| D2 not installed on user's machine | Cannot render D2 diagrams | Document as prerequisite in SKILL.md `compatibility` field; provide Mermaid as fallback for some diagram types |
| Mermaid CLI (mmdc) requires Node.js | Cannot render Mermaid diagrams | Document as prerequisite; mmdc is available via npx |
| Matplotlib not in venv | Cannot render research charts | Document as prerequisite; `pip install matplotlib` |
| D2 layout quality varies | Diagrams may not look as expected | Provide templates with tested layouts; validate output |
| SVG embedding in Word/PDF | SVG may not render correctly in Word | Convert SVG to high-DPI PNG for Word embedding; keep SVG for web/PDF |
| Vision-capable review not available | Cannot auto-validate visual quality | Make vision review optional; produce PNG previews for human review as fallback |
| Rendered diagram dimensions vs. publication page | Diagram may be too small/large for page | Define target dimensions in diagram spec; validate in SVG validator |
| Font availability (Arial) | Rendered diagrams may use fallback fonts | Document font requirement; test with common system fonts |

## 9. Governance

- Feature branch: `feature/diagram-generation-subsystem` (POL-GIT-001)
- Conventional commits (POL-GIT-002)
- PR for human review — no self-merge (POL-GIT-004)
- Agent identity: `Anton (AM-Analytica Agent)` / `362946516+anton-amanalytica@users.noreply.github.com` (POL-SEC-003)
- Do not modify unrelated repository components

## 10. Next Steps

1. **Human reviews this assessment** and approves, modifies, or redirects
2. Upon approval, implement Milestones 2A–2D
3. Run acceptance criteria (including installing D2, Mermaid CLI, and Matplotlib)
4. Commit successful changes
5. Push to feature branch
6. Create PR for human review
7. Do NOT merge without explicit human approval