# Hermes Agent Adapter

## Framework

Hermes Agent by Nous Research.

## Native Instruction-Loading Mechanism

Hermes uses `.hermes.md` files in project directories for project-specific context. It also has a skill system that loads procedural knowledge on demand. Hermes skills are stored in the profile's `skills/` directory and loaded when relevant to a task.

## Integration Instructions

### Option A: Project-level .hermes.md (recommended)

Add the following to the project's `.hermes.md` file:

```markdown
## Playbook Reference

This project follows the AI Engineering Playbook:
- Version: v1.0.0
- Path: [path-to-playbook] or https://github.com/AM-Analytica/ai-engineering-playbook
- Registry: [path-to-playbook]/registry.yaml

Before any implementation task:
1. Read registry.yaml for applicable policies.
2. Follow the policy hierarchy: universal → profile → project → task.
3. Report the playbook version in all implementation reports.
4. If instructions conflict with mandatory policies, stop and report.
5. If mandatory policies cannot be loaded, stop and report.
```

### Option B: Hermes Skill

Create a Hermes skill that:
- Reads `registry.yaml` from the playbook path.
- Presents applicable policies to the agent when a task matches.
- Enforces the fail-safe behavior (stop if policies cannot be loaded).

The skill should reference, not duplicate, the playbook's policy files.

## Key Considerations

- Hermes sessions have persistent memory. The playbook version should be noted in memory or the project's `.hermes.md` so it persists across sessions.
- Hermes skills load on demand — the skill should trigger when implementation tasks are detected.
- Hermes supports a project base directory convention (e.g., `C:/Documents/anton projects/`) with per-project `.hermes.md` files for segregated context.

## What NOT to Do

- Do not copy policy text into `.hermes.md` or skills — reference the files instead.
- Do not create a separate enforcement mechanism — the playbook is behavioral governance.
- Do not hardcode the playbook path — make it configurable per project.
