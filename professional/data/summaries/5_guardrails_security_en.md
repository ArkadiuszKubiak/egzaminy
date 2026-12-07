## Module 5: Runtime Guardrails & Production Security — summary with explanations

Module goal: defend tool-using agents with layered guardrails, prompt-injection defenses and least-privilege identity.

### 5.1 Hooks

- **What they are:** shell commands (or prompts) that Claude Code runs automatically on lifecycle events.
  *Why it matters:* the model can ignore instructions in CLAUDE.md, but a hook **always** runs because it's deterministic.
- **Events:**
  - `PreToolUse`: before a tool, can block or approve it,
  - `PostToolUse`: after a tool succeeds (formatting, lint, logging, feedback),
  - `UserPromptSubmit`: validate a prompt, add context to it or block it,
  - `Stop` / `SubagentStop`: can make Claude continue, e.g. until tests pass,
  - plus `PreCompact`, `SessionStart`/`SessionEnd`, `Notification`, `PermissionRequest`.
- **Configuration:** in settings files (user, project, local, managed), with a `matcher` on tool names (`Bash`, `Edit|Write`, `mcp__github__.*`). The hook receives JSON on stdin.
- **Control:**
  - exit code 0 means success,
  - **exit code 2 means block**, and stderr goes back to Claude,
  - other codes are a non-blocking error,
  - JSON output can return an `allow`/`deny`/`ask` decision with a reason.
- **Hooks as approval gates:** block `rm -rf`, writes to `.env`, `git push` to `main`, production MCP tools. Risky actions go to `ask` (a human), safe ones are auto-approved, and everything is logged for audit.
- **Security of the hooks themselves:** they run with the user's full permissions. Review the scripts (especially from plugins), quote variables, validate input. An admin can allow only managed hooks.

### 5.2 Permission modes

- **Modes:**
  - `default`: asks on first use of a tool,
  - `acceptEdits`: auto-accepts file edits,
  - `plan`: analysis only, no changes,
  - `bypassPermissions`: no prompts, only in an isolated container with no secrets or internet,
  - auto mode: a classifier approves low-risk actions,
  - `dontAsk`: denies anything not allowed in advance.
  Shift+Tab switches modes, and `--permission-mode` sets the mode for a run.
- **Rules:** `allow`/`ask`/`deny` lists, e.g. `Bash(npm run test:*)`, `Read(./.env)`, `mcp__jira__create_issue`. **Deny wins.** Managed settings have the highest priority, users can't override them, and an admin can disable bypass mode.
- **Defense in depth:** permission rules, hooks, a sandbox (file and network isolation for Bash), least-privilege credentials and review. No single layer is enough.

### 5.3 Verifying unsupervised runs

- **Without supervision, control moves into the environment:**
  - a container or sandbox,
  - restricted tools (`--allowedTools`, deny rules),
  - a cap on turns and budget,
  - short-lived, narrowly scoped credentials,
  - outbound traffic blocked except to the hosts that are needed.
- **Verify the result, not the claim:** tests, lint, types, build, a diff review, a check that tests weren't deleted or skipped. Mandatory PR review, no pushing to `main`.
  *Trap:* "the agent wrote that everything passes" isn't evidence.
- **Audit trail:** transcripts, call logs (hooks), `stream-json` for automated checks, alerts on unusual actions.

### 5.4 MCP

- **Model Context Protocol:** servers expose **tools** (actions), **resources** (data) and **prompts** (templates).
  - Transports: stdio (local) and Streamable HTTP (remote, usually OAuth).
  - Scopes in Claude Code: local, project (`.mcp.json`), user.
  - Tool names: `mcp__<server>__<tool>`.
- **Risks:** a server runs code and injects content into the context. Threats include poisoned tool descriptions (tool poisoning), prompt injection in results, data exfiltration and destructive actions with your credentials.
- **Controls:**
  - trusted servers only, with an allowlist or denylist in managed settings,
  - tokens with the narrowest scope (read-only),
  - separate servers for reading and writing,
  - `ask` or hooks for tools that write,
  - results treated as untrusted data,
  - pinned versions.

### 5.5 Connectors

- **Connectors** link Claude to services (Drive, Slack, Jira, GitHub), usually as remote MCP servers with OAuth.
- **Admin vs user:** the admin decides which connectors are available. The user signs in themselves, so Claude can only access what **that user** can access. Permissions are inherited, not elevated.
- **Risks:** connected data (a shared document, an email) can contain injected instructions. Enable only the connectors you need, prefer read-only scopes, require confirmation for writes and review audit logs.

### 5.6 Claude Tag (Claude in Slack) and multiplayer agents

- **A multiplayer agent** works in shared spaces (channels, threads): many people talk to it and see its replies.
- **Differences from a single-user assistant:**
  - everyone in the channel sees the reply, so it must not reveal data some members shouldn't see,
  - instructions can come from any participant (including outside guests), so the surface for prompt injection and social engineering grows,
  - actions affect shared resources,
  - clear accountability and auditing are needed.
- **Administration principles:**
  - deliberate installation and scope (workspaces, channels),
  - choosing which connectors and tools are available in a shared context,
  - **the agent's own least-privilege identity** instead of one person's broad credentials,
  - approvals for consequential actions,
  - audit logs and retention that match company policy,
  - clear communication about what the agent sees and can do.

### Key takeaways

1. A hook is deterministic, an instruction in the prompt isn't. Exit code 2 in `PreToolUse` blocks the tool.
2. `PreToolUse` as a gate: deny, ask (a human) or allow, with an audit log.
3. Deny > ask > allow. Managed settings take precedence. `bypassPermissions` only in isolation.
4. Without supervision, the environment provides control (sandbox, tools, limits, credentials), and the result gets verified.
5. MCP: trusted servers from an allowlist, narrowest scopes, results as untrusted data, `ask` for writes.
6. Connectors inherit the user's permissions. The admin decides availability.
7. Multiplayer: shared visibility and many senders of instructions, so the agent gets its own least-privilege identity, approvals and auditing.
