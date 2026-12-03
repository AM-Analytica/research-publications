# Diagram Standards

> Standards for technical illustrations in AM Analytica publications — architecture diagrams, flowcharts, sequence diagrams, and data flow visualizations.

## Design Principles

### 1. Minimalist, Monochromatic Design

- Use a restrained palette: white or light grey nodes, charcoal labels, and Impact Yellow (`#F2D64B`) accents.
- Avoid decorative elements, gradients, shadows, or 3D effects.
- Prioritize clarity over visual interest.

### 2. Impact Yellow for Important Components and Flows

- Use Impact Yellow (`#F2D64B`) to highlight:
  - The primary component or flow being discussed.
  - The novel or key contribution of the publication.
  - Active or emphasized paths in a process diagram.
- Use sparingly — no more than 20% of diagram elements should be yellow.

### 3. Solid Borders for Existing Components

- Components that are implemented and validated use **solid borders**.
- Border color: Charcoal (`#161616`).
- Border width: 1.5 px (SVG) or 1 pt (print).

### 4. Dashed Borders for Planned Components

- Components that are planned but not yet implemented use **dashed borders**.
- Border color: Charcoal (`#161616`) at 60% opacity (`#16161699`).
- Dash pattern: `4,4` (4 px dash, 4 px gap).
- Dashed borders must be accompanied by a legend entry: "Dashed = planned".

### 5. Clearly Labelled Directional Arrows

- Every arrow must have a clear direction (arrowhead at the destination).
- Label data flows and dependencies with descriptive text: "request", "response", "config", "events".
- Arrow labels use Arial 9 pt, color `#595959` (same as figure captions).
- Do not use unlabeled arrows in architecture diagrams.

### 6. Consistent Typography and Spacing

- Node labels: Arial 10 pt, Charcoal (`#161616`).
- Arrow labels: Arial 9 pt, grey (`#595959`).
- Figure captions: Arial 9 pt, grey (`#595959`) — per `standards/publication-style.md`.
- Maintain uniform spacing between nodes (minimum 24 px / 18 pt).
- Align nodes to a grid where possible.

### 7. Numbered Figures and Descriptive Captions

- Every figure must be numbered: "Figure 1.", "Figure 2.", etc.
- Captions must be descriptive: "Figure 1. Request flow between the ingestion service and the processing pipeline."
- Captions must state the source if the figure is adapted from another publication.
- Figures are numbered sequentially within the publication, not per section.

### 8. SVG as the Preferred Vector Format

- SVG is the preferred format for all diagrams.
- SVGs scale without quality loss and support hyperlinks and interactive elements.
- For PDF publications, embed SVG directly or convert to vector PDF.
- Do not use raster images (PNG, JPEG) for line diagrams — they pixelate when scaled.

### 9. Static Diagrams for PDF Publications

- PDF publications use static (non-animated) SVG or vector graphics.
- All information must be readable in a static, printed rendering.
- Do not rely on hover states, tooltips, or interactivity in print.

### 10. Animated SVG for Website Publications (Optional)

- Animated SVG diagrams may be used in website publications to show:
  - Data flow over time.
  - Step-by-step process progression.
  - Before/after state transitions.
- Animations must be subtle and purposeful — not decorative.

### 11. Reduced-Motion Accessibility Support

- All animated SVG diagrams must respect the `prefers-reduced-motion` media query:

```css
@media (prefers-reduced-motion: reduce) {
  * {
    animation: none !important;
    transition: none !important;
  }
}
```

- Animated diagrams must degrade gracefully to a static state when motion is reduced.
- The publication must function fully without animation — animation enhances, never replaces, the static diagram.

## Capability Representation

Diagrams must not imply that planned capabilities have already been implemented:

- Use **solid borders** for existing/validated components only.
- Use **dashed borders** for planned/conceptual components.
- Include a legend distinguishing "existing" from "planned".
- If a diagram shows only planned components, label it: "Proposed architecture — not yet implemented."

## Color Reference

| Element | Color | Hex |
|---|---|---|
| Impact Yellow accent | `#F2D64B` | Important components, active flows |
| Charcoal labels | `#161616` | Node text, borders |
| Caption grey | `#595959` | Arrow labels, figure captions |
| Paper White background | `#FFFFFF` | Diagram background |
| Light grey nodes | `#F5F5F5` | Secondary nodes (optional) |