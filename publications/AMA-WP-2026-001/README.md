# AI Engineering Playbook

> **Authoritative engineering standards registry for AI-assisted software development.**

The AI Engineering Playbook is a centralized, version-controlled repository of engineering policies, standards, workflows, and reusable templates. It serves as the authoritative source for all current and future software development projects.

## Design Principles

- **Framework-independent** — not tied to Hermes, Vishwakarma, Codex CLI, Claude Code, OpenCode, or any specific AI agent framework.
- **Language-independent** — universal policies apply regardless of programming language. Technology-specific guidance lives in `profiles/`.
- **Provider-independent** — not tied to any LLM provider or model.
- **Documentation-first** — this is a governance foundation, not a tool, CLI, API, or enforcement engine.
- **Human-governed** — agents propose, humans approve. Only humans merge changes.

## Repository Structure

```
ai-engineering-playbook/
├── README.md          # This file — purpose, usage, onboarding
├── AGENTS.md          # Instructions for maintaining the playbook itself
├── CHANGELOG.md       # History of approved changes
├── registry.yaml      # Machine-readable index of all policies/standards/workflows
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
├── templates/         # Reusable engineering templates (4 templates)
│   ├── project-agents.md    # Project-level AGENTS.md template
│   ├── pull-request.md      # PR template
│   ├── adr.md               # Architectural Decision Record template
│   └── milestone-report.md  # Milestone completion report template
│
├── adapters/          # Framework integration instructions (6 files)
│   ├── README.md            # How adapters work
│   ├── hermes.md            # Hermes Agent integration
│   ├── codex-cli.md         # OpenAI Codex CLI integration
│   ├── claude-code.md       # Claude Code integration
│   ├── opencode.md          # OpenCode integration
│   └── vishwakarma.md       # Vishwakarma integration
│
└── profiles/          # Technology-specific standards (future)
    └── README.md            # Profile convention
```

## Onboarding

### For a new project

1. **Clone this playbook** alongside your project (or reference its GitHub URL).
2. **Read `registry.yaml`** to understand which policies and standards apply.
3. **Add a playbook reference** to your project's instruction file:
   - If using Codex CLI, OpenCode, or Vishwakarma: add a section to `AGENTS.md`.
   - If using Hermes: add a section to `.hermes.md`.
   - If using Claude Code: add a section to `CLAUDE.md` or `AGENTS.md`.
   - See `adapters/<framework>.md` for specific instructions.
4. **Pin a version** — reference a specific playbook version (tag) or commit SHA. Do not auto-upgrade without approval.
5. **Use the templates** in `templates/` for PRs, ADRs, and milestone reports.

### For an agent working on a project that uses this playbook

1. **Locate** the playbook (path from the project's instruction file).
2. **Read `registry.yaml`** to identify the version and applicable policies.
3. **Load** relevant policy/standard/workflow files for the current task.
4. **Follow the policy hierarchy:**
   ```
   1. Universal engineering policies (policies/)
   2. Technology-specific standards (profiles/)
   3. Project-specific instructions (project AGENTS.md / .hermes.md)
   4. Individual task instructions (task prompt / milestone spec)
   ```
5. **Report** the playbook version in all implementation reports.
6. **Stop and report** if:
   - Mandatory policies cannot be loaded.
   - Instructions conflict with mandatory policies.
   - A quality gate fails and cannot be resolved.

## Policy Hierarchy

```
1. Universal engineering policies        (policies/)
2. Technology-specific standards           (profiles/)
3. Project-specific instructions           (project AGENTS.md / .hermes.md)
4. Individual task instructions             (task prompt / milestone spec)
```

Lower-level instructions may **extend** higher-level policies but must not **override** mandatory requirements without an approved exception. Conflicting instructions must be reported before implementation proceeds.

## Versioning

The playbook uses [Semantic Versioning](https://semver.org/):

- **MAJOR** — breaking change (mandatory policy removed, weakened, or fundamentally changed).
- **MINOR** — new policy, standard, or workflow added; existing policies unchanged.
- **PATCH** — clarification, typo fix, or non-substantive edit.

Projects reference a specific playbook version (tag) or immutable commit SHA. Projects must not auto-upgrade to newer policy versions without human approval.

## Policy Lifecycle

```
Proposed → Reviewed → Approved → Active → Amended/Deprecated → Retired
```

- Anyone (agent or human) may propose changes via a feature branch PR.
- Only humans review, approve, and merge.
- See `workflows/WF-REL-002-policy-amendment.md` for the full process.

## Security and Enforcement Limitations

This playbook provides **behavioral governance through documentation**. It does not enforce policies technically.

- **What it provides:** Policies, standards, and workflows that agents are expected to follow, verified through human review of PRs and reports.
- **What it does not provide:** Runtime enforcement, access control, cryptographic verification, or automated policy enforcement.

Technical enforcement requires complementary system-level controls (CI/CD pipelines, branch protection rules, credential managers, access control systems) configured by humans. The playbook defines what should be enforced; the system enforces what it is configured to enforce.

Every policy file states whether it is **behavioral** (agent-discretionary, verified by review) or **technically enforced** (system-level control). See POL-SEC-007 for the full distinction.

## What This Playbook Is NOT

- Not a CLI, API server, database, MCP server, or enforcement engine.
- Not a synchronization service, AI agent, dashboard, or web application.
- Not dependent on any specific framework, LLM provider, programming language, or agent tool.
- Not a substitute for human judgment or review.
- Not automatically loaded by any framework — adapters provide integration instructions; the agent must manually locate and read the playbook.

## License

To be determined by the repository owner.

## Current Version

**v1.0.0** (pending initial merge and tag)

See [CHANGELOG.md](CHANGELOG.md) for the history of approved changes.
