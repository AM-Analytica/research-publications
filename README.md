# AM Analytica — Research Publication Framework

A centralized, version-controlled framework for producing technical white papers, research publications, and thought leadership articles at AM Analytica Inc.

## Design Principles

- **Vendor-neutral** — independent of any LLM provider, AI agent framework, or document-generation tool.
- **AI-agent-consumable** — machine-readable metadata (`registry.yaml`), structured standards, and vendor-neutral onboarding instructions (`AGENTS.md`).
- **Template-based** — reusable Markdown and Word templates, not a document-generation engine.
- **Human-governed** — AI agents draft and verify; humans approve and publish.

## Produce a White Paper

To create a white paper using this framework, follow the **[White Paper Production Guide](WHITEPAPER-PRODUCTION-GUIDE.md)**. It is a vendor-neutral, end-to-end procedure that any AI agent (Hermes, ChatGPT, Claude, etc.) or human contributor can follow:

1. **Clone and read** this repo (start with `AGENTS.md`, then `registry.yaml`)
2. **Copy the templates** into a new `publications/` subdirectory
3. **Draft one section at a time** — starting with section 02 (Background), working through 03–07, then 01 (Executive summary) and 08 (Conclusion) last
4. **Review each section** with the human before moving on — the agent proposes, the human approves/revises, and the agent checks whether prior sections need updates (ripple check)
5. **Generate Word and PDF outputs** from the completed manuscript, following the design template
6. **Self-review** through the 4-stage review checklist (technical, citations, editorial, formatting)
7. **Submit a PR** for human approval
8. **Human merges and tags** the release

The guide includes inline reference material — brand palette, typography, citation format, governance rules, and a verification checklist — so an agent can produce a compliant white paper without reading every standards file first.

For AI agent onboarding specifically, see `AGENTS.md` for governance and skill discovery, and `.agents/skills/generate-whitepaper/SKILL.md` for the full end-to-end production procedure.

## Using This Repository with AI Agents

This repository is natively consumable by AI agents using two open standards:

- **[AGENTS.md](https://agents.md/)** — a root-level `AGENTS.md` file serves as the primary entry point for AI agents. It contains repository-wide governance, skill discovery, and global rules. Agent harnesses that support the AGENTS.md format (Cursor, Windsurf, Zed, Aider, Codex, etc.) discover and read it automatically.
- **[Agent Skills](https://agentskills.io/)** — task-specific capabilities are packaged as specification-compliant Agent Skills in `.agents/skills/`. Each skill is a directory containing a `SKILL.md` file with YAML frontmatter and execution instructions. Skills are loaded through progressive disclosure: metadata first, full instructions on activation, referenced resources on demand.

### Available Agent Skills

| Skill | Purpose | Location |
|---|---|---|
| `generate-whitepaper` | End-to-end white paper generation (research, draft, review, build, submit) | `.agents/skills/generate-whitepaper/SKILL.md` |
| `validate-citations` | Verify citations in an existing manuscript | `.agents/skills/validate-citations/SKILL.md` |
| `build-publication` | Generate Word (.docx) and PDF (.pdf) outputs from a manuscript | `.agents/skills/build-publication/SKILL.md` |
| `validate-publication` | Run the 4-stage review on a draft manuscript | `.agents/skills/validate-publication/SKILL.md` |

### How Agents Discover and Activate Skills

- **In compatible harnesses** (Cursor, Windsurf, Zed, Aider, Codex, etc.): The harness reads `AGENTS.md` automatically and discovers skills in `.agents/skills/` by their metadata. When a task matches a skill description, the harness activates it and loads the full `SKILL.md` instructions.
- **In harnesses without native skill discovery**: Read `AGENTS.md` for governance and skill selection guidance, then manually load the relevant `SKILL.md` file from `.agents/skills/<skill-name>/SKILL.md`.

### Prerequisites and Permissions

- **Repository access**: The repository is public — anyone can clone and read it.
- **GitHub token (`GH_TOKEN`)**: Required only for pushing branches and creating PRs. The agent account `anton-amanalytica` is used for all commits (POL-SEC-003). Drafting and review can be done locally without a token.
- **No credentials required**: The repository instructions never require agents to expose credentials, secrets, or API keys.

### Expected Inputs and Outputs

**Inputs**: A publication topic, target audience, objective, and any specific requirements (sections to emphasize, scope constraints, etc.).

**Outputs**: For each publication, the agent produces:
- `manuscript.md` — Markdown source
- `white-paper.docx` — Word output (design-formatted)
- `white-paper.pdf` — PDF output (matches Word design)
- `publication.yaml` — Metadata

### Validating Generated Publications

Run the `validate-publication` skill to execute the 4-stage review:
1. **Technical Review** — accuracy, architecture, capability labels, code validity
2. **Citation Verification** — every [N] maps to a reference, URLs resolve, no fabricated citations
3. **Editorial Review** — 9 editorial principles (authoritative, vendor-neutral, evidence-backed, etc.)
4. **Formatting** — template, typography, code blocks, figures, metadata

### Ready-to-Use Example Prompt

Copy the following prompt into any AI agent to generate a white paper using this repository:

```
Consume the following repository:

https://github.com/AM-Analytica/research-publications

Read the root AGENTS.md file to understand the repository purpose, governance, standards, and available capabilities.

Discover the available Agent Skills in .agents/skills/ and activate the generate-whitepaper skill.

Generate a professional technical white paper using the following inputs:
- Title: Generative Engine Optimization in the Era of Agentic AI
- Target audience: Technical leaders and enterprise architects
- Objective: Educate readers and present a practical implementation framework
- Publisher: AM Analytica Inc.
- Target length: 1,500-2,000 words
- Tone: Authoritative, analytical and practical
- Research requirements: Use credible and verifiable sources
- Visual requirements: Include relevant architectural and conceptual diagrams

Follow all repository-defined publication standards, branding guidelines, research requirements and templates.

Use the repository existing build and validation mechanisms to generate the final deliverables.

Do not fabricate citations or research findings.

Report all validation results and provide the final publication artifacts.
```

### Customizable Prompt Template

Adapt the following template for your own publication requirements:

```
Consume the following repository:

https://github.com/AM-Analytica/research-publications

Read the root AGENTS.md file to understand the repository purpose, governance, standards, and available capabilities.

Discover the available Agent Skills in .agents/skills/ and activate the generate-whitepaper skill.

Generate a professional technical white paper using the following inputs:
- Title: [Your title]
- Target audience: [Your audience]
- Objective: [Your objective]
- Publisher: AM Analytica Inc.
- Target length: [Word count range]
- Tone: [Authoritative, analytical, practical, etc.]
- Research requirements: [Specific sources, domains, or methodologies to use]
- Visual requirements: [Diagrams, tables, or visual elements needed]
- Additional requirements: [Any other specific requirements]

Follow all repository-defined publication standards, branding guidelines, research requirements and templates.

Use the repository existing build and validation mechanisms to generate the final deliverables.

Do not fabricate citations or research findings.

Report all validation results and provide the final publication artifacts.
```

## Repository Structure

```
research-publications/
├── README.md                               # This file — human-facing documentation
├── AGENTS.md                               # Agent entry point and governance
├── AGENT-PROMPT.md                         # Copy-paste prompt for external agents
├── .agents/skills/                         # Agent Skills (specification-compliant)
│   ├── generate-whitepaper/SKILL.md       # End-to-end white paper generation
│   ├── validate-citations/SKILL.md        # Citation verification
│   ├── build-publication/SKILL.md         # Generate Word/PDF outputs
│   └── validate-publication/SKILL.md      # 4-stage review process
├── CHANGELOG.md                            # Framework version history
├── LICENSE                                 # Proprietary copyright notice
├── registry.yaml                          # Machine-readable index of all standards, templates, workflows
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

1. **Read `AGENTS.md`** — Repository-wide governance, skill discovery, and global rules.
2. **Discover skills** in `.agents/skills/` — Use the skill that matches your task (see AGENTS.md for the skills table and selection guidance).
3. **Read `registry.yaml`** — Machine-readable index of all standards, templates, and workflows.
4. **Follow the AI Engineering Playbook** — [AM-Analytica/ai-engineering-playbook](https://github.com/AM-Analytica/ai-engineering-playbook) v1.0.0.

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