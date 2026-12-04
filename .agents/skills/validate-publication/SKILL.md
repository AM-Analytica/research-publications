---
name: validate-publication
description: Run the 4-stage review process (technical, citation, editorial, formatting) on a draft research-publications manuscript and produce a pass/conditional-pass/fail report with acceptance criteria and error handling.
license: Proprietary
---

# Validate Publication

Run the 4-stage review process on a draft manuscript and produce a completed review report.

## When to Use

- A draft manuscript exists at the repository working path (e.g. `manuscript.md`).
- The manuscript's `publication.yaml` entry has `status: in-review`.
- You need to gate the manuscript for publication readiness.

## Required Input

| Input | Path / Source | Requirement |
|-------|---------------|-------------|
| Draft manuscript | `manuscript.md` (working path) | Must exist; referenced from `publication.yaml` |
| Publication manifest | `publication.yaml` | Must contain a record with `status: in-review` for this manuscript |
| Review checklist template | `templates/publication-review.md` | Loaded before starting Stage 1 |
| Detailed review workflow | `workflows/publication-review.md` | Loaded before starting Stage 1 |

**Precondition check:** Before any stage, confirm the manifest entry's `status` is `in-review`.
If it is `draft`, `published`, or missing, stop and report the precondition failure — do not
begin the review.

## 4-Stage Review Workflow

Load `templates/publication-review.md` and `workflows/publication-review.md` first. The
template is the checklist you fill in; the workflow file is the authoritative step-by-step
procedure for each stage. Run stages in order; a hard failure in an earlier stage short-circuits
later stages per the error-handling rules.

### Stage 1 — Technical Review

Verify the manuscript is technically sound before checking prose.

1. **Technical accuracy** — claims about systems, protocols, and data flows are correct.
2. **Architecture matches design** — any described architecture matches the project design
   record (e.g. `design.md` / architecture notes), or discrepancies are explicitly called out.
3. **Capability labels correct** — every capability label matches the label taxonomy in
   `workflows/publication-review.md`; no invented labels.
4. **Code syntactically valid** — every fenced code block parses for its declared language.
   Use the language toolchain or a syntax checker (`node --check`, `python -m py_compile`,
   etc.) rather than eyeballing.

Record per-item pass / conditional-pass / fail in the checklist.

### Stage 2 — Citation Verification

Verify the citation graph is complete and truthful.

1. **Every `[N]` marker has a reference entry** — scan the manuscript body for `[N]` markers
   and confirm each resolves to an entry in the references section.
2. **Every reference entry is cited** — confirm no reference is orphaned (present in the list
   but never `[N]`-cited in the body).
3. **URLs and DOIs resolve** — HTTP-fetch each URL / DOI; record any that 4xx/5xx or time out.
   Treat a paywalled-but-resolving landing page as `conditional-pass`, not `fail`.
4. **No fabricated citations** — confirm each source genuinely exists at the stated venue /
   repository. A source that cannot be located at all is **fabricated**.
5. **Each source supports its claim** — read the cited passage and confirm it actually
   supports the sentence citing it; flag glib or contradicted citations as
   `conditional-pass` or `fail` per severity.

Record per-citation pass / conditional-pass / fail in the checklist.

### Stage 3 — Editorial Review

Check the 9 editorial principles. Each is a checklist item with pass / conditional-pass / fail.

1. **Authoritative** — tone and content reflect genuine expertise; no hedging filler or
   hand-waving.
2. **Vendor-neutral** — no undue promotion of a specific vendor; alternatives named where
   relevant.
3. **Evidence-backed** — substantive claims carry a citation or internal evidence reference.
4. **Facts / hypotheses / recommendations separated** — the three are clearly distinguished,
   not blended into a single ambiguous voice.
5. **No fabricated content** — no invented data, invented sources, invented benchmarks, or
   invented features. (Fabrication is also an immediate hard fail under Error Handling.)
6. **Explicit capability labels** — capabilities are labeled explicitly and consistently.
7. **Limitations disclosed** — known limits, caveats, and scope restrictions are stated.
8. **Consistent terminology** — the same term means the same thing throughout; no silent
   synonym drift.
9. **Human review gate** — the manuscript clearly marks a human-review step before
   publication; the gate is not bypassed.

Record per-principle pass / conditional-pass / fail in the checklist.

### Stage 4 — Formatting

Verify presentation standards so the manuscript renders cleanly.

1. **Template applied** — the manuscript uses the project template structure
   (`templates/white-paper.md` or equivalent); required sections present in the required order.
2. **Typography matches `publication-style.md`** — heading levels, emphasis, lists, dashes,
   and quotes follow the style file.
3. **Code blocks selectable** — fenced code blocks render as selectable text, not as images or
   flattened prose; language tags present.
4. **Figures are SVG / vector** — figures are inline SVG or reference a `.svg`/`.pdf` vector
   file; raster-only figures fail this item.
5. **`publication.yaml` complete and valid** — the manifest record for this manuscript has all
   required fields, valid values, and parses cleanly.

Record per-item pass / conditional-pass / fail in the checklist.

## Templates & Workflows

- **`templates/publication-review.md`** — the checklist template. Copy it into the review
  report location and fill each item; it defines the exact per-stage / per-item structure the
  output must follow.
- **`workflows/publication-review.md`** — the detailed, step-by-step review procedure for each
  stage. When a stage above says "per the workflow," this file is authoritative.

## Expected Output

A completed review report following `templates/publication-review.md`, containing:

- Manuscript identifier and manifest `status` at review start.
- Per-stage verdict: **pass** / **conditional-pass** / **fail**.
- Per-item verdict within each stage, with evidence (failed DOI, orphaned citation,
  unsupported claim, syntax error output, style deviation, etc.).
- An overall verdict derived from the per-stage verdicts.
- For `conditional-pass` items: a concrete remediation note the author can act on.
- For `fail` items: the specific problem and the file location / line where it occurs.

The report is written alongside the manuscript (e.g. `manuscript-review.md`) and the manifest
`status` is **not** advanced to `published` by this skill — that is the human gate.

## Acceptance Criteria

- **Pass** — all 4 stages pass with no `fail` items; `conditional-pass` items allowed only if
  the review notes them as non-blocking.
- **Conditional pass** — one or more stages have `conditional-pass` items; failures are
  documented for revision and the author is told exactly what to fix.
- **Fail** — any stage has a `fail` item that blocks publication; the report must enumerate
  each blocking failure with evidence and location.

**Publication cannot proceed** unless all 4 stages pass (with documented, non-blocking
`conditional-pass` notes). The human review gate — editorial principle 9 — must be cleared
before the manifest `status` advances to `published`.

## Error Handling

Stop the review immediately — do not continue to later stages or later items in the current
stage — when any of the following are detected:

1. **Fabricated citations** (Stage 2) — a cited source that does not exist, or a citation that
   contradicts the cited source's actual content. This is an immediate **fail** for the whole
   review; record the offending citation and stop.
2. **Fabricated content** (Stage 3, principle 5) — invented data, benchmarks, features, or
   sources anywhere in the manuscript. Immediate **fail**; record location and stop.
3. **Missing required input** — manuscript or `publication.yaml` absent, or manifest
   `status` not `in-review`. Stop before Stage 1 and report the precondition failure.

For all other failures (broken DOI, style deviation, orphaned reference, syntax error), record
the item as `fail` or `conditional-pass` per the per-stage rules and continue the review so
the author receives a single complete report listing every issue, rather than piecemeal runs.