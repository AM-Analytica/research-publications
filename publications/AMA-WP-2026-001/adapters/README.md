# Adapters

## Purpose

Adapters provide framework-specific instructions for integrating AI coding agents with this playbook. Each adapter contains **only integration instructions** — how to locate, load, and reference the playbook using the framework's native instruction-loading mechanism.

**Critical rule:** Adapters must never duplicate authoritative policies. The `policies/`, `standards/`, and `workflows/` directories are always the single source of truth. Adapters point to them; they do not restate them.

## Available Adapters

| Adapter | Framework | Native File |
|---------|-----------|-------------|
| `hermes.md` | Hermes Agent | `.hermes.md` |
| `codex-cli.md` | OpenAI Codex CLI | `AGENTS.md` |
| `claude-code.md` | Claude Code | `CLAUDE.md` / `AGENTS.md` |
| `opencode.md` | OpenCode | `AGENTS.md` |
| `vishwakarma.md` | Vishwakarma | `AGENTS.md` |

## Framework Independence

This playbook is independent of all agent frameworks. No framework automatically loads this playbook's policies or registry. Each framework reads its own native instruction file (AGENTS.md, CLAUDE.md, .hermes.md) automatically; the playbook is consumed only because the project's instruction file references it, and the agent must manually locate and read `registry.yaml` and the applicable policy files.

Adapters MUST NOT claim that a framework supports automatic policy loading from this playbook unless that behavior has been verified against the framework's actual mechanism. Adapters MUST NOT duplicate authoritative policies — they contain integration instructions only.

## Universal Integration Pattern

Regardless of framework, the integration follows the same pattern:

1. **Locate** — The project's instruction file points to the playbook path or URL. The agent reads this reference manually.
2. **Load** — The agent manually reads `registry.yaml` to identify the version and applicable policies.
3. **Read** — The agent manually loads relevant policy/standard/workflow files.
4. **Apply** — The agent follows the policy hierarchy (universal → profile → project → task).
5. **Report** — The agent states the playbook version in implementation reports.
6. **Detect conflicts** — If project/task instructions conflict with mandatory policies, the agent stops and reports.
7. **Fail-safe** — If mandatory policies cannot be loaded, the agent stops and reports.

## Adding a New Adapter

When a new AI agent framework needs integration:

1. Research the framework's native instruction-loading mechanism (file names, discovery rules, merge order).
2. Create `adapters/<framework>.md` with integration instructions specific to that mechanism.
3. Do not duplicate any policy content — reference the playbook's `policies/`, `standards/`, and `workflows/` directories.
4. Update this README's table.
5. Follow the policy amendment workflow (WF-REL-002) for the change.
