# Release and Policy Amendment Workflows

> The key words **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT**, and **MAY** in this document are to be interpreted as described in [RFC 2119](https://www.ietf.org/rfc/rfc2119.txt).
>
> **MUST** and **MUST NOT** denote mandatory governance. **SHOULD** and **SHOULD NOT** denote recommended engineering practices. **MAY** denotes optional behavior.

---

## WF-REL-001: Release Tagging Workflow

**Classification:** Mandatory

Process for verifying the merged commit and creating an annotated Git tag for a released milestone.

1. **Confirm merge** — The PR has been squash-merged by a human on GitHub.

2. **Pull latest main** — `git checkout main && git pull origin main`.

3. **Verify merged commit** (POL-GIT-010) — `git log -1 --format="%H %s"`. Confirm the commit message and content match the expected milestone. Record the verified SHA.

4. **Determine version** (Semantic Versioning):
   - **MAJOR**: breaking change (mandatory policy removed, weakened, or fundamentally changed).
   - **MINOR**: new policy, standard, or workflow added; existing policies unchanged.
   - **PATCH**: clarification, typo fix, or non-substantive edit.

5. **Create annotated tag** (POL-GIT-006) — `git tag -a v1.0.0 -m "Milestone 1.0.0: <description>"`.

6. **Push tag** (POL-GIT-006) — `git push origin v1.0.0`. Existing tags MUST NOT be overwritten (POL-GIT-008).

7. **Update CHANGELOG.md** — Add an entry with the version, date, merged commit SHA, PR reference, and summary of changes.

**Compliance:** Mandatory. Verified through `git tag -l`, `git show <tag>`, and CHANGELOG.md.

---

## WF-REL-002: Policy Amendment Workflow

**Classification:** Mandatory

Process for proposing, reviewing, approving, amending, deprecating, and releasing policy changes.

### Policy Lifecycle

```
Proposed → Reviewed → Approved → Active → Amended/Deprecated → Retired
```

### Proposing a New Policy or Standard

1. Create a feature branch (e.g., `docs/policy-<new-id>`).
2. Write the proposed rule in the appropriate consolidated file using the standardized format.
3. Assign a unique identifier (see "Identifier Assignment" below).
4. Check for duplication and conflicts with existing rules (see "Duplication and Conflict Detection" below).
5. Document the rationale for the new rule.
6. Add the new entry to `registry.yaml`.
7. Create a PR describing the proposed rule, rationale, and impact.

### Amending Existing Requirements

1. Create a feature branch.
2. Modify the existing rule in its consolidated file.
3. Increment the rule's version (minor for extension, major for breaking change).
4. Update the `version` field in `registry.yaml` for the amended entry.
5. Document the reason for the amendment in the PR description.
6. Create a PR.

### Identifier Assignment

- Identifiers follow the convention `POL-<DOMAIN>-<NNN>`, `STD-<DOMAIN>-<NNN>`, `WF-<DOMAIN>-<NNN>`, or `PROF-<TECH>-<NNN>`.
- Domains: `DEV` (development), `GIT` (git/github), `SEC` (security), `TST` (testing), `DOC` (documentation), `REL` (release).
- The next available number MUST be used (e.g., if POL-DEV-007 is the highest, the next is POL-DEV-008).
- **Existing identifiers MUST remain stable and MUST NOT be silently reassigned.** A retired rule's identifier MUST NOT be reused for a different rule.

### Duplication and Conflict Detection

- Before proposing a new rule, the author MUST search `registry.yaml` and existing rule files for similar or overlapping rules.
- If a proposed rule duplicates an existing rule, the author MUST either withdraw the proposal or propose an amendment to the existing rule instead.
- If a proposed rule conflicts with an existing rule, the conflict MUST be documented and the existing rule amended or deprecated before the new rule is approved.
- The validation script (`validate.py`) MUST check for duplicate identifiers and flag potential content overlaps.

### Reviewing and Approving Changes

1. Human reviews the PR.
2. The reviewer assesses: Is the change necessary? Does it weaken existing governance? Does it conflict with other rules? What is the impact on existing projects?
3. Human squash-merges the PR (POL-GIT-005).
4. Only humans MAY approve and merge policy changes (POL-DEV-006).

### Updating Registry Metadata

- After merge, `registry.yaml` on `main` reflects the active version.
- The `updated` field in `registry.yaml` MUST be set to the merge date.
- The `version` field at the top of `registry.yaml` MUST be incremented per semantic versioning.

### Updating the Changelog

- After merge, add a CHANGELOG.md entry with the version, date, and summary of policy changes.
- Each added, amended, or deprecated rule MUST be listed.

### Releasing a New Playbook Version

- After policy changes are merged, create or increment the playbook version tag (see WF-REL-001).
- The version number MUST reflect the nature of the change (major for breaking, minor for additions, patch for clarifications).

### Deprecating Existing Rules

1. Change the rule's `status` to `deprecated` in `registry.yaml`.
2. The rule file MUST be kept for reference — it MUST NOT be deleted.
3. If a successor rule exists, reference it in the deprecated rule's entry.
4. Document the deprecation in CHANGELOG.md with the reason.

### Retiring Rules

1. Remove the rule from active entries in `registry.yaml`.
2. Record the retirement in CHANGELOG.md.
3. The rule file MAY be kept in a `retired/` subdirectory or removed.

### Managing Approved Exceptions

- Mandatory policy exceptions require explicit human approval.
- Exceptions MUST be documented with: the policy ID, the reason, the scope of the exception, the approver, and the expiration/review date.
- Exceptions do not amend the policy itself — they are recorded separately and do not change the policy's text or version.
- An expired exception MUST NOT be assumed to still be in effect. It MUST be renewed with a new approval or the policy MUST be followed in full.

### Rules

- Policy changes MUST be in separate PRs from implementation work (POL-DEV-006).
- Agents MUST NOT treat proposed policy changes on feature branches as active governance.
- Only the approved version on `main` is authoritative.
- Existing policy IDs MUST remain stable and MUST NOT be silently reassigned.

**Compliance:** Mandatory. Verified through PR history, `registry.yaml`, and CHANGELOG.md.