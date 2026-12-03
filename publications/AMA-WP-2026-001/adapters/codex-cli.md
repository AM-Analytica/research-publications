# Codex CLI Adapter

## Framework

OpenAI Codex CLI.

## Native Instruction-Loading Mechanism

Codex reads `AGENTS.md` files with a layered discovery:

1. **Global scope:** `~/.codex/AGENTS.md` (or `AGENTS.override.md`) — read once per run.
2. **Project scope:** Starting at the project root (Git root), Codex walks down to the current working directory. One file per directory, checking `AGENTS.override.md` then `AGENTS.md`.
3. **Merge order:** Files concatenated root-down, joined with blank lines. Closer files appear later (override). 32 KB default cap (`project_doc_max_bytes`).

Codex also supports `project_doc_fallback_filenames` for additional file names.

## Integration Instructions

### Project-level AGENTS.md

Add the following section to the project's `AGENTS.md`:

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

### Size Considerations

- Codex has a 32 KB default cap for project instructions. The `AGENTS.md` reference should be concise — it points to the playbook, not inlines it.
- If the project has extensive Codex-specific instructions, consider raising `project_doc_max_bytes` or splitting instructions across nested directories.

## Key Considerations

- Codex re-reads global `AGENTS.md` before each request; project files are cached per working directory.
- Subagents inherit the parent's global instructions, not the project instructions.
- `AGENTS.override.md` takes precedence over `AGENTS.md` at each level.

## What NOT to Do

- Do not inline the playbook's policy content in `AGENTS.md` — it will exceed the 32 KB cap and duplicate the source of truth.
- Do not use `AGENTS.override.md` to suppress playbook policies.
