# Vishwakarma Adapter

## Framework

Vishwakarma — AI agent orchestration harness built with Python and LangGraph.

## Native Instruction-Loading Mechanism

Vishwakarma uses `AGENTS.md` at the project root, following the same convention as Codex CLI and OpenCode.

## Integration Instructions

### Update Vishwakarma's AGENTS.md

Add the following section to Vishwakarma's existing `AGENTS.md`:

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

### No Structural Changes Required

Vishwakarma's architecture (Brahma orchestrator, Maya/Hanuman agents, Triveni LLM gateway) does not need modification to consume the playbook. The playbook is documentation and governance, not a runtime dependency.

## Key Considerations

- Vishwakarma's existing `AGENTS.md` already contains project-specific instructions (architecture, commands, conventions). The playbook reference section is additive — it does not replace existing content.
- Vishwakarma's ADRs in `decisions/` should reference the playbook version they were decided against.
- The playbook's policy on self-governance (POL-DEV-006) applies: Vishwakarma's agents must not modify the playbook's policies.

## What NOT to Do

- Do not modify Vishwakarma's code, architecture, or configuration to integrate the playbook — only the `AGENTS.md` reference is needed.
- Do not add the playbook as a Python dependency.
- Do not duplicate playbook policies in Vishwakarma's `AGENTS.md`.
