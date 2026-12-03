# Publications

This directory contains published AM Analytica white papers and research publications.

## Convention

Each publication is stored in its own subdirectory:

```
publications/
├── AMA-WP-2026-001/          # Publication identifier as directory name
│   ├── publication.yaml      # Metadata (per standards/publication-metadata.md)
│   └── manuscript.md          # Full manuscript in Markdown
├── AMA-WP-2026-002/
│   ├── publication.yaml
│   └── manuscript.md
└── ...
```

## Current Publications

| ID | Title | Version | Status | Date |
|---|---|---|---|---|
| `AMA-WP-2026-001` | AI Engineering Playbook | 1.0.0 | Published | 2026-11-30 |

## Creating a New Publication

1. **Assign an identifier** — use the format `AMA-WP-YYYY-NNN` (see `standards/publication-metadata.md`).
2. **Create a subdirectory** — name it after the publication identifier.
3. **Copy the metadata template** — `cp templates/publication.yaml publications/<identifier>/publication.yaml`.
4. **Copy the manuscript template** — `cp templates/white-paper.md publications/<identifier>/manuscript.md`.
5. **Fill in the metadata** — set `publication_id`, `title`, `authors`, `status: draft`, and other fields.
6. **Write the manuscript** — follow `standards/editorial-guidelines.md` and the 11-section structure.
7. **Follow the workflows** — `workflows/research-and-drafting.md` → `workflows/publication-review.md` → `workflows/publication-release.md`.
8. **Update the registry** — add the publication to `registry.yaml` under `publications:`.

## Lifecycle

| State | Meaning | Set by |
|---|---|---|
| `draft` | In progress, not yet reviewed | AI agent or human |
| `in-review` | Submitted for review | AI agent or human |
| `approved` | Passed all reviews, ready to publish | Human only |
| `published` | Released to the public | Human only |
| `revised` | Updated after publication | Human only |
| `archived` | No longer current, retained for reference | Human only |

See `standards/publication-metadata.md` for the full lifecycle specification.