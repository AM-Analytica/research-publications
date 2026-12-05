# Publication Workflow — Flow Diagram

> This diagram shows the end-to-end flow from a user discovering this repository to producing a finished white paper. It covers two paths: (1) using the meta-prompt to design a publication request, and (2) executing the request against the repository to produce the final deliverables.

## End-to-End Flow

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         USER (Human)                                        │
│                                                                             │
│  Has a topic, idea, or business problem to turn into a white paper.         │
└──────────────────────────────┬──────────────────────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│  STEP 1 — DESIGN THE PUBLICATION REQUEST                                     │
│                                                                             │
│  Option A: Fill the template directly                                        │
│  ┌───────────────────────────────────────────────────────────────┐          │
│  │  Copy references/PUBLICATION-REQUEST-TEMPLATE.md              │          │
│  │  Fill in: title, thesis, content requirements,               │          │
│  │  research requirements, visuals, source material             │          │
│  │  → Produces: completed publication request prompt             │          │
│  └───────────────────────────────────────────────────────────────┘          │
│                                                                             │
│  Option B: Use the meta-prompt (ChatGPT, Claude, etc.)                      │
│  ┌───────────────────────────────┐    ┌───────────────────────────────┐    │
│  │  Give the LLM:                 │    │  LLM (ChatGPT / Claude)       │    │
│  │  • references/META-PROMPT.md   │───▶│                                │    │
│  │  • Your topic                  │    │  Designs a structured         │    │
│  │  • Your notes & requirements   │    │  publication request prompt  │    │
│  └───────────────────────────────┘    │  using the request template   │    │
│                                       │  structure                      │    │
│                                       └──────────────┬────────────────┘    │
│                                                      │                      │
│                                                      ▼                      │
│                                       ┌──────────────────────────────┐    │
│                                       │  Completed publication       │    │
│                                       │  request prompt              │    │
│                                       └──────────────┬──────────────┘    │
└──────────────────────────────────────────────────────┼──────────────────────┘
                                                      │
                                                      ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│  STEP 2 — EXECUTE (Hermes, Cursor, Codex, or any AI agent)                  │
│                                                                             │
│  The executing agent receives the completed publication request prompt      │
│  and consumes the repository.                                               │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────┐           │
│  │  2a. Clone & read the repo                                   │           │
│  │      • Read AGENTS.md (governance, skill discovery)          │           │
│  │      • Read registry.yaml (index of standards/templates)     │           │
│  │      • Discover .agents/skills/                              │           │
│  │      • Activate generate-whitepaper skill                    │           │
│  └──────────────────────────────┬──────────────────────────────┘           │
│                                 │                                          │
│                                 ▼                                          │
│  ┌─────────────────────────────────────────────────────────────┐           │
│  │  2b. Phase 1 — Setup                                         │           │
│  │      • Create feature branch (POL-GIT-001)                  │           │
│  │      • Copy templates into publications/<id>/               │           │
│  │      • Fill publication.yaml (status: draft)                 │           │
│  └──────────────────────────────┬──────────────────────────────┘           │
│                                 │                                          │
│                                 ▼                                          │
│  ┌─────────────────────────────────────────────────────────────┐           │
│  │  2c. Phase 2 — Section-by-Section Drafting (ITERATIVE)      │           │
│  │                                                              │           │
│  │  Write sections one at a time in this order:                 │           │
│  │  02 → 03 → 04 → 05 → 06 → 07 → 09 → 01 → 08 → About         │           │
│  │                                                              │           │
│  │  For EACH section, repeat this cycle:                       │           │
│  │                                                              │           │
│  │  ┌─────────────────────────────────────────────────────┐   │           │
│  │  │  Step A — PROPOSE                                     │   │           │
│  │  │  Agent drafts the section, presents to human          │   │           │
│  │  └───────────────────────┬─────────────────────────────┘   │           │
│  │                           │                                 │           │
│  │                           ▼                                 │           │
│  │  ┌─────────────────────────────────────────────────────┐   │           │
│  │  │  Step B — HUMAN REVIEW                                │   │           │
│  │  │                                                       │   │           │
│  │  │  ┌──────────┐  ┌──────────┐  ┌──────────────────┐   │   │           │
│  │  │  │ APPROVE  │  │ REVISE   │  │ REJECT & REDIRECT │   │   │           │
│  │  │  └────┬─────┘  └────┬─────┘  └────────┬─────────┘   │   │           │
│  │  │       │              │                 │              │   │           │
│  │  │       │    ◀─────────┘                 │              │   │           │
│  │  │       │    (revise & re-present)       │ (start over)  │   │           │
│  │  │       │                                │              │   │           │
│  │  └───────┼────────────────────────────────┼──────────────┘   │           │
│  │          │                                │                    │           │
│  │          │           ◀───────────────────┘                    │           │
│  │          ▼                                                     │           │
│  │  ┌─────────────────────────────────────────────────────┐   │           │
│  │  │  Step C — RIPPLE CHECK                                │   │           │
│  │  │  Does new content require changes to any              │   │           │
│  │  │  PREVIOUSLY APPROVED section?                         │   │           │
│  │  │                                                       │   │           │
│  │  │  YES → propose changes → human review (Step B)       │   │           │
│  │  │  NO  → "Ripple check: no changes needed"             │   │           │
│  │  └───────────────────────┬─────────────────────────────┘   │           │
│  │                           │                                 │           │
│  │                           ▼                                 │           │
│  │  ┌─────────────────────────────────────────────────────┐   │           │
│  │  │  Step D — COMMIT                                      │   │           │
│  │  │  Update manuscript.md with approved section           │   │           │
│  │  │  Commit (POL-GIT-002, POL-SEC-003)                    │   │           │
│  │  │  Do NOT generate Word/PDF yet                          │   │           │
│  │  └───────────────────────┬─────────────────────────────┘   │           │
│  │                           │                                 │           │
│  │                           ▼                                 │           │
│  │              ┌────────────────────────┐                    │           │
│  │              │  More sections?        │                    │           │
│  │              │  YES → next section    │                    │           │
│  │              │  NO  → Phase 3         │                    │           │
│  │              └────────────────────────┘                    │           │
│  └─────────────────────────────────────────────────────────────┘           │
│                                 │                                          │
│                                 ▼                                          │
│  ┌─────────────────────────────────────────────────────────────┐           │
│  │  2d. Phase 3 — Generate Outputs & Self-Review               │           │
│  │                                                              │           │
│  │  Run 4-stage self-review (validate-publication skill):      │           │
│  │                                                              │           │
│  │  Stage 1: Technical Review                                   │           │
│  │    Accuracy, architecture, capability labels, code valid    │           │
│  │    PASS? ── NO → fix → re-run                                │           │
│  │    PASS? ── YES ──▶                                          │           │
│  │                                                              │           │
│  │  Stage 2: Citation Verification (validate-citations skill)  │           │
│  │    [N] markers map to refs, URLs/DOIs resolve,             │           │
│  │    no fabricated citations, sources support claims         │           │
│  │    PASS? ── NO → fix → re-run                                │           │
│  │    PASS? ── YES ──▶                                          │           │
│  │                                                              │           │
│  │  Stage 3: Editorial Review                                   │           │
│  │    9 principles: authoritative, vendor-neutral,            │           │
│  │    evidence-backed, facts/hypotheses/recommendations,      │           │
│  │    no fabricated content, capability labels, limitations,  │           │
│  │    consistent terminology, human review gate                │           │
│  │    PASS? ── NO → fix → re-run                                │           │
│  │    PASS? ── YES ──▶                                          │           │
│  │                                                              │           │
│  │  Stage 4: Formatting                                          │           │
│  │    Template applied, typography matches standards,          │           │
│  │    code blocks selectable, figures SVG/vector,              │           │
│  │    publication.yaml complete and valid                       │           │
│  │    PASS? ── NO → fix → re-run                                │           │
│  │    PASS? ── YES ──▶                                          │           │
│  │                                                              │           │
│  │  All 4 stages PASS → Generate outputs:                       │           │
│  │    • Populate white-paper.docx from template                 │           │
│  │      (follows ALL design guidelines)                         │           │
│  │    • Render white-paper.pdf (matches Word design)            │           │
│  └──────────────────────────────┬──────────────────────────────┘           │
│                                 │                                          │
│                                 ▼                                          │
│  ┌─────────────────────────────────────────────────────────────┐           │
│  │  2e. Phase 4 — Submit for Human Approval                    │           │
│  │                                                              │           │
│  │  • Set status: in-review in publication.yaml                 │           │
│  │  • Update registry.yaml                                     │           │
│  │  • Update publications/README.md index table                │           │
│  │  • Commit (POL-GIT-002, POL-SEC-003)                        │           │
│  │  • Push & create PR                                         │           │
│  │  • STOP — do NOT merge (POL-GIT-004, POL-GIT-005)           │           │
│  └──────────────────────────────┬──────────────────────────────┘           │
└─────────────────────────────────┼────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│  STEP 3 — HUMAN APPROVAL & RELEASE (human only)                            │
│                                                                             │
│  ┌───────────────────────────────┐                                        │
│  │  Human reviews the PR          │                                        │
│  │  • Verify all 4 review stages   │                                        │
│  │  • Verify no fabricated content │                                        │
│  │  • Verify design compliance     │                                        │
│  └──────────────┬────────────────┘                                        │
│                  │                                                         │
│            ┌─────┴──────┐                                                  │
│            │ APPROVE?   │                                                  │
│            └─────┬──────┘                                                  │
│         NO ──────┼────── YES                                               │
│         │        │                                                          │
│         ▼        ▼                                                          │
│  Request      Squash merge to main (POL-GIT-005)                           │
│  changes      Set status: approved → published in publication.yaml          │
│               Set publication_date                                          │
│               Create annotated Git tag v{MAJOR}.{MINOR}.{PATCH} (POL-GIT-006) │
│               Record tag in CHANGELOG.md                                    │
│                  │                                                         │
│                  ▼                                                         │
│  ┌───────────────────────────────────────────────────────┐                 │
│  │  PUBLISHED                                              │                 │
│  │                                                         │                 │
│  │  Deliverables in publications/<id>/:                    │                 │
│  │    • manuscript.md    (Markdown source)                  │                 │
│  │    • white-paper.docx (Word, design-formatted)           │                 │
│  │    • white-paper.pdf  (PDF, matches Word design)         │                 │
│  │    • publication.yaml (metadata)                         │                 │
│  └───────────────────────────────────────────────────────┘                 │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Quick Reference: Review Cycles

| Cycle | Who | When | What Happens |
|---|---|---|---|
| **Section review** | Human | After each section draft (Phase 2, Step B) | Human approves, revises, or redirects the proposed section |
| **Ripple check** | Agent | After each section is approved (Phase 2, Step C) | Agent checks if new content requires changes to prior sections; if so, proposes changes for human review |
| **Technical review** | Agent (self-review) | After all sections complete (Phase 3, Stage 1) | Verify technical accuracy, architecture, capability labels, code validity |
| **Citation verification** | Agent (self-review) | After all sections complete (Phase 3, Stage 2) | Verify every [N] maps to a reference, URLs/DOIs resolve, no fabricated citations, sources support claims |
| **Editorial review** | Agent (self-review) | After all sections complete (Phase 3, Stage 3) | Check 9 editorial principles (authoritative, vendor-neutral, evidence-backed, etc.) |
| **Formatting review** | Agent (self-review) | After all sections complete (Phase 3, Stage 4) | Verify template, typography, code blocks, figures, metadata |
| **Human approval gate** | Human | After PR submission (Step 3) | Human reviews PR, verifies all stages passed, approves or requests changes |
| **Squash merge** | Human | After approval | Human squash-merges to main (POL-GIT-005), not the agent |

## Governance Gates

The agent MUST NOT:
- Skip any section review (Phase 2, Step B)
- Skip the ripple check (Phase 2, Step C)
- Skip any self-review stage (Phase 3)
- Set status to `approved` or `published` (human only)
- Merge the PR (POL-GIT-004, POL-GIT-005)
- Fabricate citations or validation results (POL-SEC-001)