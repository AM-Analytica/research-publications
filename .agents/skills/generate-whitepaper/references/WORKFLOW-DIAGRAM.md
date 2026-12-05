# Publication Workflow — Flow Diagram

> This diagram shows the end-to-end flow from a user discovering this repository to producing a finished white paper. An SVG version is available at `workflow-diagram.svg`.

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
│  │  • Your notes & requirements   │    │  publication request prompt   │    │
│  └───────────────────────────────┘    └──────────────┬────────────────┘    │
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
│  ┌─────────────────────────────────────────────────────────────┐           │
│  │  2a. Clone & read the repo                                   │           │
│  │      • Read AGENTS.md (governance, skill discovery)          │           │
│  │      • Read registry.yaml (index of standards/templates)     │           │
│  │      • Discover .agents/skills/ → Activate generate-whitepaper│          │
│  └──────────────────────────────┬──────────────────────────────┘           │
│                                 │                                          │
│                                 ▼                                          │
│  ┌─────────────────────────────────────────────────────────────┐           │
│  │  2b. Phase 1 — Setup                                         │           │
│  │      • Create feature branch (POL-GIT-001)                  │           │
│  │      • Copy templates into publications/<id>/               │           │
│  │      • Fill publication.yaml (status: draft)                │           │
│  └──────────────────────────────┬──────────────────────────────┘           │
│                                 │                                          │
│                                 ▼                                          │
│  ┌─────────────────────────────────────────────────────────────┐           │
│  │  2c. Phase 2 — Section-by-Section Drafting (ITERATIVE)      │           │
│  │                                                              │           │
│  │  Write sections one at a time:                               │           │
│  │  02 → 03 → 04 → 05 → 06 → 07 → 09 → 01 → 08 → About         │           │
│  │                                                              │           │
│  │  For EACH section, repeat this cycle:                        │           │
│  │                                                              │           │
│  │  ┌─────────────────────────────────────────────────────┐   │           │
│  │  │  Step A — PROPOSE                                     │   │           │
│  │  │  Agent drafts the section, presents to human          │   │           │
│  │  └───────────────────────┬─────────────────────────────┘   │           │
│  │                           │                                 │           │
│  │                           ▼                                 │           │
│  │  ┌─────────────────────────────────────────────────────┐   │           │
│  │  │  Step B — HUMAN REVIEW                                │   │           │
│  │  │  ┌──────────┐  ┌──────────┐  ┌──────────────────┐   │   │           │
│  │  │  │ APPROVE  │  │ REVISE   │  │ REJECT & REDIRECT │   │   │           │
│  │  │  └────┬─────┘  └────┬─────┘  └────────┬─────────┘   │   │           │
│  │  │       │    ◀─────────┘                 │              │   │           │
│  │  │       │    (revise & re-present)       │ (start over)  │   │           │
│  │  └───────┼────────────────────────────────┼──────────────┘   │           │
│  │          ▼                                │                    │           │
│  │  ┌─────────────────────────────────────────────────────┐   │           │
│  │  │  Step C — RIPPLE CHECK                                │   │           │
│  │  │  Does new content require changes to prior sections? │   │           │
│  │  │  YES → propose changes → human review (Step B)       │   │           │
│  │  │  NO  → "Ripple check: no changes needed"             │   │           │
│  │  └───────────────────────┬─────────────────────────────┘   │           │
│  │                           ▼                                 │           │
│  │  ┌─────────────────────────────────────────────────────┐   │           │
│  │  │  Step D — COMMIT                                      │   │           │
│  │  │  Update manuscript.md → Commit (POL-GIT-002)         │   │           │
│  │  │  Do NOT generate Word/PDF yet                         │   │           │
│  │  └───────────────────────┬─────────────────────────────┘   │           │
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
│  │  Stage 1: Technical → Stage 2: Citations →                   │           │
│  │  Stage 3: Editorial → Stage 4: Formatting                    │           │
│  │  (each stage: PASS → next | FAIL → fix → re-run)            │           │
│  │                                                              │           │
│  │  All 4 pass → Generate Word (.docx) + PDF (.pdf)            │           │
│  └──────────────────────────────┬──────────────────────────────┘           │
│                                 │                                          │
│                                 ▼                                          │
│  ┌─────────────────────────────────────────────────────────────┐           │
│  │  2e. Phase 4 — Submit for Human Approval                    │           │
│  │  • status: in-review → update registry + index              │           │
│  │  • Commit → Push → Create PR → STOP (do NOT merge)          │           │
│  └──────────────────────────────┬──────────────────────────────┘           │
└─────────────────────────────────┼────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│  STEP 3 — HUMAN APPROVAL & RELEASE (human only)                            │
│                                                                             │
│  Human reviews PR → Approve?                                               │
│    NO → Request changes                                                     │
│    YES → Squash merge (POL-GIT-005) → Set status: published                │
│           → Create annotated Git tag (POL-GIT-006) → Record in CHANGELOG    │
│                                                                             │
│  ┌───────────────────────────────────────────────────────┐                 │
│  │  PUBLISHED — Deliverables in publications/<id>/:       │                 │
│  │    manuscript.md | white-paper.docx | white-paper.pdf   │                 │
│  │    publication.yaml                                     │                 │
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