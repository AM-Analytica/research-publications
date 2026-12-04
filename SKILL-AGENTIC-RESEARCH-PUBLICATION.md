# Agentic Research Publication — Skill File

> This file is the single source of truth for producing white papers using the AM Analytica Research Publication Framework. It is a vendor-neutral skill/prompt that any AI agent — regardless of framework, LLM provider, or coding harness (Hermes, ChatGPT, Claude, Cursor, Copilot, etc.) — can follow to produce a publication-ready white paper. It replaces and supersedes the former `AGENTS.md`.

## When to Use

- You are an AI agent asked to write, draft, or produce a white paper for AM Analytica.
- You are asked to review or audit a manuscript against the publication standards.
- You are asked to verify citations, check formatting, or run the 4-stage review.
- You are referencing this repo or a publication ID (AMA-WP-YYYY-NNN).

Do not use for: general writing tasks unrelated to AM Analytica publications.

## Prerequisites

- **Repo:** `https://github.com/AM-Analytica/research-publications` (public, readable by anyone)
- **GitHub token:** `GH_TOKEN` env var (for push/PR). The agent account `anton-amanalytica` is used for all commits (POL-SEC-003).
- **Git identity:** `Anton (AM-Analytica Agent)` / `362946516+anton-amanalytica@users.noreply.github.com`
- **Playbook:** `https://github.com/AM-Analytica/ai-engineering-playbook` v1.0.0 (referenced for governance — may be private; if inaccessible, follow the policies documented in this file and the governance rules below)

## Onboarding (Before You Start)

Before starting work on any publication, an AI agent MUST:

1. **Locate this framework** — the repository root contains `registry.yaml`, `standards/`, `templates/`, `workflows/`, and `examples/`.
2. **Read this file** — the complete end-to-end production procedure with inline reference material.
3. **Read `registry.yaml`** — the machine-readable index of all standards, templates, workflows, and publication lifecycle states.
4. **Load applicable standards** — the standard files referenced in `registry.yaml`:
   - `standards/publication-style.md` — visual identity, layout, typography
   - `standards/editorial-guidelines.md` — writing requirements
   - `standards/diagram-standards.md` — technical illustration guidelines
   - `standards/citation-standards.md` — citation format and verification
   - `standards/code-formatting.md` — code block styling
   - `standards/publication-metadata.md` — metadata schema and lifecycle states
5. **Use the designated agent identity** — commit as `Anton (AM-Analytica Agent)` / `362946516+anton-amanalytica@users.noreply.github.com` (POL-SEC-003). Never commit under a human administrator's identity.
6. **Report the playbook version** in all implementation reports (AI Engineering Playbook v1.0.0).

## Repository Structure (What Each File Does)

```
research-publications/
├── SKILL-AGENTIC-RESEARCH-PUBLICATION.md # This file — the single source of truth for AI agents
├── AGENT-PROMPT.md                       # Copy-paste prompt for external agents
├── registry.yaml                          # Machine-readable index of all standards/templates/workflows
├── standards/                         # 6 publication standards (read before writing)
│   ├── publication-style.md           # Typography (Arial 10.5pt), margins, cover page, footer
│   ├── editorial-guidelines.md        # 9 principles: authoritative, vendor-neutral, evidence-backed
│   ├── diagram-standards.md           # Impact Yellow accents, dashed borders for planned components
│   ├── citation-standards.md          # IEEE-style numbered [1], every URL/DOI must resolve
│   ├── code-formatting.md             # VS Code Dark+ theme, selectable text (no screenshots)
│   └── publication-metadata.md        # publication.yaml schema, 6 lifecycle states
├── templates/                         # Copy these to start a new publication
│   ├── white-paper.docx               # Original Word template (preserved, source of truth)
│   ├── white-paper-v1.docx            # Versioned Word template — USE THIS for new publications
│   ├── white-paper-v1.pdf             # Versioned PDF template — matches Word design, use as reference
│   ├── white-paper.md                 # 11-section Markdown manuscript template
│   ├── publication.yaml               # Blank metadata template
│   └── publication-review.md          # 4-stage review checklist
├── workflows/                         # Publication lifecycle (read before reviewing)
│   ├── research-and-drafting.md       # Research → Outline → Draft
│   ├── publication-review.md          # Technical → Citation → Editorial → Formatting review
│   └── publication-release.md         # Human Approval → Publish → Tag
├── examples/sample-white-paper/       # Sample demonstrating all standards in practice
├── publications/                      # Published white papers (one subdirectory per publication)
│   ├── README.md                     # Publication index — table of all white papers
│   └── AMA-WP-YYYY-NNN/              # One per publication, containing:
│       ├── publication.yaml           # Metadata (per standards/publication-metadata.md)
│       ├── manuscript.md             # Source manuscript in Markdown
│       ├── white-paper.docx           # Word output (from template, formatted per design standards)
│       └── white-paper.pdf            # PDF output (rendered from Word or Markdown, same design)
└── assets/branding/colors.yaml         # Machine-readable brand palette
```

## Quick Reference

| What | Command |
|---|---|
| Clone the repo | `git clone https://github.com/AM-Analytica/research-publications.git` |
| Start a branch | `git checkout -b feat/AMA-WP-2026-001-topic` |
| Create pub dir | `mkdir publications/AMA-WP-2026-001` |
| Copy metadata template | `cp templates/publication.yaml publications/AMA-WP-2026-001/publication.yaml` |
| Copy manuscript template | `cp templates/white-paper.md publications/AMA-WP-2026-001/manuscript.md` |
| Copy Word template (v1) | `cp templates/white-paper-v1.docx publications/AMA-WP-2026-001/white-paper.docx` |
| Copy PDF template (v1) | `cp templates/white-paper-v1.pdf publications/AMA-WP-2026-001/white-paper.pdf` |
| Submit PR | `gh pr create --repo AM-Analytica/research-publications --base main --head <branch> --title "feat(WP-NNN): title"` |

## Required Outputs Per Publication

Every published white paper MUST produce three output files in its publication subdirectory:

1. **`manuscript.md`** — Markdown source. The canonical, editable source of record.
2. **`white-paper.docx`** — Word document. Copied from `templates/white-paper-v1.docx` and populated with the manuscript content. MUST follow ALL design guidelines in `standards/publication-style.md` — not just the text and section structure, but the full visual design: page layout (US Letter, margins 1.0"/1.0"/0.85"/0.80"), typography (Arial 23pt bold for headings, 12pt bold for subheadings, 10.5pt for body, 9pt for captions/references, 8pt for footer; Courier New 8.5pt for code), colors (Charcoal `#161616`, Body Text `#303030`, Caption Grey `#595959`), blank header, footer with `AM ANALYTICA / TECHNICAL WHITE PAPER` and page number, cover page layout, and code block styling (VS Code Dark+ theme, selectable text — never images).
3. **`white-paper.pdf`** — PDF document. Rendered from the Word document (preferred) or generated to match the same design spec. MUST follow ALL design guidelines in `standards/publication-style.md` — same page layout, margins, typography, colors, header, footer, cover page, and code block styling as the Word output. Use `templates/white-paper-v1.pdf` as the reference for what the PDF should look like.

### Design Guidelines (Must Follow — Not Optional)

The Word and PDF outputs are not just text documents — they must visually match the design template. The following design elements are mandatory:

- **Page size:** US Letter (8.5" × 11.0"), portrait
- **Margins:** Left 1.0", Right 1.0", Top 0.85", Bottom 0.80"
- **Typography:** Arial throughout — 23pt Bold Charcoal `#161616` for titles and section headings, 12pt Bold `#000000` for subheadings, 10.5pt Regular `#303030` for body text, 9pt Regular `#595959` for figure captions, 9pt Regular `#303030` for references, 8pt Regular `#595959` for footer; Courier New 8.5pt for code blocks
- **Colors:** Charcoal `#161616` (titles, headings), Body Text `#303030` (body, references), Caption Grey `#595959` (captions, footer), Subheading Black `#000000` (subheadings), Paper White `#FFFFFF` (background)
- **Header:** Intentionally blank (no running header on any page)
- **Footer:** `AM ANALYTICA / TECHNICAL WHITE PAPER` left-aligned, page number right-aligned at tab stop 9360 twips (6.5")
- **Cover page:** Metadata line (`TECHNICAL WHITE PAPER / [MONTH YEAR]`), title, subtitle, authors (`[Author] & [Co-author]`), company line (`AM Analytica Inc. | amanalytica.com`), contact line (`info@amanalytica.com`), thesis, status line
- **Code blocks:** VS Code Dark+ theme — background `#1E1E1E`, foreground `#D4D4D4`, syntax-highlighted (keywords `#569CD6`, strings `#CE9178`, comments `#6A9955`, variables `#9CDCFE`, functions `#DCDCAA`, numbers `#B5CEA8`). Must be selectable text, never images.
- **Diagrams:** SVG or vector format, Impact Yellow `#F2D64B` accents (max 20% of diagram), Charcoal `#161616` borders, dashed borders for planned components (per `standards/diagram-standards.md`)

See `standards/publication-style.md` for the complete specification and `templates/white-paper-v1.docx` / `templates/white-paper-v1.pdf` as the reference templates.

## Procedure

### Phase 1 — Setup

1. **Clone and read** the repo. Start with this file (SKILL-AGENTIC-RESEARCH-PUBLICATION.md), then `registry.yaml`, then the relevant standards files.
2. **Create a feature branch** from `main`: `git checkout -b feat/AMA-WP-2026-NNN-short-topic`. No direct `main` commits (POL-GIT-001).
3. **Create the publication directory**: `mkdir publications/AMA-WP-YYYY-NNN`. Copy `templates/publication.yaml`, `templates/white-paper.md`, `templates/white-paper-v1.docx` (as `white-paper.docx`), and `templates/white-paper-v1.pdf` (as `white-paper.pdf`) into it.
4. **Fill in metadata** in `publication.yaml`: set `publication_id` (format `AMA-WP-YYYY-NNN`), `title`, `subtitle`, `authors` (with LinkedIn URLs), `status: draft`, `version: 0.1.0`, `abstract`, `keywords`. The title and abstract may be rough at this stage — they will be finalized after all sections are written.

**Completion criteria:** Branch created. Publication directory with all template files. Metadata filled in (rough). `status: draft`.

### Phase 2 — Section-by-Section Drafting (Iterative)

The manuscript is written **one section at a time** in an iterative human-in-the-loop cycle. This conserves tokens, catches direction issues early, and ensures each section builds on approved prior sections.

#### Section Writing Order

Write sections in this order (not sequential by number — the executive summary and conclusion depend on the body):

| Order | Section | Rationale |
|---|---|---|
| 1 | 02 / Background and problem statement | Establishes the problem context first |
| 2 | 03 / Related research and literature review | Builds on the problem, identifies the gap |
| 3 | 04 / Proposed approach and methodology | Defines the approach after the gap is clear |
| 4 | 05 / Technical architecture | Details the design after the approach is set |
| 5 | 06 / Evaluation and findings | Presents results after the architecture exists |
| 6 | 07 / Limitations and future work | Honest assessment after all claims are made |
| 7 | 09 / References | Finalized after all sections cite their sources |
| 8 | 01 / Executive summary | Written last — summarizes the complete paper |
| 9 | 08 / Conclusion | Written last — restates contribution in context |
| 10 | About AM Analytica | Boilerplate, minimal effort |

#### Per-Section Cycle (repeat for each section)

For each section in the order above, follow this cycle:

**Step A — Propose.** The agent drafts the section and presents it to the human for review. The draft must:
- Follow `standards/editorial-guidelines.md` (authoritative, vendor-neutral, evidence-backed)
- Cite every factual claim with `[N]` markers; add to the reference list as needed
- Label every capability as **conceptual**, **planned**, **implemented**, or **validated**
- Define abbreviations at first use
- Follow diagram standards (`standards/diagram-standards.md`) if the section includes figures
- Follow code formatting standards (`standards/code-formatting.md`) if the section includes code

**Step B — Human Review.** The human reviews the proposed section and provides one of:
- **Approve** — the section is accepted as-is (or with minor edits the agent applies)
- **Revise** — the human provides feedback; the agent revises and re-presents (return to Step A)
- **Reject and redirect** — the approach is fundamentally wrong; the human redirects the agent to start the section differently

**Step C — Ripple Check.** After the section is approved, the agent checks whether the new content requires changes to any **previously approved** section:
- Does the new section introduce a claim that contradicts or refines something in an earlier section?
- Does the new section reference a capability or component that was described differently before?
- Does the new section add citations that should also appear in an earlier section's text?
- Does the new section change the scope or framing such that the executive summary (when written) would need to account for it?

If the ripple check finds issues, the agent **proposes** the follow-up changes to the affected sections and presents them to the human for approval (same Step A → B cycle, but scoped to the delta).

If no issues are found, the agent states: "Ripple check: no changes needed to prior sections."

**Step D — Commit.** After the section is approved and ripple-checked:
- Update `manuscript.md` with the approved section content
- Commit with conventional commit format: `feat(WP-NNN): section NN — <short description>` (POL-GIT-002)
- Use the agent identity (POL-SEC-003)
- Do NOT generate Word/PDF outputs yet — those are produced after all sections are complete (Phase 3)

**Completion criteria for Phase 2:** All sections in the writing order are approved and committed. The manuscript is complete in Markdown. `manuscript.md` contains all approved sections.

### Phase 3 — Generate Outputs and Self-Review

After all sections are written and approved:

5. **Run self-review (4 stages)** from `workflows/publication-review.md` using `templates/publication-review.md` as the checklist:
   - **Technical Review** — verify technical accuracy, architecture matches design, capability labels correct, code examples syntactically valid.
   - **Citation Verification** — verify every `[N]` has a reference entry and vice versa. Check all URLs/DOIs resolve. Confirm each source supports the claim it's cited for.
   - **Editorial Review** — check all 9 editorial principles: authoritative tone, vendor-neutral language, evidence-backed claims, fact/hypothesis/recommendation separation, no fabricated content, explicit capability labels, limitations disclosed, consistent terminology, human review gate.
   - **Formatting** — verify template applied correctly, typography matches `standards/publication-style.md`, code blocks are selectable text, figures are SVG/vector, `publication.yaml` is complete and valid.

6. **Fix any review findings** and re-run the failed stage until it passes.

7. **Generate Word document**: Populate `white-paper.docx` from the completed manuscript. MUST follow ALL design guidelines in `standards/publication-style.md` — page layout (US Letter, margins), typography (Arial fonts at specified sizes/weights/colors), header (blank), footer (`AM ANALYTICA / TECHNICAL WHITE PAPER` + page number), cover page (metadata line through status line), and code blocks (VS Code Dark+ theme, selectable text — never images). Use `templates/white-paper-v1.docx` as the base template.

8. **Generate PDF document**: Render `white-paper.pdf` from the Word document (preferred) or generate to match the same design spec. MUST follow ALL design guidelines in `standards/publication-style.md` — same page layout, margins, typography, colors, header, footer, cover page, and code block styling as the Word output. Use `templates/white-paper-v1.pdf` as the reference for the expected PDF output.

**Completion criteria:** All 4 review stages pass. Word and PDF outputs generated and visually consistent with the template design.

### Phase 4 — Submit for Human Approval

9. **Update metadata**: set `status: in-review` in `publication.yaml`. An AI agent may only set `draft` or `in-review` — never `approved` or `published`.
10. **Update registry**: add the publication entry to `registry.yaml` under `publications:`.
11. **Update publication index**: add a row to `publications/README.md` with the white paper title, publication ID, status, and a link to the subdirectory.
12. **Commit** with conventional commit format: `feat(WP-NNN): finalize manuscript and outputs` with milestone footer. Use the agent identity (POL-SEC-003). Include `manuscript.md`, `white-paper.docx`, `white-paper.pdf`, and `publication.yaml` in the commit.
13. **Push and create a PR**: `gh pr create --repo AM-Analytica/research-publications --base main --head <branch>`. The PR body should summarize the publication, list review results, and note any limitations.
14. **Stop**. Do not merge the PR. Do not set status to `approved` or `published`. Only a human may approve and merge (POL-GIT-004, POL-GIT-005).

**Completion criteria:** PR is open. Status is `in-review`. Agent has not merged or self-approved.

### Phase 4 — Human Actions (Not Performed by AI Agent)

These steps are performed by a human after reviewing the PR:

- Review the PR and verify the review reports.
- Squash merge to `main` (POL-GIT-005).
- Set `status: approved` then `status: published` in `publication.yaml`.
- Set `publication_date` to the release date.
- Create an annotated Git tag: `git tag -a v{MAJOR}.{MINOR}.{PATCH} <merge-sha> -m "..."` and push it (POL-GIT-006).
- Record the tag in `CHANGELOG.md`.

## Author Details

- **Author 1:** Anupam Mahapatra — LinkedIn: `https://www.linkedin.com/in/anupammahapatra`
- **Author 2 (co-author):** Mona Lisa Senapati — LinkedIn: `https://www.linkedin.com/in/monalisa-senapati`
- **Publisher:** AM Analytica Inc. | `amanalytica.com` | `info@amanalytica.com`
- Both authors are typically listed unless the user specifies otherwise.

## Brand Palette (for diagrams and visual identity)

| Name | Hex | Usage |
|---|---|---|
| Impact Yellow | `#F2D64B` | Important components, flows, accents (max 20% of diagram) |
| Charcoal | `#161616` | Titles, headings, diagram labels/borders |
| Body Text | `#303030` | Body text, references |
| Paper White | `#FFFFFF` | Page background |
| Caption Grey | `#595959` | Figure captions, arrow labels, footer |

## Typography (from Word template)

| Element | Font | Size | Weight | Color |
|---|---|---|---|---|
| Title / Section headings | Arial | 23 pt | Bold | `#161616` |
| Subheadings | Arial | 12 pt | Bold | `#000000` |
| Body text | Arial | 10.5 pt | Regular | `#303030` |
| Code blocks | Courier New | 8.5 pt | Regular | `#D4D4D4` on `#1E1E1E` |
| Figure captions | Arial | 9 pt | Regular | `#595959` |
| References | Arial | 9 pt | Regular | `#303030` |
| Footer | Arial | 8 pt | Regular | `#595959` |

## Citation Format

IEEE-inspired numbered citations:
```
[1] Author or Organization. Title. Year. DOI or URL.
```
- In-text: `[1]`, `[2]`, numbered sequentially by first appearance.
- Multiple: `[1], [2]` or `[1]–[3]` for ranges.
- Every URL/DOI must resolve. Never fabricate authors, titles, or DOIs.
- Place marker after the claim, before the period: `... as shown in prior work [1].`

## Governance Rules (Must Follow)

| Policy | Rule |
|---|---|
| POL-GIT-001 | No direct `main` commits — use feature branches |
| POL-GIT-002 | Conventional commits: `feat(WP-NNN): subject` with milestone footer |
| POL-GIT-004 | PR for human review — agent must not self-approve or self-merge |
| POL-GIT-005 | Squash merge by humans only |
| POL-GIT-006 | Annotated Git tags on merged commits |
| POL-SEC-003 | Agent commits as `anton-amanalytica`, never under a human identity |

## Pitfalls

1. **Fabricated citations** — the #1 risk. Never invent authors, DOIs, or URLs. If a claim can't be sourced, label it as the author's analysis or hypothesis.
2. **"Validated" vs "implemented"** — don't label a capability as "validated" unless a human has reviewed and approved it. Use "implemented" for built-but-unreviewed work.
3. **Orphan duplicate files** — don't leave duplicate copies of templates in the repo. One canonical copy per file.
4. **Missing v1.0.0 tag** — the M1 merge tag was never created. If the user asks about releases, flag this.
5. **ai-engineering-playbook repo is 404** — referenced throughout but not publicly accessible. If an agent needs the full policy text, it may be unavailable. Work from the policies summarized in this file.
6. **GitHub push auth on Windows** — `git push` may hang with 401 if the token is embedded in the remote URL. Use `gh auth setup-git` first, or `git credential approve` with the token, then push with a clean remote URL.
7. **File paths on Windows** — Python rejects MSYS `/c/Users/...` paths. Use `C:/Users/...` forward-slash format for all Python and native tool invocations.

## Verification Checklist

Before submitting the PR, verify:

- [ ] All 11 sections present with substantive content
- [ ] Every `[N]` citation has a matching reference entry
- [ ] Every reference entry has at least one in-text citation
- [ ] All URLs/DOIs resolve (verified with a web fetch tool)
- [ ] No fabricated citations, authors, or DOIs
- [ ] Every capability labeled as conceptual / planned / implemented / validated
- [ ] Limitations section discloses assumptions and constraints
- [ ] Abbreviations defined at first use
- [ ] `publication.yaml` is complete, valid, and `status: in-review`
- [ ] Publication added to `registry.yaml` under `publications:`
- [ ] Publication added to `publications/README.md` index table with title, ID, status, and subdirectory link
- [ ] `white-paper.docx` generated and follows the design template (margins, fonts, colors, cover page, footer, code blocks as selectable text)
- [ ] `white-paper.pdf` generated and matches the Word document's design
- [ ] Commit uses conventional commit format with milestone footer
- [ ] Commit includes `manuscript.md`, `white-paper.docx`, `white-paper.pdf`, and `publication.yaml`
- [ ] Commit author is `anton-amanalytica` (POL-SEC-003)
- [ ] PR is open and NOT merged by the agent
