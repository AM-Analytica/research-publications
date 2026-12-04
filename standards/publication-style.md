# Publication Style

> Standards for visual identity, page layout, margins, typography, headers, footers, and cover-page formatting for AM Analytica publications.

## Brand Palette

| Name | Hex | Usage |
|---|---|---|
| Impact Yellow | `#F2D64B` | Important components, flows, and accents in diagrams |
| Charcoal | `#161616` | Publication titles, section headings |
| Body Text | `#303030` | Body text, references, publication metadata |
| Paper White | `#FFFFFF` | Page background |

Machine-readable palette: `assets/branding/colors.yaml`.

## Page Layout

Extracted from the supplied Word template (`templates/white-paper-v1.docx`):

| Property | Value |
|---|---|
| Page size | US Letter (8.5" × 11.0") |
| Orientation | Portrait |
| Left margin | 1.0" |
| Right margin | 1.0" |
| Top margin | 0.85" |
| Bottom margin | 0.80" |
| Header distance | 0.05" from top edge |
| Footer distance | 0.40" from bottom edge |
| Gutter | 0 |

## Typography

All values extracted from and validated against the Word template style definitions.

| Element | Style | Font | Size | Weight | Color | Notes |
|---|---|---|---|---|---|---|
| Publication title | `Title` | Arial | 23 pt | Bold | `#161616` (Charcoal) | Cover page |
| Section headings | `Heading 1` | Arial | 23 pt | Bold | `#161616` (Charcoal) | Numbered: `01 /`, `02 /`, etc. |
| Subheadings | `Heading 2` | Arial | 12 pt | Bold | `#000000` | |
| Body text | `Normal` | Arial | 10.5 pt | Regular | `#303030` (Body Text) | Default paragraph style |
| Code blocks | `Code block` | Courier New | 8.5 pt | Regular | `#D4D4D4` | VS Code Dark+ foreground |
| Figure captions | `Caption` | Arial | 9 pt | Regular | `#595959` | |
| References | `Reference` | Arial | 9 pt | Regular | `#303030` (Body Text) | |
| Footer | `Footer` | Arial | 8 pt | Regular | `#595959` | Based on `Normal` |
| Publication metadata | `Publication metadata` | Arial | 9 pt | Regular | `#303030` (Body Text) | Cover page metadata line |

## Paragraph Spacing

| Style | Spacing Before | Spacing After | Line Spacing |
|---|---|---|---|
| Normal | 0 | 7 pt (140 twips) | 1.15x (283 twips) |
| Heading 1 | 24 pt (480 twips) | 7 pt (140 twips) | 1.15x (283 twips) |
| Heading 2 | 10 pt (200 twips) | 7 pt (140 twips) | 1.15x (283 twips) |
| Caption | 0 | 7 pt (140 twips) | 1.15x (283 twips) |
| Code block | 0 | 7 pt (140 twips) | 1.15x (283 twips) |
| Reference | 0 | 7 pt (140 twips) | 1.15x (283 twips) |
| Footer | 0 | 0 | Single (240 twips) |

## Header

- **Content:** Intentionally blank (single space, 5 pt).
- The header is empty for both cover page and body pages.
- No running header text is used.

## Footer

- **Content:** `AM ANALYTICA / TECHNICAL WHITE PAPER` left-aligned, with a right-aligned page number field (`PAGE`) at tab stop 9360 twips (6.5").
- **Font:** Arial, 8 pt, color `#595959` (grey).
- **Tab stop:** Right-aligned at 9360 twips from left margin.
- **Page numbering:** Automatic, starting from page 1. The `PAGE` field renders the current page number.

## Cover Page

The cover page contains the following elements in order:

1. **Metadata line** — `TECHNICAL WHITE PAPER / [MONTH YEAR]` (Publication metadata style).
2. **Title** — `[White paper title]` (Title style, 23 pt Arial Bold).
3. **Subtitle** — `[Subtitle describing the research contribution]` (Title style).
4. **Authors** — `[Author name] & [Co-author name]` (Heading 2 style).
5. **Company line** — `AM Analytica Inc. | amanalytica.com` (Normal style).
6. **Contact line** — `info@amanalytica.com` (Normal style).
7. **Thesis** — `[One-sentence thesis or key research proposition.]` (Normal style).
8. **Status line** — `[Publication status] • Version [1.0]` (Publication metadata style).

## Code Block Syntax Highlighting

The Word template embeds VS Code Dark+ color runs within code blocks:

| Token Type | Color | Hex |
|---|---|---|
| Variable | Light Blue | `#9CDCFE` |
| String | Orange | `#CE9178` |
| Keyword | Blue | `#569CD6` |
| Number | Light Green | `#B5CEA8` |
| Comment | Green | `#6A9955` |
| Function | Yellow | `#DCDCAA` |
| Default foreground | Light Grey | `#D4D4D4` |
| Background | Dark Grey | `#1E1E1E` |

See `standards/code-formatting.md` for the full code formatting standard.

## Template Discrepancy Notes

Where the supplied Word template differs from the initial specification, the template value is documented as authoritative:

- **Heading 2 color:** Template uses `#000000` (pure black); spec did not specify a color for subheadings. The template value is authoritative.
- **Section 3 title:** Template uses "Related research" (shorter form); spec says "Related research and literature review". Both forms are acceptable; the Markdown template uses the full spec form.
- **Section 4 title:** Template uses "Proposed approach" (shorter form); spec says "Proposed approach and methodology". Both forms are acceptable; the Markdown template uses the full spec form.
- **Publication metadata style:** Not listed in the spec typography table but present in the template (9 pt Arial, `#303030`). Documented here for completeness.