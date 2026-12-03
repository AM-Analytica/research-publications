# Code and Configuration Formatting

> Standards for presenting code examples and configuration snippets in AM Analytica publications.

## Theme: VS Code Dark+

All code examples use the VS Code Dark+ theme for consistent, readable syntax highlighting.

### Color Palette

```yaml
code_theme:
  name: vscode-dark-plus
  background: "#1E1E1E"
  foreground: "#D4D4D4"
  comment: "#6A9955"
  keyword: "#569CD6"
  string: "#CE9178"
  variable: "#9CDCFE"
  function: "#DCDCAA"
  number: "#B5CEA8"
```

| Token Type | Color | Hex |
|---|---|---|
| Background | Dark Grey | `#1E1E1E` |
| Default foreground | Light Grey | `#D4D4D4` |
| Comment | Green | `#6A9955` |
| Keyword | Blue | `#569CD6` |
| String | Orange | `#CE9178` |
| Variable | Light Blue | `#9CDCFE` |
| Function | Yellow | `#DCDCAA` |
| Number | Light Green | `#B5CEA8` |

## Typography

| Property | Value |
|---|---|
| Font | Courier New |
| Size | 8.5 pt |
| Weight | Regular |
| Foreground color | `#D4D4D4` |
| Background color | `#1E1E1E` |

## Supported Languages

The code formatting standard applies to all technical languages used in AM Analytica publications, including:

- Python
- YAML
- JSON
- Bash / Shell
- SQL
- Terraform
- TypeScript / JavaScript
- Go
- Rust
- HCL

## Presentation Requirements

### Selectable Text

Code examples must remain **selectable text** in generated documents whenever the format supports it:

- **Word (.docx):** Use the `Code block` style with formatted runs. Do not embed code as images.
- **PDF:** Generated from the Word/Markdown source. Code must be text, not rasterized.
- **HTML / Web:** Use `<pre><code>` blocks with `code_theme` classes. Do not use images.

### Code Block Format

- Each code block has a numbered label: "Listing 1.", "Listing 2.", etc.
- Labels use the Caption style (Arial 9 pt, `#595959`).
- Code blocks have a solid background (`#1E1E1E`) with light text (`#D4D4D4`).
- Line numbers are optional but must not interfere with text selection.

### Inline Code

- Short code references within body text use inline code formatting:
  - Font: Courier New, same size as body text (10.5 pt).
  - Background: `#1E1E1E` with `#D4D4D4` text, or monospace font with no background in print.
- Do not use inline code for more than one line — use a code block instead.

### YAML Configuration

YAML examples use the `code_theme` color palette with the following token mapping:

```yaml
# Comments are green
key: "string_value"     # keys are light blue, strings are orange
number: 42              # numbers are light green
boolean: true           # booleans are keywords (blue)
```

### No Screenshots of Code

- Never present code as a screenshot or raster image.
- Code must be editable, searchable, and copy-pasteable in the source document.
- If a screenshot is unavoidable (e.g., showing an IDE), the full code must also appear as a selectable code block.

## Syntax Highlighting in Word

The Word template (`templates/white-paper.docx`) includes the `Code block` style with VS Code Dark+ color runs. When adding code to a Word document:

1. Apply the `Code block` paragraph style.
2. Insert the code as plain text.
3. Apply color runs to syntax tokens using the palette above.
4. Add a caption line: `Listing N. [Description].` using the `Caption` style.