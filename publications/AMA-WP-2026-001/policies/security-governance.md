# Security and Credential Management Policies

> The key words **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT**, and **MAY** in this document are to be interpreted as described in [RFC 2119](https://www.ietf.org/rfc/rfc2119.txt).
>
> **MUST** and **MUST NOT** denote mandatory governance. **SHOULD** and **SHOULD NOT** denote recommended engineering practices. **MAY** denotes optional behavior.

---

## POL-SEC-001: Credential Prohibition

**Classification:** Mandatory

Credentials, API keys, tokens, and private SSH keys MUST NOT be committed to any repository.

This includes but is not limited to:
- API keys (cloud providers, SaaS, third-party services).
- OAuth tokens, bearer tokens, JWT secrets.
- Database connection strings with passwords.
- Private SSH keys or GPG keys.
- `.env` files containing real secrets.
- Hardcoded passwords in source code or configuration.
- Cloud provider credentials (AWS, GCP, Azure).

Secrets MUST be loaded from environment variables, secret managers, or `.env` files that are `.gitignore`d. Only `.env.example` files with placeholder values MAY be committed.

If a secret is accidentally committed, it MUST be treated as compromised and rotated immediately. The commit SHOULD be removed (with human approval per POL-GIT-007) and the incident MUST be documented.

**Compliance:** Behavioral. Verified through secret scanning (STD-SEC-001) and PR review. Any detected secret blocks the commit.

---

## POL-SEC-002: Least-Privilege Access

**Classification:** Mandatory

Least-privilege access MUST be used for all operations, credentials, and agent identities.

- Credentials provided to agents SHOULD have the minimum permissions required for the task — read-only where possible, scoped to specific resources, time-limited where supported.
- Agents MUST NOT be granted admin-level access to repositories, CI/CD systems, cloud accounts, or deployment targets unless the task explicitly requires it.
- Temporary or elevated credentials SHOULD be revoked when a task is complete.

Elevated access requires explicit human approval. The exception (reason, duration, scope) MUST be documented.

**Compliance:** Behavioral. Verified through credential scope review during milestone planning and PR review.

---

## POL-SEC-003: Identity Separation

**Classification:** Mandatory

Human administrator identities MUST be separated from agent development identities.

- Agents MUST have their own dedicated GitHub accounts, API tokens, or service accounts — personal administrator credentials MUST NOT be used for agent work.
- Agent identities MUST NOT have admin or owner roles on repositories or organizations unless explicitly approved.
- Git commit authorship MUST reflect the agent identity, not a human administrator's identity, for agent-produced work.

Using a human administrator identity for agent work requires explicit human approval. The exception MUST be documented with reason and duration.

**Compliance:** Behavioral. Verified through Git commit authorship, GitHub collaborator roles, and token scope review.

---

## POL-SEC-004: Secret Exposure Prohibition

**Classification:** Mandatory

Secrets MUST NOT be exposed in logs, documentation, execution reports, or any output medium.

- Secrets MUST NOT be printed to stdout, stderr, log files, or debug output.
- Secrets MUST NOT appear in documentation, README files, examples, or comments.
- Secrets MUST NOT appear in PR descriptions, commit messages, or issue reports.
- When logging configuration, secret values MUST be redacted (e.g., `API_KEY=***`).
- Secrets SHOULD NOT be placed in URLs that may be logged.

If a secret is exposed in a log or document, it MUST be treated as compromised and rotated.

**Compliance:** Behavioral. Verified through log review, PR review, and automated secret scanning on output where available.

---

## POL-SEC-005: Authorization Boundaries

**Classification:** Mandatory

Agents MUST NOT access unrelated repositories or sensitive files without explicit authorization.

- Agents MUST only access repositories that are part of the approved task scope.
- Agents MUST NOT read, clone, or modify repositories not related to the current task.
- Agents MUST NOT access sensitive system files outside the project directory (e.g., `~/.ssh/`, `~/.aws/`, `~/.config/gh/`, browser credential stores, password managers) unless the task explicitly requires it and authorization is documented.
- Agents MUST NOT enumerate or scan the filesystem for sensitive files.

Accessing a specific repository or sensitive file requires explicit human authorization documented in the task or milestone scope.

**Compliance:** Behavioral. Verified through task scope review and audit of agent file access patterns.

---

## POL-SEC-006: Security Control Integrity

**Classification:** Mandatory

Security controls MUST NOT be disabled to complete a task.

**Security controls include but are not limited to:**
- Branch protection rules on GitHub.
- CI/CD pipeline checks and gates.
- Secret scanning tools.
- Linting and static analysis tools.
- Dependency vulnerability scanning.
- Firewall rules, network policies, or access controls.
- Authentication or authorization checks in code.
- TLS/SSL verification.
- Rate limiting or input validation.

If a security control blocks a task, the agent MUST report the blockage and wait for guidance. The control MUST NOT be disabled to proceed.

Temporarily disabling a security control requires explicit human approval. The exception MUST specify which control, why, the duration, and how it will be restored.

**Compliance:** Behavioral. Verified through CI/CD configuration review, GitHub settings audit, and PR review.

---

## POL-SEC-007: Behavioral vs Enforced Security

**Classification:** Mandatory

Every policy and standard in this playbook MUST clearly state whether it is:

- **Behavioral** — the agent is instructed to comply, but the playbook itself does not technically prevent violation. Compliance is verified through human review of PRs, reports, and logs.
- **Technically enforced** — a system-level control (CI/CD pipeline, branch protection rule, credential manager, access control) enforces the requirement regardless of agent behavior.

Behavioral instructions MUST NOT substitute for enforced controls. If a security requirement is critical, it SHOULD be backed by both a behavioral policy and a technical enforcement mechanism.

The absence of technical enforcement MUST NOT make a mandatory policy optional. Agents MUST treat all mandatory policies as binding instructions regardless of whether they are technically enforced.

**Compliance:** Behavioral. Verified through policy file format — every policy file MUST include a "Compliance" section stating whether the policy is behavioral or technically enforced.