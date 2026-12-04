---
name: build-publication
description: >-
  Generates Word (.docx) and PDF (.pdf) publication outputs from a completed,
  approved manuscript. Copies a versioned Word template, populates it from
  manuscript content, renders a matching PDF, and verifies both outputs conform
  to the AM Analytica white-paper design standard. Requires a finished
  manuscript.md with all sections written and approved.
license: Proprietary
---

# Build Publication

Renders a completed manuscript into final Word and PDF deliverables that match
the AM Analytica white-paper design standard.

## Prerequisites

- A **completed `manuscript.md`** in the project root with all sections
  written, reviewed, and approved. This skill does **not** draft or edit
  content — it consumes an already-finished manuscript.
- The `.agents/skills/build-publication/` directory present in the repository,
  containing:
  - `standards/publication-style.md` — full design specification
  - `templates/white-paper-v1.docx` — base Word template (versioned)
  - `templates/white-paper-v1.pdf` — PDF design reference

> Read `standards/publication-style.md` before building. It is the
> authoritative source for every layout, typography, color, header, footer,
> cover-page, code-block, and diagram decision summarized below.

## Inputs

| Name              | Type     | Required | Description                                         |
|------------------|----------|----------|-----------------------------------------------------|
| `manuscript.md`  | file     | yes      | Completed manuscript with all sections approved.   |
| Word template     | file     | yes      | `templates/white-paper-v1.docx` — versioned base.  |
| PDF reference     | file     | yes      | `templates/white-paper-v1.pdf` — visual reference.  |
| `publication-style.md` | file | yes     | Full design spec referenced by this skill.         |

The manuscript **must** contain, at minimum:

- Cover-page metadata (title, subtitle, authors, company, contact, thesis, status)
- All body sections written and approved
- References (if applicable)
- Captions for all figures and tables

## Workflow

### 1. Copy the versioned Word template

```bash
cp templates/white-paper-v1.docx publication/white-paper.docx
```

- Never modify the template in `templates/`.
- Always copy into the `publication/` subdirectory before populating.
- The template carries all style definitions: page size, margins, fonts,
  colors, headers, footers, cover-page layout, and code-block styling.

### 2. Populate the document from the manuscript

Open `publication/white-paper.docx` and write content from `manuscript.md`
into the styled placeholders:

1. **Cover page** — fill in metadata line, title, subtitle, authors, company,
   contact, thesis statement, and status from the manuscript front matter.
2. **Body sections** — for each section in the manuscript, map the content to
   the corresponding template heading style and body style. Subheadings use the
   subheading style. Paragraphs use the body style.
3. **Figures and tables** — insert images as vector/SVG where possible, with
   Impact Yellow (`#F2D64B`) accents and dashed borders for planned components.
4. **Captions** — apply the caption style to every figure and table caption.
5. **References** — apply the reference style to the bibliography.
6. **Code blocks** — apply the code-block style: Courier New 8.5pt, VS Code
   Dark+ theme (`#1E1E1E` background, `#D4D4D4` foreground), selectable text.

### 3. Render the PDF

Export `publication/white-paper.docx` to `publication/white-paper.pdf`.

The preferred method is LibreOffice headless conversion:

```bash
libreoffice --headless --convert-to pdf \
  --outdir publication \
  publication/white-paper.docx
```

> **Platform note:** LibreOffice may not be available on all systems
> (notably Windows without a separate install). If `libreoffice` or
> `soffice` is not on the `PATH`, use one of these fallbacks:
>
> - **Python + reportlab:** Render the manuscript content to PDF
>   directly using `reportlab` (pure Python, no native deps). See the
>   `gen_pdf.py` script used in the AMA-WP-2026-002 PR for a working
>   example.
> - **Python + weasyprint:** Render Markdown→HTML→PDF using
>   `weasyprint` (requires GTK/Pango native libs — may not work on
>   Windows).
> - **pandoc:** If pandoc is installed, `pandoc manuscript.md -o
>   white-paper.pdf` (requires a LaTeX engine for PDF output).
> - **Manual export:** Open the `.docx` in Word or LibreOffice and
>   export to PDF interactively.
>
> The rendered PDF must match the Word design regardless of method
> used.

- Open `templates/white-paper-v1.pdf` as the visual reference.
- The rendered PDF must match the Word design: same page layout, fonts,
  colors, header, footer, and cover page.

## Design Standard Summary

The full specification lives in `standards/publication-style.md`. The
following is a quick reference; **when in doubt, defer to the standard.**

### Page layout

- Page size: **US Letter** (8.5 × 11.0 in), portrait
- Margins (inches):
  - Left **1.0**, Right **1.0**, Top **0.85**, Bottom **0.80**

### Typography

| Element       | Font           | Size   | Weight | Color     |
|---------------|----------------|--------|--------|-----------|
| Headings      | Arial          | 23 pt  | bold   | `#161616` |
| Subheadings   | Arial          | 12 pt  | bold   | `#000000` |
| Body          | (body font)    | 10.5 pt| regular| `#303030` |
| Captions      | (body font)    | 9 pt   | regular| `#595959` |
| References    | (body font)    | 9 pt   | regular| `#303030` |
| Footer        | (body font)    | 8 pt   | regular| `#595959` |
| Code blocks   | Courier New    | 8.5 pt | regular| `#D4D4D4` on `#1E1E1E` |

### Header

Intentionally blank. No header content is rendered.

### Footer

- **Left:** `AM ANALYTICA / TECHNICAL WHITE PAPER`
- **Right:** page number

### Cover page

The cover page renders, in order:

1. Metadata line
2. Title
3. Subtitle
4. Authors
5. Company
6. Contact
7. Thesis
8. Status

All values are sourced from the manuscript front matter.

### Code blocks

- Font: Courier New 8.5 pt
- Theme: VS Code Dark+ — background `#1E1E1E`, foreground `#D4D4D4`
- Text must be **selectable** (real text, not rasterized images)
- Preserve all whitespace and indentation

### Diagrams

- Prefer SVG or vector formats
- Accent color: **Impact Yellow** `#F2D64B`
- Use dashed borders to indicate planned / not-yet-implemented components

## Expected Outputs

| File                         | Location      | Description                              |
|------------------------------|---------------|------------------------------------------|
| `white-paper.docx`           | `publication/` | Populated Word document from template.|
| `white-paper.pdf`            | `publication/` | Rendered PDF matching the Word design. |

Both files are written to the `publication/` subdirectory relative to the
project root.

## Acceptance Criteria

1. **Both files exist** in `publication/`:
   - `white-paper.docx`
   - `white-paper.pdf`
2. **Word follows the design template** — page size, margins, typography,
   colors, header, footer, and cover page all match
   `templates/white-paper-v1.docx` and `standards/publication-style.md`.
3. **PDF matches the Word design** — the rendered
   `white-paper.pdf` is visually consistent with `white-paper.docx` and with
   the reference `templates/white-paper-v1.pdf`.
4. **Code blocks are selectable text**, not images.
5. **Cover page** is complete with all metadata fields populated.

## Error Handling

- **Missing `manuscript.md`** — stop and report the path that was expected.
  Do not proceed with a partial or empty manuscript.
- **Missing template or standard** — if `templates/white-paper-v1.docx`,
  `templates/white-paper-v1.pdf`, or `standards/publication-style.md` is
  absent, stop and list every missing file.
- **Template copy failure** — if the copy from `templates/` to `publication/`
  fails, report the OS error and halt. Never write into `templates/`.
- **PDF render failure** — if `libreoffice` (or the configured converter)
  fails, capture its stderr, report it, and leave the `.docx` in place so the
  build can be retried.
- **Design mismatch** — if the rendered PDF visually diverges from the
  reference template in page layout, margins, fonts, colors, header, footer,
  or cover page, report the specific discrepancy and which standard section
  it violates.
- **Code block not selectable** — if code blocks render as images, re-export
  with real text. This is a hard failure.
- **Empty cover page** — if any required cover-page field is missing from the
  manuscript, report which fields are empty before rendering.

## Reference Files

- `standards/publication-style.md` — full design specification
- `templates/white-paper-v1.docx` — base Word template (versioned)
- `templates/white-paper-v1.pdf` — PDF design reference (versioned)