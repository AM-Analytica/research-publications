# AGENTS.md — AI Engineering Playbook

> This file governs how AI agents maintain **this playbook repository itself**.
> It is not consumed by projects using the playbook — projects reference the playbook via their own AGENTS.md/.hermes.md (see `adapters/`).

## Purpose

This repository is the authoritative source of engineering policies, standards, workflows, and reusable templates for all software development projects. It must remain independent of any specific AI framework, LLM provider, programming language, or agent tool.

## Self-Governance Rules

1. **Agents may propose policy changes** but may not approve or merge them. Only humans approve and merge policy changes (POL-DEV-006, WF-REL-002).
2. **Only the approved version on `main` is authoritative.** Unapproved changes on feature branches are not active governance.
3. **Policy changes must be in separate PRs** from implementation work. Do not bundle a policy change into an unrelated PR.
4. **Agents must not modify this file (AGENTS.md)** without human approval — it governs agent behavior in this repository.
5. **Agents must follow this playbook's own policies** when working on this repository (self-governance).

## Maintenance Workflow

When modifying this playbook:

1. Follow WF-REL-002 (Policy Amendment Workflow) for any change to `policies/`, `standards/`, `workflows/`, or `registry.yaml`.
2. Follow the standard feature branch workflow (WF-DEV-002) for documentation or structural changes.
3. Every change requires a PR with human review and merge.
4. After merge, update CHANGELOG.md and create a version tag (WF-REL-001).

## What This Repository Is

- A documentation, standards, and governance foundation.
- Plain Markdown for human-readable content, YAML for machine-readable metadata.
- Framework-independent — no code, no runtime, no dependencies.

## What This Repository Is NOT

- Not a CLI, API server, database, MCP server, or enforcement engine.
- Not a synchronization service, AI agent, dashboard, or web application.
- Not dependent on any specific framework, provider, language, or tool.

## Repository Structure

```
ai-engineering-playbook/
├── README.md          # Purpose, usage, onboarding
├── AGENTS.md          # This file — playbook self-maintenance
├── CHANGELOG.md       # History of approved changes
├── registry.yaml      # Machine-readable index of all policies/standards
├── validate.py        # Validation script for registry and playbook integrity
├── .gitignore         # Standard ignores
│
├── policies/          # Mandatory engineering governance (24 rules, 3 files)
│   ├── development-governance.md    # POL-DEV-001 through 007
│   ├── git-governance.md            # POL-GIT-001 through 010
│   └── security-governance.md       # POL-SEC-001 through 007
│
├── standards/         # Engineering best practices (7 rules, 2 files)
│   ├── testing.md                   # STD-TST-001 through 004, STD-SEC-001
│   └── documentation.md             # STD-DOC-001, STD-DOC-002
│
├── workflows/         # Repeatable development processes (5 rules, 2 files)
│   ├── development.md               # WF-DEV-001 through 003
│   └── release.md                   # WF-REL-001, WF-REL-002
│
├── templates/         # Reusable templates (4 files)
├── adapters/          # Framework integration instructions (6 files)
└── profiles/          # Technology-specific standards (future)
```

## Policy Hierarchy

```
1. Universal engineering policies (policies/)
2. Technology-specific standards (profiles/)
3. Project-specific instructions (project AGENTS.md / .hermes.md)
4. Individual task instructions (task prompt / milestone spec)
```

Lower levels may extend higher levels but must not override mandatory requirements without an approved exception. Conflicts must be reported before implementation.

## Agent Consumption

This playbook is independent of all agent frameworks. No framework automatically loads this playbook's policies or registry. The agent must be manually instructed (via the project's native instruction file) to locate and read `registry.yaml` and the applicable policy files.

Agents consuming this playbook should read `adapters/README.md` and the adapter for their specific framework. The universal pattern is:

1. Locate the playbook (path or URL from project's instruction file) — manual step.
2. Read `registry.yaml` for the version and applicable policies — manual step.
3. Load relevant policy/standard/workflow files — manual step.
4. Follow the policy hierarchy.
5. Report the playbook version in implementation reports.
6. Stop and report if mandatory policies cannot be loaded or if conflicts are detected.

## Validation

Run `validate.py` before committing changes to the playbook:

```bash
python validate.py
```

This validates YAML syntax, unique registry IDs, source file and section references, metadata consistency, policy hierarchy documentation, duplicate or conflicting requirements, documentation completeness, and secret scanning.
