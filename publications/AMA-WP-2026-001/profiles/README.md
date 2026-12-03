# Profiles

## Purpose

Profiles contain technology-specific standards that extend the universal policies. For example, the specific test commands, build tools, and linting configurations for a Python project differ from a Node.js project — those differences belong here, not in the universal `standards/` directory.

## Convention

Each profile is a Markdown file named after the technology:

```
profiles/
├── README.md          # This file
├── python.md          # Python-specific standards (future)
├── typescript.md      # TypeScript-specific standards (future)
├── rust.md            # Rust-specific standards (future)
└── ...
```

## When to Add a Profile

Add a profile when:
- A technology has specific build, test, or lint commands that projects using it need to follow.
- A technology has conventions that extend (but do not override) universal policies.
- Multiple projects use the same technology and would benefit from shared technology-specific guidance.

## Profile Format

```markdown
# [Technology] Profile

| Field | Value |
|------|-------|
| Profile ID | PROF-<TECH>-001 |
| Version | 1.0.0 |
| Status | active |
| Technology | [e.g., Python, TypeScript] |

## Build Commands
[Technology-specific build commands]

## Test Commands
[Technology-specific test commands]

## Linting
[Technology-specific linting tools and configs]

## Dependency Management
[Technology-specific dependency tools and conventions]

## Conventions
[Technology-specific conventions that extend universal policies]
```

## Current State

No profiles exist yet. Profiles will be added as projects adopt specific technologies that warrant technology-specific guidance. This directory is intentionally empty beyond this README to avoid premature complexity.
