# Git and GitHub Governance Policies

> The key words **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT**, and **MAY** in this document are to be interpreted as described in [RFC 2119](https://www.ietf.org/rfc/rfc2119.txt).
>
> **MUST** and **MUST NOT** denote mandatory governance. **SHOULD** and **SHOULD NOT** denote recommended engineering practices. **MAY** denotes optional behavior.

---

## POL-GIT-001: Branch Protection — No Direct Main Development

**Classification:** Mandatory

Agents MUST NOT develop or push directly to `main`. All work MUST occur on dedicated feature branches created from the latest approved `main`.

- Before creating a feature branch, agents MUST inspect the repository status (`git status`) and ensure `main` is up to date with `origin/main`.
- Branch names SHOULD follow the convention `feat/<milestone>-<description>`, `fix/<description>`, or `docs/<description>`.
- Agents MUST preserve existing user changes — uncommitted work MUST NOT be discarded without confirmation.

**Compliance:** Behavioral. Verified through Git history. GitHub branch protection rules (configured by humans) provide technical enforcement.

---

## POL-GIT-002: Conventional Commits

**Classification:** Mandatory

Commits MUST use Conventional Commits with milestone identifiers where applicable. Commits MUST be atomic and meaningful.

**Format:**
```
<type>(<scope>): <subject>

[optional body]

[optional footer: Milestone: <milestone-id>]
```

**Types:** `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `ci`, `build`

- One logical change per commit — unrelated changes MUST NOT be bundled.
- Agents MUST review staged changes before committing (`git diff --staged`).
- The subject line MUST be imperative and under 72 characters.
- The milestone footer SHOULD be included when the commit is part of a milestone.

**Compliance:** Behavioral. Verified through PR review.

---

## POL-GIT-003: Automated Push to Feature Branches

**Classification:** Mandatory

Agents MAY automatically push approved changes to feature branches after mandatory quality checks pass. Agents MUST NOT push directly to `main`.

- Push MUST occur only after all quality gates (STD-TST-001) have passed.
- If quality gates fail, the agent MUST NOT push — resolve or report the failure first.
- If existing changes from other contributors exist on the remote, the agent SHOULD pull and rebase before pushing.

**Compliance:** Behavioral. Verified through Git history and CI/CD status on the feature branch.

---

## POL-GIT-004: Automated Pull Request Creation

**Classification:** Mandatory

Agents MAY automatically create pull requests for feature branches. Only humans MAY merge pull requests.

- After pushing to a feature branch, the agent MUST create a PR with a descriptive title and a body using the PR template (`templates/pull-request.md`).
- The PR MUST reference the milestone, include the implementation summary, and list all required documentation sections per STD-DOC-001.
- Agents MUST NOT merge the PR themselves, regardless of CI status or apparent readiness.
- Agents MUST NOT approve their own PRs or use admin privileges to bypass review.

**Compliance:** Behavioral. Verified through PR history — all PRs MUST have a human who performed the merge action.

---

## POL-GIT-005: Squash Merge Strategy

**Classification:** Mandatory

Squash merge is the standard merge strategy for all pull requests.

- When merging a PR, the "Squash and merge" option on GitHub MUST be used.
- The squash commit message SHOULD be the Conventional Commit message from the PR title or an approved consolidated message.
- "Create a merge commit" or "Rebase and merge" MUST NOT be used unless explicitly approved.

**Compliance:** Behavioral. Verified through Git history on `main` — each merged PR should appear as a single commit.

---

## POL-GIT-006: Milestone Tagging

**Classification:** Mandatory

Every approved and merged milestone MUST receive an annotated Git tag.

- Tags MUST use semantic versioning: `v{MAJOR}.{MINOR}.{PATCH}` (e.g., `v1.0.0`).
- Tags MUST be annotated, not lightweight: `git tag -a v1.0.0 -m "Milestone 1.0.0: <description>"`.
- Tags MUST be created on the exact merged commit on `main`, not on the feature branch (see POL-GIT-010).
- Tags MUST be pushed to `origin`.
- Existing tags MUST NOT be overwritten or moved (see POL-GIT-008).

**Compliance:** Behavioral. Verified through `git tag -l` and `git show <tag>`.

---

## POL-GIT-007: History Protection

**Classification:** Mandatory

Agents MUST NOT force push, rewrite history, or perform destructive Git operations without explicit human approval.

**Prohibited without approval:**
- `git push --force` or `git push -f` to any branch.
- `git rebase` that rewrites already-pushed commits.
- `git commit --amend` on already-pushed commits.
- `git reset --hard` that discards uncommitted changes.
- `git filter-branch` or `git filter-repo`.
- Any command that rewrites or destroys commits, branches, or tags.
- `git clean` that removes untracked files without confirmation.

Force push or history rewrite requires explicit human approval. The exception (what operation, why, approver) MUST be documented.

**Compliance:** Behavioral. Verified through Git history and reflog.

---

## POL-GIT-008: Tag Protection

**Classification:** Mandatory

Existing Git tags MUST NOT be overwritten or moved.

- `git tag -f` MUST NOT be used to overwrite a tag.
- Tags MUST NOT be deleted and recreated to point to a different commit.
- If a tag was created on the wrong commit, a new tag (e.g., `v1.0.1`) SHOULD be created instead. The correction MUST be documented in CHANGELOG.md.

**Compliance:** Behavioral. Verified through Git tag history. Tags are immutable once pushed.

---

## POL-GIT-009: Repository Settings Protection

**Classification:** Mandatory

GitHub repository settings MUST NOT be changed without human approval.

**Prohibited without approval:**
- Changing branch protection rules.
- Changing repository visibility (public/private).
- Adding or removing collaborators.
- Changing default branch.
- Enabling or disabling GitHub features (Issues, Wiki, Actions, etc.).
- Modifying GitHub Actions secrets or variables.
- Changing repository permissions or access levels.
- Forking, archiving, or deleting the repository.
- Transferring repository ownership.

**Compliance:** Behavioral. Verified through GitHub audit log and repository settings review.

---

## POL-GIT-010: Merged Commit Verification

**Classification:** Mandatory

The exact merged commit SHA MUST be verified before creating milestone tags.

- After a PR is merged, pull the latest `main` to local.
- Identify the exact merge commit SHA using `git log -1 --format="%H"`.
- Confirm the commit message and content match the expected milestone.
- Create the tag only on this verified commit.
- Record the verified SHA in the milestone report and CHANGELOG.md.

**Compliance:** Behavioral. Verified by comparing the tag's commit SHA against the merge commit SHA recorded in CHANGELOG.md.