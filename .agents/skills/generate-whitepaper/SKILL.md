---
name: generate-whitepaper
description: >-
  End-to-end white paper generation for the AM Analytica research-publications
  framework. Use when a user asks to draft, produce, review, or submit a white
  paper for AM Analytica, or references a publication ID (AMA-WP-YYYY-NNN).
  Drives the four-phase workflow: repo setup, section-by-section drafting with
  human review gates, Word + PDF output generation against publication
  standards, and PR submission. Enforces citation integrity, design guidelines,
  and governance policies (POL-GIT-001/002/004/005/006, POL-SEC-003).
license: Proprietary
version: 1.0.0
author: Anton (AM-Analytica Agent)
publisher: AM Analytica Inc.
metadata:
  framework: research-publications
  repo: https://github.com/AM-Analytica/research-publications
  agent_identity:
    name: Anton (AM-Analytica Agent)
    email: 362946516+anton-amanalytica@users.noreply.github.com
  authors:
    - name: Anupam Mahapatra
      url: https://www.linkedin.com/in/anupammahapatra
    - name: Mona Lisa Senapati
      url: https://www.linkedin.com/in/monalisa-senapati
  publisher_contact:
    org: AM Analytica Inc.
    website: amanalytica.com
    email: info@amanalytica.com
  brand_colors:
    impact_yellow: "#F2D64B"
    charcoal: "#161616"
    body_text: "#303030"
    paper_white: "#FFFFFF"
    caption_grey: "#595959"
  typography:
    headings: { font: Arial, size: 23pt, weight: bold }
    subheadings: { font: Arial, size: 12pt, weight: bold }
    body: { font: Arial, size: 10.5pt }
    captions: { font: Arial, size: 9pt }
    references: { font: Arial, size: 9pt }
    footer: { font: Arial, size: 8pt }
    code: { font: "Courier New", size: 8.5pt }
  citation_format: IEEE-inspired numbered
  section_order: [02, 03, 04, 05, 06, 07, 09, 01, 08, About]
---

# Generate White Paper

Produce a publication-ready white paper for the AM Analytica
`research-publications` framework. This skill drives the full lifecycle: repo
setup, iterative section-by-section drafting with human review gates,
generation of Word and PDF outputs that satisfy the publication design
standards, and PR submission for human approval.

## When to Use

- User asks to write, draft, produce, or generate a white paper for AM Analytica.
- User references a publication ID (`AMA-WP-YYYY-NNN`) or the `research-publications` repo.
- User asks to review, audit, or verify a manuscript against publication standards.
- User asks to generate Word/PDF outputs from an existing manuscript.

**Do not use for:** general technical writing, blog posts, or any content
unrelated to the AM Analytica publication framework.

## Publication Request Templates

This skill supports two prompt layers:

- **`references/PUBLICATION-REQUEST-TEMPLATE.md`** — a fillable template that
  specifies *what* to produce (title, thesis, content requirements, research
  requirements, visuals). A human or a meta-prompt LLM fills it in; the
  executing agent consumes it alongside this skill.
- **`references/META-PROMPT.md`** — a meta-prompt that an LLM (ChatGPT,
  Claude, etc.) uses to *design* a publication request from a topic and notes.
  The output is a completed `PUBLICATION-REQUEST-TEMPLATE.md` prompt that an
  executing agent then runs.
- **`references/WORKFLOW-DIAGRAM.md`** — a text flow diagram (with an SVG
  version at `references/workflow-diagram.svg`) showing the end-to-end process
  from topic to published white paper, including all review cycles and
  governance gates.

The publication request template defines *what* to produce. This skill and the
repository's `AGENTS.md` define *how* to produce it. Do not duplicate
repository governance in the publication request.

## Prerequisites

- **Repo:** `https://github.com/AM-Analytica/research-publications`
- **GitHub token:** `GH_TOKEN` env var (required for push/PR operations).
- **Git identity:** `Anton (AM-Analytica Agent)` /
  `362946516+anton-amanalytica@users.noreply.github.com`
- Read `registry.yaml` first for the machine-readable index of all standards,
  templates, and workflows in the repository.

## Repository Layout (reference, do not inline)

The skill references files by relative path from the repo root. Read them on
demand rather than assuming their contents.

```
research-publications/
├── registry.yaml                         # Machine-readable index
├── standards/
│   ├── publication-style.md              # Page layout, typography, colors, footer
│   ├── editorial-guidelines.md           # 9 editorial principles
│   ├── diagram-standards.md              # Impact Yellow accents, dashed borders
│   ├── citation-standards.md             # IEEE numbered citations
│   ├── code-formatting.md               # VS Code Dark+ theme, selectable text
│   └── publication-metadata.md           # publication.yaml schema, lifecycle states
├── templates/
│   ├── white-paper.md                    # Markdown manuscript template
│   ├── white-paper.docx                 # Word template (preserved original)
│   ├── white-paper-v1.docx              # Word v1 template (copy for output)
│   ├── white-paper-v1.pdf               # PDF v1 template (copy for output)
│   ├── publication.yaml                 # Blank metadata template
│   └── publication-review.md            # 4-stage review checklist
├── publications/                         # One subdirectory per publication
└── assets/branding/colors.yaml           # Machine-readable brand palette
```

## Agent Identity (POL-SEC-003)

All commits MUST use the agent identity — never a human's:

- **Name:** `Anton (AM-Analytica Agent)`
- **Email:** `362946516+anton-amanalytica@users.noreply.github.com`

## Authors

Default author block for every publication unless the user specifies otherwise:

- **Anupam Mahapatra** — https://www.linkedin.com/in/anupammahapatra
- **Mona Lisa Senapati** — https://www.linkedin.com/in/monalisa-senapati

## Publisher

- **AM Analytica Inc.** | amanalytica.com | info@amanalytica.com

## Brand Palette

| Name | Hex | Usage |
|---|---|---|
| Impact Yellow | `#F2D64B` | Accents, important components (max 20% of diagram) |
| Charcoal | `#161616` | Titles, headings, labels, borders |
| Body Text | `#303030` | Body text, references |
| Paper White | `#FFFFFF` | Page background |
| Caption Grey | `#595959` | Captions, arrow labels, footer |

## Typography (from `standards/publication-style.md`)

| Element | Font | Size | Weight | Color |
|---|---|---|---|---|
| Section headings | Arial | 23 pt | Bold | `#161616` |
| Subheadings | Arial | 12 pt | Bold | `#000000` |
| Body text | Arial | 10.5 pt | Regular | `#303030` |
| Figure captions | Arial | 9 pt | Regular | `#595959` |
| References | Arial | 9 pt | Regular | `#303030` |
| Footer | Arial | 8 pt | Regular | `#595959` |
| Code blocks | Courier New | 8.5 pt | Regular | `#D4D4D4` on `#1E1E1E` |

## Citation Format (from `standards/citation-standards.md`)

IEEE-inspired numbered citations:

```
[1] Author or Organization. Title. Year. DOI or URL.
```

- In-text: `[1]`, `[2]`, numbered sequentially by first appearance.
- Ranges: `[1]–[3]`.
- Every URL/DOI must resolve. **Never fabricate** authors, titles, or DOIs.
- Place the marker after the claim, before the period: `... as shown in prior work [1].`

---

## Procedure

### Phase 1 — Setup

1. **Clone the repo** and read the onboarding file, then `registry.yaml`, then
   the relevant `standards/` files for the publication type.
2. **Create a feature branch** from `main`:
   `git checkout -b feat/AMA-WP-2026-NNN-short-topic`
   — no direct `main` commits (POL-GIT-001).
3. **Create the publication directory** under `publications/AMA-WP-YYYY-NNN/`.
   Copy these templates into it:
   - `templates/publication.yaml` → `publication.yaml`
   - `templates/white-paper.md` → `manuscript.md`
   - `templates/white-paper-v1.docx` → `white-paper.docx`
   - `templates/white-paper-v1.pdf` → `white-paper.pdf`
4. **Fill in metadata** in `publication.yaml`: rough title, subtitle, authors
   (Anupam Mahapatra, Mona Lisa Senapati), `status: draft`, `version: 0.1.0`,
   abstract, keywords. These are refined after all sections are written.

### Phase 2 — Section-by-Section Drafting (Iterative)

Write sections **one at a time** in this exact order:

> **02 → 03 → 04 → 05 → 06 → 07 → 09 → 01 → 08 → About**

This order front-loads the technical core (02–07), then the executive summary
(01) and limitations (08) are written last with full knowledge of the body.
The About section closes the document.

For **each section**, run the per-section cycle:

#### Step A — Propose

Draft the section following:
- `standards/editorial-guidelines.md` — authoritative tone, vendor-neutral
  language, evidence-backed claims, explicit capability labels, limitations
  disclosed, consistent terminology.
- `standards/citation-standards.md` — IEEE numbered `[N]` citations for every
  sourced claim. Unsourced claims must be labeled as the author's analysis or
  hypothesis.
- `standards/diagram-standards.md` — Impact Yellow accents (max 20%), Charcoal
  labels/borders, dashed borders for planned components.

Present the draft to the human for review.

#### Step B — Human Review

The human approves, requests revisions, or rejects and redirects. If
revisions are needed, revise and re-present. **Do not proceed without human
approval.**

#### Step C — Ripple Check

Check whether the newly approved content requires changes to any previously
approved section (e.g., a new citation introduced in section 05 must be
renumbered consistently in sections 02–04). If changes are needed, propose
them for human approval. If not, state: "Ripple check: no changes needed to
prior sections."

#### Step D — Commit

Update `manuscript.md` with the approved section content. Commit with
conventional commit format (POL-GIT-002):

```
feat(WP-NNN): section NN — <short description>

Milestone: M<N>
```

Use the agent identity (POL-SEC-003). **Do not generate Word/PDF yet.**

### Phase 3 — Generate Outputs

After all sections are drafted, approved, and committed:

5. **Self-review** — run the 4-stage review per
   `.agents/skills/validate-publication/SKILL.md` using `templates/publication-review.md`
   as the checklist:
   1. **Technical** — accuracy, architecture matches design, capability labels
      correct, code examples syntactically valid.
   2. **Citation** — every `[N]` has a reference entry and vice versa; all
      URLs/DOIs resolve (verify with `web_extract`); each source supports the
      claim it is cited for.
   3. **Editorial** — all 9 editorial principles from
      `standards/editorial-guidelines.md`.
   4. **Formatting** — template applied correctly, typography matches
      `standards/publication-style.md`, code blocks are selectable text,
      `publication.yaml` is complete and valid.

6. **Fix any findings** from the review before proceeding.

7. **Generate the Word document** from `templates/white-paper-v1.docx`.
   The output `white-paper.docx` **MUST follow ALL design guidelines** in
   `standards/publication-style.md` — not just text and section structure but
   the full visual specification:
   - **Page:** US Letter, margins Left 1.0" / Right 1.0" / Top 0.85" /
     Bottom 0.80".
   - **Typography:** Arial 23 pt (headings), 12 pt (subheadings), 10.5 pt
     (body), 9 pt (captions/references), 8 pt (footer); Courier New 8.5 pt
     for code blocks.
   - **Colors:** `#161616` headings, `#303030` body, `#595959` captions.
   - **Header:** blank.
   - **Footer:** `AM ANALYTICA / TECHNICAL WHITE PAPER` + page number.
   - **Cover page:** per the template layout.
   - **Code blocks:** VS Code Dark+ theme (`#1E1E1E` background,
     `#D4D4D4` text), selectable text (not screenshots).

8. **Generate the PDF** from the Word document (preferred) or from
   `templates/white-paper-v1.pdf`. The output `white-paper.pdf` **MUST follow
   the same design guidelines** as the Word document — identical page layout,
   margins, typography, colors, header, footer, cover page, and code block
   styling.

### Phase 4 — Submit

9. **Update metadata** — set `status: in-review` in `publication.yaml`. An AI
   agent may only set `draft` or `in-review` — **never** `approved` or
   `published`.

10. **Update registry** — add the publication entry to `registry.yaml` under
    `publications:`.

11. **Update publication index** — add a row to `publications/README.md` with
    the white paper title, publication ID, status, and a link to the
    subdirectory.

12. **Commit** the finalized manuscript and outputs (POL-GIT-002):
    ```
    feat(WP-NNN): finalize manuscript and outputs

    Milestone: M<N>
    ```

13. **Push and create a PR**:
    ```
    gh pr create --repo AM-Analytica/research-publications \
      --base main --head <branch> \
      --title "feat(WP-NNN): <title>"
    ```
    The PR body should summarize the publication, list review results, and note
    any limitations.

14. **Stop.** Do not merge. Do not set `status: approved` or `published`.
    Only a human may approve and merge (POL-GIT-004, POL-GIT-005).

---

## Governance Rules

| Policy | Rule |
|---|---|
| **POL-GIT-001** | No direct `main` commits — always use a feature branch. |
| **POL-GIT-002** | Conventional commits: `feat(WP-NNN): subject` with milestone footer. |
| **POL-GIT-004** | PR for human review — agent must not self-approve or self-merge. |
| **POL-GIT-005** | Squash merge by humans only. |
| **POL-GIT-006** | Annotated Git tags on merged commits (`git tag -a v{MAJOR}.{MINOR}.{PATCH}`). |
| **POL-SEC-003** | Agent commits as `anton-amanalytica`, never under a human identity. |

---

## Design Guidelines (Word + PDF)

Both `white-paper.docx` and `white-paper.pdf` must conform to
`standards/publication-style.md` in full:

- **Page size:** US Letter (8.5" × 11").
- **Margins:** 1.0" left, 1.0" right, 0.85" top, 0.80" bottom.
- **Headings:** Arial 23 pt bold, `#161616`.
- **Subheadings:** Arial 12 pt bold, `#000000`.
- **Body text:** Arial 10.5 pt regular, `#303030`.
- **Figure captions:** Arial 9 pt regular, `#595959`.
- **References:** Arial 9 pt regular, `#303030`.
- **Footer:** Arial 8 pt regular, `#595959`, content `AM ANALYTICA / TECHNICAL
  WHITE PAPER` + page number.
- **Header:** blank.
- **Cover page:** per template layout.
- **Code blocks:** Courier New 8.5 pt, VS Code Dark+ theme (`#1E1E1E`
  background, `#D4D4D4` text), **selectable text** — never screenshots.
- **Diagrams:** per `standards/diagram-standards.md` — Impact Yellow
  (`#F2D64B`) accents max 20%, Charcoal (`#161616`) labels/borders, dashed
  borders for planned components.
- **Citations:** IEEE-style numbered `[1]`, `[2]` per
  `standards/citation-standards.md`.

---

## Verification Checklist

Before submitting the PR, verify **every** item:

- [ ] All 11 sections present with substantive content.
- [ ] Section writing order followed: 02, 03, 04, 05, 06, 07, 09, 01, 08, About.
- [ ] Every `[N]` citation has a matching reference entry.
- [ ] Every reference entry has at least one in-text citation.
- [ ] All URLs/DOIs resolve (verified with `web_extract`).
- [ ] No fabricated citations, authors, titles, or DOIs.
- [ ] Every capability labeled: conceptual / planned / implemented / validated.
- [ ] Limitations section (08) discloses assumptions and constraints.
- [ ] Abbreviations defined at first use.
- [ ] `publication.yaml` complete, valid, and `status: in-review`.
- [ ] Publication added to `registry.yaml` under `publications:`.
- [ ] Publication added to `publications/README.md` index table with title, ID, status, and subdirectory link.
- [ ] Word document follows ALL design guidelines in
      `standards/publication-style.md`.
- [ ] PDF follows the same design guidelines as the Word document.
- [ ] Commit uses conventional commit format with milestone footer (POL-GIT-002).
- [ ] Commit author is `anton-amanalytica` (POL-SEC-003).
- [ ] Branch used, no direct `main` commits (POL-GIT-001).
- [ ] PR is open and **not** merged by the agent (POL-GIT-004, POL-GIT-005).

---

## Error Handling — When to Stop

**Stop immediately and ask the human** if any of the following occur:

1. **Unsourced claim** — a claim requires a citation but no verifiable source
   can be found. Do not fabricate. Ask the human whether to label it as the
   author's analysis/hypothesis or remove it.

2. **Human rejects a section** — after revision, the human still rejects the
   section. Stop and ask for direction rather than re-drafting indefinitely.

3. **Citation verification fails** — a URL or DOI does not resolve. Do not
   proceed until the human confirms the source or provides an alternative.

4. **Metadata conflict** — the user specifies authors or settings that
   conflict with the defaults. Stop and confirm before proceeding.

5. **Status gate violation** — any condition requires setting `status:
   approved` or `published`. An AI agent may only set `draft` or `in-review`.

6. **Merge attempt** — never merge the PR. Stop after creating it. Only a
   human may approve and merge (POL-GIT-004, POL-GIT-005).

7. **Git identity conflict** — if the local git config is set to a human
   identity, stop and reconfigure to the agent identity before committing
   (POL-SEC-003).

8. **Missing prerequisite** — if `GH_TOKEN` is not set or the repo cannot be
   cloned, stop and ask the human to resolve access before proceeding.

9. **Ripple check failure** — if a ripple check reveals inconsistencies across
   sections that cannot be resolved without human judgment, stop and present
   the conflict for a decision.

**Never** substitute fabricated output for a result you could not actually
produce. Report the blocker honestly and ask for direction.