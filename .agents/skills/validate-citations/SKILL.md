---
name: validate-citations
description: >
  Verify citations in a manuscript against the citation standards. Check every [N] in-text marker maps to a References entry and every entry has at least one in-text citation, confirm every URL/DOI resolves, detect fabricated citations, and confirm each source supports its claim. Produces a pass, fail, or conditional-pass verification report. Intended for the citation verification checklist stage of the publication-review.md template.
license: Proprietary
---

# Validate Citations

Verify that every citation in a research manuscript conforms to the publication's citation standards before the manuscript enters final review.

## Prerequisites

- The full citation format specification lives in `standards/citation-standards.md`. Load it before running this skill; the rules below reference but do not restate it.
- The `publication-review.md` template in `templates/` includes a citation verification checklist stage. Use that template's checklist section as the report scaffolding when one is present in the working directory.

## Required Input

A single manuscript file, `manuscript.md`, containing:

- **In-text citation markers** in IEEE-inspired numbered form: `[1]`, `[2]`, `[3]`, … numbered sequentially in order of first appearance.
- A **References section** (heading `## References` or `# References`) listing every cited source. Each entry follows the form:

  `[N] Author or Organization. Title. Year. DOI or URL.`

  where `N` matches the in-text marker, `Author or Organization` is the credited party, `Title` is the work's title, `Year` is the publication year, and the final field is a DOI (preferred) or resolvable URL.

If either the in-text markers or the References section is missing, stop and report the error — do not proceed to verification.

## Verification Workflow

Run the checks below in order. A failure in an earlier check does not excuse later checks; collect all findings before emitting the report.

### 1. Marker ↔ Reference Mapping

1. Extract every in-text marker `[N]` from the manuscript body in order of first appearance.
2. Confirm the sequence is **1, 2, 3, …** with no gaps and no duplicates. Renumbering is out of scope — flag the error instead.
3. For each marker `[N]`, confirm a matching `## References` entry beginning with `[N]` exists.
4. For each References entry `[N]`, confirm at least one in-text citation `[N]` appears in the body. Entries with no in-text citation are **orphan references** — flag them.

Outcomes:

- Every marker has a reference entry, and every entry has a marker → **mapping OK**.
- Any marker lacks an entry, or any entry lacks a marker → **mapping FAIL**.

### 2. Citation Format

1. Parse each References entry against the format:

   `[N] Author or Organization. Title. Year. DOI or URL.`

2. Confirm every field is present and non-empty.
3. Confirm `Year` is a four-digit value consistent with the source's publication date.
4. Confirm the final field is a DOI (starts with `10.` and resolvable via `https://doi.org/<doi>`) **or** a resolvable HTTP(S) URL.

Deviations from `standards/citation-standards.md` → **format FAIL**.

### 3. URL / DOI Resolution

1. Collect every URL and DOI from the References section.
2. For DOIs, resolve `https://doi.org/<doi>` and confirm a 2xx or 3xx final status.
3. For URLs, issue an HTTP GET (following redirects) and confirm a 2xx final status. Treat 401/403 as "resolves but paywalled" — conditional pass, not fail.
4. A timeout or DNS failure after two retries → **resolution FAIL** for that entry.

### 4. Fabricated-Citation Detection

1. For each reference, retrieve the source (landing page, metadata, or full text where accessible) using the resolved URL/DOI.
2. Confirm the source's title, author/organization, and year match the References entry. Material mismatch → **fabrication FAIL**.
3. Confirm the source exists in at least one independent index (publisher site, DOI registry, archive) beyond the manuscript itself. A source that appears **only** in the manuscript → **fabrication FAIL**.
4. Never invent or substitute a citation to pass this check. If a source cannot be retrieved, mark it **unverified** and report — do not fill the gap with a guessed reference.

### 5. Claim Support

1. For each in-text citation `[N]`, locate the surrounding sentence(s) and identify the factual claim it is meant to support.
2. Retrieve the cited source and confirm it actually states or supports the claim.
3. A claim the source does not support → **support FAIL** for that entry. A claim the source contradicts → **support FAIL** and flag for editorial review.
4. Where the source is paywalled or otherwise unretrievable, mark **unverified** — do not assert support on assumption.

## Expected Output

Produce a **Citation Verification Report** with the overall status on the first line:

- `PASS` — every check passed; citations are clean.
- `FAIL` — one or more hard checks failed (mapping, format, resolution, fabrication, or claim support).
- `CONDITIONAL-PASS` — all hard checks passed but one or more sources are paywalled or otherwise **unverified**; list them and the reason.

### Report structure

```
# Citation Verification Report

Overall status: PASS | FAIL | CONDITIONAL-PASS
Manuscript: <filename>
Citations checked: <count> markers, <count> references

## Marker ↔ Reference Mapping
- <OK | list of mismatches and orphan references>

## Citation Format
- <OK | list of format deviations, one per reference>

## URL / DOI Resolution
- <OK | list of failures, one per reference, with status code or error>

## Fabricated-Citation Detection
- <OK | list of unverified or fabricated entries>

## Claim Support
- <OK | list of unsupported or unverified claims, with the in-text marker>

## Summary
- <one-paragraph plain-language summary of findings>
```

When a `publication-review.md` template is present in the working directory, map the report sections onto its citation verification checklist stage rather than emitting the report standalone.

## Acceptance Criteria

The verification is complete when **all** of the following hold:

1. Every in-text marker `[1]…[N]` has a corresponding References entry with no gaps in the sequence.
2. Every References entry has at least one in-text citation (no orphan references).
3. Every entry conforms to the format in `standards/citation-standards.md`.
4. Every DOI resolves via `https://doi.org/<doi>`; every URL returns a 2xx final status (paywalled 401/403 → conditional).
5. No reference is fabricated — each source is independently retrievable and its metadata matches the entry.
6. Every in-text citation's surrounding claim is supported by (or at least not contradicted by) its source.
7. The report's overall status matches the underlying findings: PASS only when all hard checks pass with no unverified items; CONDITIONAL-PASS when unverified items remain; FAIL when any hard check fails.
8. No citation was invented, renumbered, or silently corrected to pass a check.

## Error Handling

- **Missing manuscript file** → halt, report `INPUT ERROR: manuscript.md not found`. Do not fabricate a placeholder.
- **Missing References section** → halt, report `INPUT ERROR: no References section found`.
- **Malformed reference entry** → record under Citation Format, continue checking the remaining entries.
- **Network / DOI resolution failure** → retry twice, then record as `unverified` with the error. Mark the report CONDITIONAL-PASS (or FAIL if no other source confirms the claim). Never mark a broken link as resolved.
- **Source paywalled or login-gated** → mark `unverified (paywalled)`; do not guess the content. CONDITIONAL-PASS unless another check fails.
- **Ambiguous claim-to-source mapping** → flag for editorial review; report the marker, the claim, and the reason.
- **Template (`publication-review.md`) missing** → emit the standalone report above; note in the summary that no template was found.
- **Any unexpected exception** → capture the message, record under the relevant section, and continue remaining checks where possible. Never abort the whole run on a single entry's error.