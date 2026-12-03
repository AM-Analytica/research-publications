# Changelog

All notable changes to the AI Engineering Playbook are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/) and this project adheres to [Semantic Versioning](https://semver.org/).

---

## [Unreleased]

_No changes yet._

---

## [v1.0.0] -- 2026-11-30

### Summary

Initial playbook foundation establishing the authoritative engineering standards registry for AI-assisted software development.

- **Merged commit:** c8c5e6c8cb26cbb85fc020db2f9d6f07f88a2349
- **Pull request:** [#1](https://github.com/AM-Analytica/ai-engineering-playbook/pull/1)
- **Tag:** v1.0.0

### Added -- Milestone 1.0

- Repository structure: `policies/`, `standards/`, `workflows/`, `templates/`, `adapters/`, `profiles/`.
- 24 mandatory policies (3 consolidated files by domain):
  - `policies/development-governance.md`: POL-DEV-001 through POL-DEV-007.
  - `policies/git-governance.md`: POL-GIT-001 through POL-GIT-010.
  - `policies/security-governance.md`: POL-SEC-001 through POL-SEC-007.
- 7 standards (2 consolidated files by domain):
  - `standards/testing.md`: STD-TST-001 through STD-TST-004, STD-SEC-001.
  - `standards/documentation.md`: STD-DOC-001, STD-DOC-002.
- 5 workflows (2 consolidated files by domain):
  - `workflows/development.md`: WF-DEV-001 through WF-DEV-003.
  - `workflows/release.md`: WF-REL-001, WF-REL-002.
- 4 templates: project AGENTS.md, pull request, ADR, milestone report.
- 6 adapter files: Hermes, Codex CLI, Claude Code, OpenCode, Vishwakarma, and adapters README.
- `registry.yaml`: machine-readable index of all 36 registered items with source file and section references.
- `validate.py`: validation script for YAML syntax, unique IDs, source references, metadata consistency, hierarchy documentation, duplicate detection, documentation completeness, and secret scanning.
- `AGENTS.md`: playbook self-maintenance instructions.
- `README.md`: purpose, usage, and onboarding.
- `.gitignore`: standard ignores.

### Governance Decisions

- Policy hierarchy established: universal -> technology-specific -> project-specific -> task-specific.
- Semantic versioning adopted for playbook releases.
- Squash merge adopted as standard merge strategy.
- Only humans may merge PRs and approve policy changes.
- RFC 2119 normative terminology (MUST, MUST NOT, SHOULD, SHOULD NOT, MAY) adopted for all policies and standards.
- Policies consolidated by domain (development, Git, security) into cohesive documents -- each rule individually identifiable via `registry.yaml` source and section references.
- Behavioral vs. technically enforced security distinction documented (POL-SEC-007).
- Framework independence: no framework automatically loads the playbook; adapters provide thin integration instructions only.
- Policy amendment workflow (WF-REL-002) includes identifier assignment, duplication detection, rationale documentation, registry updates, changelog updates, deprecation, and exception management.
- Existing policy IDs are stable and must not be silently reassigned.
- Authentication via dedicated agent SSH key (anton-amanalytica), not personal admin credentials.
