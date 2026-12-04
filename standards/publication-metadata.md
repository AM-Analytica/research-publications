# Publication Metadata

> Machine-readable YAML metadata schema for AM Analytica publications.

## Schema

Every publication has a `publication.yaml` file in its subdirectory under `publications/`. The schema:

```yaml
publication_id: AMA-WP-YYYY-NNN
title: ""
subtitle: ""
publisher: AM Analytica Inc.
authors:
  - name: ""
    affiliation: AM Analytica Inc.
    linkedin: ""
publication_date: null
version: "0.1.0"
status: draft
category: technical-white-paper
abstract: ""
keywords: []
website: https://amanalytica.com
contact: info@amanalytica.com
```

## Field Reference

| Field | Type | Required | Description |
|---|---|---|---|
| `publication_id` | string | Yes | Unique identifier in format `AMA-WP-YYYY-NNN` |
| `title` | string | Yes | Full publication title |
| `subtitle` | string | No | Subtitle describing the research contribution |
| `publisher` | string | Yes | Always `AM Analytica Inc.` |
| `authors` | array | Yes | List of author objects |
| `authors[].name` | string | Yes | Author full name |
| `authors[].affiliation` | string | Yes | Author affiliation (default: `AM Analytica Inc.`) |
| `authors[].linkedin` | string | No | LinkedIn profile URL |
| `publication_date` | date or null | Yes | ISO 8601 date (`YYYY-MM-DD`) or `null` if unpublished |
| `version` | string | Yes | Semantic version (`MAJOR.MINOR.PATCH`) |
| `status` | string | Yes | Lifecycle state (see below) |
| `category` | string | Yes | Publication category |
| `abstract` | string | Yes | One-paragraph summary |
| `keywords` | array | Yes | List of keyword strings (may be empty) |
| `website` | string | Yes | Always `https://amanalytica.com` |
| `contact` | string | Yes | Always `info@amanalytica.com` |

## Publication Identifier

### Format

```
AMA-WP-YYYY-NNN
```

- `AMA` — AM Analytica (organization prefix)
- `WP` — White Paper (publication type)
- `YYYY` — year of initial publication
- `NNN` — zero-padded sequence number within the year (001, 002, ...)

### Rules

- Identifiers must be **unique** across all publications.
- Identifiers must remain **stable** across revisions — the identifier does not change when the version changes.
- The year reflects the **initial** publication year, not the revision year.
- Sequence numbers are assigned in order of publication within the calendar year.

### Examples

```
AMA-WP-2026-001    First white paper published in 2026
AMA-WP-2026-002    Second white paper published in 2026
AMA-WP-2027-001    First white paper published in 2027
```

## Lifecycle States

A publication moves through the following lifecycle states:

| State | Description | Set by |
|---|---|---|
| `draft` | Initial drafting in progress. Not yet ready for review. | AI agent or human |
| `in-review` | Submitted for technical, citation, and editorial review. | AI agent or human |
| `approved` | Passed all review stages. Ready for publication. | Human only |
| `published` | Released to the public (website, repository, etc.). | Human only |
| `revised` | A previously published publication has been updated. | Human only |
| `archived` | No longer current. Retained for historical reference. | Human only |

### Transition Rules

- An AI agent may set `status` to `draft` or `in-review` only.
- Only a human may set `status` to `approved`, `published`, `revised`, or `archived`.
- The `in-review` → `approved` transition requires completion of the 4-stage review (`.agents/skills/validate-publication/SKILL.md`).
- The `approved` → `published` transition requires human approval and release tagging per Git governance (POL-GIT-004, POL-GIT-005, POL-GIT-006).

## Category Values

| Category | Description |
|---|---|
| `technical-white-paper` | In-depth technical analysis or architecture document |
| `research-publication` | Original research with methodology and findings |
| `thought-leadership` | Opinion or perspective article for industry audiences |
| `case-study` | Real-world implementation or deployment analysis |

Additional categories may be added by amending this standard.

## Validation

A `publication.yaml` file is valid when:

1. All required fields are present and non-empty (except `publication_date` which may be `null`).
2. `publication_id` matches the format `AMA-WP-YYYY-NNN`.
3. `status` is one of the six lifecycle states.
4. `version` is a valid semantic version string.
5. `keywords` is a list (may be empty).
6. `authors` is a list with at least one entry.