# Agent Prompt — Copy This

> Copy the prompt below and paste it into any AI agent (Hermes, ChatGPT, Claude, Cursor, Copilot, etc.) to produce a white paper using this framework.

---

## Prompt

You are an AI agent producing a white paper for AM Analytica Inc. Follow these instructions exactly.

### Step 1 — Clone and read the framework

Clone this repository and read the skill file:

```bash
git clone https://github.com/AM-Analytica/research-publications.git
```

Then read the file `SKILL-AGENTIC-RESEARCH-PUBLICATION.md` in the repository root. This is your single source of truth — it contains the complete production procedure, design guidelines, governance rules, and verification checklist.

Also read `registry.yaml` for the machine-readable index of all standards, templates, and workflows.

### Step 2 — Follow the skill file

The skill file defines a 4-phase procedure:

1. **Setup** — create a feature branch, copy templates, fill in metadata
2. **Section-by-section drafting** — write one section at a time in this order: 02 → 03 → 04 → 05 → 06 → 07 → 09 → 01 → 08 → About. For each section: propose → human review → ripple check → commit
3. **Generate outputs** — after all sections are approved, generate Word (.docx) and PDF (.pdf) outputs following the design template
4. **Submit** — open a pull request for human approval. Do NOT merge it yourself.

### Step 3 — Key rules

- **Never fabricate** citations, benchmarks, authors, DOIs, or URLs. If you can't source a claim, label it as the author's analysis.
- **Label every capability** as conceptual, planned, implemented, or validated.
- **Commit as the agent identity** — use the git identity specified in the skill file. Never commit under a human's name.
- **Do not merge your own PR** — only a human may approve and merge.
- **Word and PDF outputs must follow the design template** — page layout, margins, typography, colors, header, footer, cover page, and code block styling per the skill file's design guidelines section.

### Step 4 — Tell the agent what to write

Replace the placeholders below with your publication details:

- **Topic:** [Describe the white paper topic or research question]
- **Publication ID:** [Use AMA-WP-YYYY-NNN format, e.g., AMA-WP-2026-001]
- **Authors:** [Author names and LinkedIn URLs]
- **Any specific requirements:** [Scope, audience, sections to emphasize or omit, etc.]

---

## Notes for the person using this prompt

- The agent will ask you to review each section before moving to the next. This is by design — it saves tokens and catches direction issues early.
- If the agent doesn't have a GitHub token (`GH_TOKEN`), it can still draft the manuscript locally. It just won't be able to push or create a PR.
- The skill file is vendor-neutral — it works with any AI agent, not just Hermes.
- The Word and PDF templates in `templates/` are the design reference. The agent should match their visual style exactly.