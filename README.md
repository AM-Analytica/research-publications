# AM Analytica — Research Publication Framework

A centralized, version-controlled framework for producing technical white papers, research publications, and thought leadership articles at AM Analytica Inc.

## Design Principles

- **Vendor-neutral** — independent of any LLM provider, AI agent framework, or document-generation tool.
- **AI-agent-consumable** — machine-readable metadata (`registry.yaml`), structured standards, and vendor-neutral onboarding instructions (`AGENTS.md`).
- **Template-based** — reusable Markdown and Word templates, not a document-generation engine.
- **Human-governed** — AI agents draft and verify; humans approve and publish.

## Produce a White Paper

To create a white paper using this framework, follow the **[Skill File](SKILL-AGENTIC-RESEARCH-PUBLICATION.md)**. It is a vendor-neutral, end-to-end procedure that any AI agent (Hermes, ChatGPT, Claude, Cursor, Copilot, etc.) or human contributor can follow:

1. **Clone and read** this repo (start with `SKILL-AGENTIC-RESEARCH-PUBLICATION.md`, then `registry.yaml`)
2. **Copy the templates** into a new `publications/` subdirectory
3. **Draft one section at a time** — starting with section 02 (Background), working through 03–07, then 01 (Executive summary) and 08 (Conclusion) last
4. **Review each section** with the human before moving on — the agent proposes, the human approves/revises, and the agent checks whether prior sections need updates (ripple check)
5. **Generate Word and PDF outputs** from the completed manuscript, following the design template
6. **Self-review** through the 4-stage review checklist (technical, citations, editorial, formatting)
7. **Submit a PR** for human approval
8. **Human merges and tags** the release

The skill file includes inline reference material — brand palette, typography, citation format, governance rules, and a verification checklist — so an agent can produce a compliant white paper without reading every standards file first.

### Quick Start for External Agents

If you want to give a prompt to an AI agent that doesn't have access to this repo, copy the prompt from **[AGENT-PROMPT.md](AGENT-PROMPT.md)**. It tells the agent to clone the repo, read the skill file, and follow it. Just fill in the topic, publication ID, and authors.

## Repository Structure

```
research-publications/
├── README.md                               # This file — onboarding and usage
├── SKILL-AGENTIC-RESEARCH-PUBLICATION.md   # Single source of truth for AI agents
├── AGENT-PROMPT.md                         # Copy-paste prompt for external agents
├── CHANGELOG.md                            # Framework version history
├── LICENSE                                 # Proprietary copyright notice
├── registry.yaml                           # Machine-readable index of all standards, templates, workflows
├── .gitignore
├── standards/                 # Publication standards (6 files)
│   ├── publication-style.md
│   ├── editorial-guidelines.md
│   ├── diagram-standards.md
│   ├── citation-standards.md
│   ├── code-formatting.md
│   └── publication-metadata.md
├── templates/                 # Reusable document templates
│   ├── white-paper.docx       # Original Word template (preserved, source of truth)
│   ├── white-paper-v1.docx   # Versioned Word template (copy for new publications)
│   ├── white-paper-v1.pdf    # Versioned PDF template (matches Word design)
│   ├── white-paper.md        # Markdown white paper template
│   ├── publication.yaml      # Blank metadata template
│   └── publication-review.md # Review checklist template
├── assets/
│   └── branding/              # Brand palette and visual assets
│       ├── README.md
│       └── colors.yaml
├── workflows/                 # Publication lifecycle workflows (3 files)
│   ├── research-and-drafting.md
│   ├── publication-review.md
│   └── publication-release.md
├── examples/
│   └── sample-white-paper/    # Sample publication demonstrating all standards
│       ├── publication.yaml
│       └── manuscript.md
└── publications/              # Published white papers (one subdirectory per publication)
    ├── README.md              # Publication index — table of all white papers with links
    └── AMA-WP-YYYY-NNN/      # One per publication, containing:
        ├── publication.yaml  # Metadata
        ├── manuscript.md      # Markdown source
        ├── white-paper.docx  # Word output (from template, design-formatted)
        └── white-paper.pdf   # PDF output (matches Word design)
```

## Onboarding

### For Human Contributors

1. **Read the standards** — Start with `standards/publication-style.md` for visual identity and typography, then `standards/editorial-guidelines.md` for writing requirements.
2. **Use the templates** — Copy `templates/white-paper.md` (Markdown), `templates/white-paper-v1.docx` (Word), or `templates/white-paper-v1.pdf` (PDF) as your starting point. The Word and PDF templates follow all design guidelines in `standards/publication-style.md`.
3. **Create a publication metadata file** — Copy `templates/publication.yaml`, fill in the fields, and place it in your publication subdirectory under `publications/`.
4. **Follow the workflows** — Review `workflows/` for the Research → Draft → Review → Publish lifecycle.
5. **Check the registry** — `registry.yaml` lists all available standards, templates, and workflows with source paths.

### For AI Agents

1. **Read `SKILL-AGENTIC-RESEARCH-PUBLICATION.md`** — The single source of truth: complete onboarding, production procedure, inline reference material (brand palette, typography, citation format, governance rules, pitfalls, verification checklist).
2. **Read `registry.yaml`** — Load applicable standards, templates, and workflows.
3. **Follow the AI Engineering Playbook** — [AM-Analytica/ai-engineering-playbook](https://github.com/AM-Analytica/ai-engineering-playbook) v1.0.0.

## Publication Workflow

```
Research → Outline → Draft → Technical Review → Citation Verification
→ Editorial Review → Formatting → Human Approval → Publication → Release Tagging
```

See `workflows/` for detailed inputs, outputs, responsibilities, and acceptance criteria for each stage.

## Brand Palette

| Name | Hex | Usage |
|---|---|---|
| Impact Yellow | `#F2D64B` | Important components, flows, and accents in diagrams |
| Charcoal | `#161616` | Titles, section headings |
| Body Text | `#303030` | Body text, references |
| Paper White | `#FFFFFF` | Page background |

Full palette in `assets/branding/colors.yaml`.

## Typography

| Element | Font | Size | Weight | Color |
|---|---|---|---|---|
| Publication title | Arial | 23 pt | Bold | `#161616` |
| Section headings | Arial | 23 pt | Bold | `#161616` |
| Subheadings | Arial | 12 pt | Bold | `#000000` |
| Body text | Arial | 10.5 pt | Regular | `#303030` |
| Code blocks | Courier New | 8.5 pt | Regular | `#D4D4D4` |
| Figure captions | Arial | 9 pt | Regular | `#595959` |
| References | Arial | 9 pt | Regular | `#303030` |
| Footer | Arial | 8 pt | Regular | `#595959` |

## Governance

This framework follows the [AM Analytica AI Engineering Playbook](https://github.com/AM-Analytica/ai-engineering-playbook) v1.0.0:

- Work on dedicated feature branches — no direct `main` development (POL-GIT-001).
- Conventional Commits with milestone footers (POL-GIT-002).
- Squash merge by humans only (POL-GIT-005).
- Annotated milestone tags on merged commits (POL-GIT-006).
- Agent identity separation: `Anton (AM-Analytica Agent)` / `362946516+anton-amanalytica@users.noreply.github.com` (POL-SEC-003).

## Scope (Milestone 1)

Milestone 1 establishes the framework foundation. It does **not** include:

- A document-generation engine.
- A web application or dashboard.
- An LLM integration.
- A database or publication API.
- An automated website deployment mechanism.
- An autonomous publishing agent.

The framework is based on Markdown, YAML, reusable document templates, and static assets.

## License

Proprietary — © AM Analytica Inc. All rights reserved.