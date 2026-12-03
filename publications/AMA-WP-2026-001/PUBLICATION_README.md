# AMA-WP-2026-001 — AI Engineering Playbook

This directory contains the full content of the **AI Engineering Playbook** v1.0.0, imported as the first publication in the AM Analytica Research Publication Framework.

## Source

- **Repository:** [AM-Analytica/ai-engineering-playbook](https://github.com/AM-Analytica/ai-engineering-playbook)
- **Version:** 1.0.0
- **Publication date:** 2026-11-30
- **Status:** Published

## Contents

```
AMA-WP-2026-001/
├── README.md              # Playbook purpose, usage, onboarding
├── AGENTS.md              # Playbook self-maintenance instructions
├── CHANGELOG.md           # Version history
├── registry.yaml          # Machine-readable index of all policies/standards
├── validate.py            # Validation script for registry integrity
├── .gitignore
├── policies/              # Mandatory governance (24 rules, 3 files)
│   ├── development-governance.md
│   ├── git-governance.md
│   └── security-governance.md
├── standards/             # Engineering best practices (5 rules, 2 files)
│   ├── testing.md
│   └── documentation.md
├── workflows/            # Repeatable processes (5 rules, 2 files)
│   ├── development.md
│   └── release.md
├── templates/             # Reusable templates (4 files)
│   ├── adr.md
│   ├── milestone-report.md
│   ├── project-agents.md
│   └── pull-request.md
├── adapters/              # Framework integration (6 files)
│   ├── README.md
│   ├── hermes.md
│   ├── codex-cli.md
│   ├── claude-code.md
│   ├── opencode.md
│   └── vishwakarma.md
└── profiles/              # Technology-specific standards (future)
    └── README.md
```

## Usage

This publication is the authoritative governance reference for all AI-assisted development at AM Analytica. The Research Publication Framework (`research-publications` repo) follows this playbook's policies:

- **POL-GIT-001–010:** Branch protection, conventional commits, squash merge, milestone tagging
- **POL-DEV-001–007:** Milestone approval, scope adherence, risk reporting, quality gates
- **POL-SEC-001–007:** Credential prohibition, identity separation, authorization boundaries

## Note

This is a snapshot of the playbook as of v1.0.0. For the latest version, refer to the [source repository](https://github.com/AM-Analytica/ai-engineering-playbook).