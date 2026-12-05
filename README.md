# AM Analytica — Research Publication Framework

A centralized, version-controlled framework for producing technical white papers, research publications, and thought leadership articles at AM Analytica Inc.

## Design Principles

- **Vendor-neutral** — independent of any LLM provider, AI agent framework, or document-generation tool.
- **AI-agent-consumable** — machine-readable metadata (`registry.yaml`), structured standards, and vendor-neutral onboarding instructions (`AGENTS.md`).
- **Template-based** — reusable Markdown and Word templates, not a document-generation engine.
- **Human-governed** — AI agents draft and verify; humans approve and publish.

## Produce a White Paper

To create a white paper using this framework, follow **`AGENTS.md`** (for governance and skill discovery) and the **`generate-whitepaper` skill** (`.agents/skills/generate-whitepaper/SKILL.md`) for the full end-to-end procedure. The skill drives a 4-phase iterative workflow:

1. **Setup** — clone, branch, copy templates, fill rough metadata
2. **Section-by-section drafting** — write one section at a time (02 → 03 → 04 → 05 → 06 → 07 → 09 → 01 → 08 → About), with human review and ripple check after each section
3. **Generate outputs** — run 4-stage self-review, then generate Word (.docx) and PDF (.pdf) following the design template
4. **Submit** — open a PR for human approval. Agent does not merge.

See the **Using This Repository with AI Agents** section below for the customizable prompt template.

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

### Customizable Prompt Template

The repository uses a two-layer prompt system:

1. **Publication Request Template** (`.agents/skills/generate-whitepaper/references/PUBLICATION-REQUEST-TEMPLATE.md`) — a fillable template that specifies *what* to produce: title, thesis, content requirements, research requirements, visuals, and execution mode. Fill it in yourself, or use the meta-prompt below to have an LLM generate it from a topic.

2. **Meta-Prompt** (`.agents/skills/generate-whitepaper/references/META-PROMPT.md`) — a prompt you give to ChatGPT, Claude, or any capable LLM. It takes a topic and your notes, and generates a completed publication request template. The output is then given to an executing agent (Hermes, Cursor, Codex, etc.) that consumes the repository.

The publication request defines *what* to produce. The repository's `AGENTS.md` and Agent Skills define *how* to produce it. This separation ensures the prompt never duplicates or conflicts with repository governance.

For a visual overview of the full end-to-end flow including all review cycles, see the **[Workflow Diagram](.agents/skills/generate-whitepaper/references/workflow-diagram.svg)** (text fallback: `references/WORKFLOW-DIAGRAM.md`).

**Quick start — copy this into any AI agent:**

```
Consume the following repository:

https://github.com/AM-Analytica/research-publications

Read the root AGENTS.md file to understand the repository purpose, governance, standards, and available capabilities.

Discover the available Agent Skills in .agents/skills/ and activate the generate-whitepaper skill.

Read the publication request template at .agents/skills/generate-whitepaper/references/PUBLICATION-REQUEST-TEMPLATE.md and fill it in using the following inputs:

- Title: [Your title]
- Target audience: [Your audience]
- Objective: [Your objective]
- Topic and initial notes: [Your topic and requirements]

Follow all repository-defined publication standards, branding guidelines, research requirements and templates.

Use the repository existing build and validation mechanisms to generate the final deliverables.

Do not fabricate citations or research findings.

Report all validation results and provide the final publication artifacts.
```

**To design a publication prompt from a topic** (for ChatGPT, Claude, etc.):

```
Read the meta-prompt at .agents/skills/generate-whitepaper/references/META-PROMPT.md from the following repository:

https://github.com/AM-Analytica/research-publications

Use it to design a publication prompt for the following topic:

[INSERT TOPIC]

My initial thoughts and requirements are:

[INSERT IDEAS, NOTES, OBJECTIVES, AND REQUIREMENTS]
```

## Repository Structure

```
research-publications/
├── README.md                               # This file — human-facing documentation
├── AGENTS.md                               # Agent entry point and governance
├── .agents/skills/                         # Agent Skills (specification-compliant)
│   ├── generate-whitepaper/SKILL.md       # End-to-end white paper generation
│   ├── validate-citations/SKILL.md        # Citation verification
│   ├── build-publication/SKILL.md         # Generate Word/PDF outputs
│   └── validate-publication/SKILL.md      # 4-stage review process
├── CHANGELOG.md                            # Framework version history
├── LICENSE                                 # Proprietary copyright notice
├── registry.yaml                           # Machine-readable index of all standards, templates, and skills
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
├── examples/
│   └── sample-white-paper/    # Sample publication demonstrating all standards
│       ├── publication.yaml
│       └── manuscript.md
└── publications/              # Published white papers (one subdirectory per)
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
4. **Follow the Agent Skills** — the `.agents/skills/` directory contains the authoritative procedures for drafting, review, and building publications.
5. **Check the registry** — `registry.yaml` lists all available standards, templates, and skills with source paths.

### For AI Agents

1. **Read `AGENTS.md`** — Repository-wide governance, skill discovery, and global rules.
2. **Discover skills** in `.agents/skills/` — Use the skill that matches your task (see AGENTS.md for the skills table and selection guidance).
3. **Read `registry.yaml`** — Machine-readable index of all standards, templates, and workflows.
4. **Follow the AI Engineering Playbook** — [AM-Analytica/ai-engineering-playbook](https://github.com/AM-Analytica/ai-engineering-playbook) v1.0.0.

## Publication Workflow

The `generate-whitepaper` skill (`.agents/skills/generate-whitepaper/SKILL.md`) is the authoritative end-to-end procedure:

```
Phase 1: Setup → Phase 2: Section-by-section drafting (iterative) → Phase 3: Generate outputs + self-review → Phase 4: Submit PR
```

See `.agents/skills/` for detailed inputs, outputs, responsibilities, and acceptance criteria for each phase.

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

## Scope

**Milestone 1** established the framework foundation: repository structure, standards, templates, and a sample publication.

**Milestone 2** enabled agentic consumption: AGENTS.md (agents.md format), Agent Skills (agentskills.io specification), and the section-by-section iterative workflow.

The framework does **not** include:

- A document-generation engine.
- A web application or dashboard.
- An LLM integration.
- A database or publication API.
- An automated website deployment mechanism.
- An autonomous publishing agent.

The framework is based on Markdown, YAML, reusable document templates, and static assets.

## License

Proprietary — © AM Analytica Inc. All rights reserved.