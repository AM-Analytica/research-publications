# Citation Standards

> IEEE-inspired numbered citation format for AM Analytica publications.

## Format

Citations use sequentially numbered references with in-text markers.

### In-Text Citation Markers

- Use bracketed numbers: `[1]`, `[2]`, `[3]`.
- Citations are numbered sequentially in order of first appearance in the text.
- Multiple citations at the same point: `[1], [2]` or `[1]–[3]` for a range.
- Place the marker after the claim it supports, before the period: `... as demonstrated in prior work [1].`

### Reference List Format

Each reference in the References section follows this format:

```
[N] Author or Organization. Title. Year. DOI or URL.
```

**Fields:**

| Field | Requirement | Notes |
|---|---|---|
| Number | Required | Sequential, starting at [1] |
| Author or organization | Required | Full name; use "et al." for 4+ authors |
| Title | Required | Italicized or quoted per publication style |
| Year | Required when available | Publication year in brackets if no year |
| DOI or URL | Required | Prefer DOI; use stable URL if no DOI |

**Examples:**

```
[1] Google Cloud. Cloud Architecture Framework. 2024. https://cloud.google.com/architecture/framework.

[2] M. Armbrust et al. A View of Cloud Computing. Communications of the ACM. 2010. https://doi.org/10.1145/1721654.1721672.

[3] National Institute of Standards and Technology. The NIST Definition of Cloud Computing. 2011. https://doi.org/10.6028/NIST.SP.800-145.
```

## Hyperlinked References

In digital publications (website, PDF with hyperlinks):

- The DOI or URL must be a clickable hyperlink.
- Link text: the DOI or URL as written.
- Links must open in a new tab or the same tab — never in a popup that obscures the reference list.

In print publications:

- Include the DOI or URL as plain text. The reader must be able to locate the source manually.

## Verification Requirements

### Every Cited Source Must Exist

- Verify that each URL or DOI resolves to an active page before publication.
- Use `https://doi.org/` as the canonical form for DOIs.
- If a URL is behind a paywall, the DOI still must resolve to the landing page.

### Every Cited Source Must Support the Associated Claim

- Read or re-read the cited source before publication.
- Verify the source actually says what the citation claims it says.
- If the source has been updated since the citation was made, check whether the updated version still supports the claim.
- If the source no longer supports the claim, either update the citation or remove the claim.

### No Fabrication

- **Never fabricate a citation.** Do not invent authors, titles, DOIs, or URLs.
- **Never fabricate a benchmark or experimental result** and attribute it to a citation.
- If a claim cannot be sourced, label it as an observation or hypothesis per `standards/editorial-guidelines.md`.
- Unsourced claims are acceptable only when explicitly labeled as the author's analysis or opinion.

## Citation Integrity Checklist

Before submitting a publication for review, verify:

- [ ] All in-text markers `[N]` have a corresponding entry in the References section.
- [ ] All References entries have at least one in-text citation pointing to them.
- [ ] All DOIs resolve via `https://doi.org/`.
- [ ] All URLs are active and return the expected content.
- [ ] No citation has been fabricated.
- [ ] Each cited source supports the specific claim it is cited for.
- [ ] The reference numbering is sequential and consistent throughout.