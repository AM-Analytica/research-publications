# Publication Release Workflow

> Stage 3 of the publication lifecycle: Human Approval → Publication → Release Tagging.

## Overview

```
Human Approval → Publication → Release Tagging
```

This workflow releases an approved publication and creates a versioned release tag.

## Stage 3A — Human Approval

**Input:** Formatted manuscript with all review stages passed (`workflows/publication-review.md`).

**Output:** Approved publication on `main`.

**Responsibilities:**
- A human reviewer reviews the pull request.
- The human reviewer verifies that all review stages passed.
- The human reviewer verifies that no AI agent self-approved the PR.
- The human reviewer performs a **squash merge** to `main` (POL-GIT-005).
- The human reviewer confirms the merge commit SHA.

**Acceptance Criteria:**
- The PR is merged via squash merge (not merge commit or rebase merge).
- The merge was performed by a human, not an AI agent (POL-GIT-004).
- The merge commit SHA is recorded for release tagging.
- `publication.yaml` status is updated to `approved` by the human reviewer.

**Rules:**
- An AI agent MUST NOT merge the PR, regardless of CI status or apparent readiness (POL-GIT-004).
- An AI agent MUST NOT set the publication status to `approved` (per `standards/editorial-guidelines.md` §9).
- An AI agent MUST NOT approve its own PR or use admin privileges to bypass review (POL-GIT-004).

## Stage 3B — Publication

**Input:** Approved publication on `main`.

**Output:** Published publication.

**Responsibilities:**
- Update `publication.yaml` status to `published`.
- Set `publication_date` to the release date (ISO 8601 format).
- Place the publication in its subdirectory under `publications/`.
- Update `registry.yaml` with the publication entry.
- Publish to the intended channels (website, repository, etc.).

**Acceptance Criteria:**
- `publication.yaml` status is `published`.
- `publication_date` is set.
- The publication is accessible at its intended destination.
- `registry.yaml` reflects the new publication with its identifier and lifecycle state.

**Rules:**
- Only a human may set the status to `published` (per `standards/editorial-guidelines.md` §9).
- The publication must not be released until all review stages have passed and human approval is granted.

## Stage 3C — Release Tagging

**Input:** Published publication on `main`.

**Output:** Annotated Git tag on the merged commit.

**Responsibilities:**
- Pull the latest `main` to local after the squash merge.
- Identify the exact merge commit SHA using `git log -1 --format="%H"`.
- Verify the commit message and content match the expected milestone.
- Create an annotated Git tag: `git tag -a v{MAJOR}.{MINOR}.{PATCH} <commit-sha> -m "Milestone {version}: {description}"`.
- Push the tag to `origin`: `git push origin v{MAJOR}.{MINOR}.{PATCH}`.
- Record the verified SHA and tag in `CHANGELOG.md`.

**Acceptance Criteria:**
- The tag is annotated (not lightweight) — created with `git tag -a` (POL-GIT-006).
- The tag is created on the exact merged commit on `main`, not on the feature branch (POL-GIT-010).
- The tag is pushed to `origin` (POL-GIT-006).
- The tag uses semantic versioning: `v{MAJOR}.{MINOR}.{PATCH}` (POL-GIT-006).
- The tag is not overwritten or moved after creation (POL-GIT-008).
- The verified SHA is recorded in `CHANGELOG.md`.

## Revision Workflow

When a previously published publication is updated:

1. Create a new feature branch from `main`.
2. Make revisions following the same research, review, and release workflows.
3. Increment the `version` field in `publication.yaml` (semantic versioning).
4. Set status to `revised` after human approval.
5. Create a new annotated tag (e.g., `v1.0.1` for a patch, `v1.1.0` for a minor revision).
6. The publication identifier (`AMA-WP-YYYY-NNN`) remains stable across revisions.

## Archive Workflow

When a publication is no longer current:

1. A human sets the `publication.yaml` status to `archived`.
2. The publication remains in the repository for historical reference.
3. `registry.yaml` is updated to reflect the archived status.
4. No tag changes are required, but a CHANGELOG entry should document the archival.