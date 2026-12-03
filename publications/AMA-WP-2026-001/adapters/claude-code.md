# Claude Code Adapter

## Framework

Claude Code by Anthropic.

## Native Instruction-Loading Mechanism

Claude Code reads `CLAUDE.md` files with layered discovery:

1. **Managed:** System path (e.g., `/etc/claude-code/CLAUDE.md` on Linux).
2. **User:** `~/.claude/CLAUDE.md` — personal preferences, every project.
3. **Project:** `./CLAUDE.md` or `./.claude/CLAUDE.md` — shared through version control.
4. **Local:** `./CLAUDE.local.md` — personal, gitignored.

All discovered files are concatenated (not overridden), from filesystem root down to working directory. Subdirectory `CLAUDE.md` files load on demand when Claude reads files there.

Claude Code falls back to `AGENTS.md` only when no `CLAUDE.md`, `.claude/CLAUDE.md`, or `CLAUDE.local.md` exists in the working directory or any parent.

Claude Code supports `@path` imports (up to 4 nesting levels). Relative paths resolve from the importing file.

## Integration Instructions

### Option A: AGENTS.md (cross-framework compatible — recommended)

Use `AGENTS.md` as the project instruction file. This is compatible with Codex CLI and OpenCode simultaneously. Add the standard playbook reference section (see adapters/README.md).

Claude Code will read `AGENTS.md` as a fallback when no `CLAUDE.md` exists. If a `CLAUDE.md` is also needed, add a `CLAUDE.md` that imports the `AGENTS.md`:

```markdown
@AGENTS.md
```

This ensures both files are in context.

### Option B: CLAUDE.md with import

Create `./CLAUDE.md` with:

```markdown
## Playbook Reference

This project follows the AI Engineering Playbook:
- Version: v1.0.0
- Registry: @../ai-engineering-playbook/registry.yaml

Before any implementation task, read the registry and applicable policies.
Follow the policy hierarchy: universal → profile → project → task.
Report the playbook version in all implementation reports.
If instructions conflict with mandatory policies, stop and report.
```

The `@path` import expands `registry.yaml` into context at launch.

## Key Considerations

- `CLAUDE.md` is re-read from disk after compaction; instructions typed only in chat may not survive.
- Anthropic recommends keeping each file under ~200 lines.
- `@path` imports resolve relative to the importing file, not the working directory.
- The first time a project imports a file outside the working directory, Claude shows an approval dialog.

## What NOT to Do

- Do not have both `CLAUDE.md` and `AGENTS.md` with conflicting instructions — Claude reads `CLAUDE.md` and ignores `AGENTS.md` when `CLAUDE.md` is present.
- Do not inline the full playbook — use `@path` imports or references.
- Do not use `CLAUDE.local.md` for playbook references (it is personal and gitignored).
