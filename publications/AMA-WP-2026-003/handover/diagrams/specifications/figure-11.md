# Figure 11 — Conceptual data relationships

Placement: Section 05. Suggested renderer: Mermaid ER.

## Semantic specification

Tenant owns Business; Business has BusinessFact, Intent, WebsitePage, AssessmentRun; EvidenceSource supports facts (many-to-many possible); run records SearchObservation and produces Recommendation/EvaluationResult; Intent evaluated by observation; observation has Citation; Recommendation has Approval and ChangeSet. Include tenant boundaries, competitor and provenance relationships.

## Attribution and maturity

Author concept. Status: proposed. No rendered asset supplied.

## Rendering acceptance

Use current repository theme and approved renderer; inspect print-size legibility, arrow direction, labels, clipping and layout; preserve editable source and caption; verify quantitative data against source before rendering.
