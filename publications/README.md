# Publications

This directory contains published AM Analytica white papers and research publications.

## Publication Index

| ID | Title | Status | Version | Directory |
|---|---|---|---|---|
| [AMA-WP-2026-003](./AMA-WP-2026-003/) | Generative Engine Optimization in the Era of Agentic AI | In Review | 0.2.0-handover | [→](./AMA-WP-2026-003/) |

> When a new publication is added, append a row to this table with the publication ID, title, current status, version, and a link to the subdirectory. This index is the human-navigable table of contents — keep it current.

### Example row format

```
| [AMA-WP-2026-001](./AMA-WP-2026-001/) | A Vendor-Neutral Framework for AI-Assisted Research Publications | Published | 1.0.0 | [→](./AMA-WP-2026-001/) |
```

## Directory Convention

Each publication is stored in its own subdirectory:

```
publications/
├── README.md                     # This file — publication index
├── AMA-WP-2026-001/              # One subdirectory per publication
│   ├── publication.yaml         # Metadata (per standards/publication-metadata.md)
│   ├── manuscript.md             # Markdown source
│   ├── white-paper.docx          # Word output (formatted per design template)
│   └── white-paper.pdf           # PDF output (matches Word design)
├── AMA-WP-2026-002/
│   ├── publication.yaml
│   ├── manuscript.md
│   ├── white-paper.docx
│   └── white-paper.pdf
└── ...
```

## Creating a New Publication

1. **Assign an identifier** — use the format `AMA-WP-YYYY-NNN` (see `standards/publication-metadata.md`).
2. **Create a subdirectory** — name it after the publication identifier.
3. **Copy the metadata template** — `cp templates/publication.yaml publications/<identifier>/publication.yaml`.
4. **Copy the manuscript template** — `cp templates/white-paper.md publications/<identifier>/manuscript.md`.
5. **Copy the Word template** — `cp templates/white-paper-v1.docx publications/<identifier>/white-paper.docx`.
6. **Fill in the metadata** — set `publication_id`, `title`, `authors`, `status: draft`, and other fields.
7. **Write the manuscript** — follow `standards/editorial-guidelines.md` and the 11-section structure.
8. **Generate Word and PDF outputs** — populate `white-paper.docx` from the manuscript following ALL design guidelines in `standards/publication-style.md` (page layout, margins, typography, colors, header, footer, cover page, code blocks). Render `white-paper.pdf` from the Word document or use `templates/white-paper-v1.pdf` as the design reference.
9. **Follow the Agent Skills** — `.agents/skills/generate-whitepaper/SKILL.md` (drafting) → `.agents/skills/validate-publication/SKILL.md` (4-stage review) → human approval and release.
10. **Update the registry** — add the publication to `registry.yaml` under `publications:`.
11. **Update this index** — add a row to the Publication Index table above with the title, ID, status, and link.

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