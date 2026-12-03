# OpenCode Adapter

## Framework

OpenCode.

## Native Instruction-Loading Mechanism

OpenCode reads `AGENTS.md` files with layered discovery:

1. **Global:** `~/.config/opencode/AGENTS.md`
2. **Project and workspace:** Loads from the current workspace directory toward the home directory.
3. **On-demand:** Subdirectory `AGENTS.md` files load when files in that area are read.

Ordering: system prompt → tool guidance → MCP/skill guidance → global + project `AGENTS.md` files → configured instructions → date/environment context.

## Integration Instructions

### Project-level AGENTS.md

Add the standard playbook reference section to the project's `AGENTS.md` (see adapters/README.md):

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

### Global AGENTS.md

For projects that always use this playbook, add the reference to `~/.config/opencode/AGENTS.md` so all OpenCode sessions are aware of it.

## Key Considerations

- OpenCode loads `AGENTS.md` files between the current workspace and the home directory, so a playbook reference in a parent directory will be discovered.
- Subdirectory `AGENTS.md` files load on demand — useful for module-specific playbook profiles.
- Configured instructions load after `AGENTS.md` files, in listed order.

## What NOT to Do

- Do not duplicate policy content in `AGENTS.md` — reference the playbook files.
- Do not place the full playbook path in the global file unless all projects use it — per-project references are safer.
