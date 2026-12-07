# Moduł 5: Runtime Guardrails & Production Security

Lekcje: 5.1 Hooks (101, hooks, hooks as approval gates) · 5.2 Permission modes · 5.3 Trust it: Verifying unsupervised runs · 5.4 MCP · 5.5 Connectors · 5.6 Claude Tag admin guide & multiplayer agents

Goal of the domain: defend tool-using agents with layered guardrails, prompt-injection defenses and least-privilege identity.

## 5.1 Hooks

- **What hooks are.** User-defined shell commands (or prompts) that Claude Code runs automatically at lifecycle events. Unlike instructions in CLAUDE.md, which the model may or may not follow, hooks are **deterministic**: they always run.
- **Events.** `PreToolUse` (before a tool runs — can block or approve), `PostToolUse` (after a tool succeeds — formatting, linting, logging, feedback), `UserPromptSubmit` (before a prompt is processed — validate, add context, block), `Stop` / `SubagentStop` (when Claude finishes — can force it to continue, e.g. until tests pass), `PreCompact`, `SessionStart` / `SessionEnd`, `Notification`, `PermissionRequest`.
- **Configuration.** In settings files (`~/.claude/settings.json`, `.claude/settings.json`, `.claude/settings.local.json`, managed policy settings) under `hooks`, with a `matcher` on tool names (e.g. `Bash`, `Edit|Write`, `mcp__github__.*`). The hook receives JSON on stdin (session, tool name, tool input).
- **Control.** Exit code 0 = success; exit code **2 = block**, with stderr fed back to Claude (for `PreToolUse` the tool call is blocked; for `Stop` Claude continues); other codes = non-blocking error. Structured JSON output can return a permission decision (`allow` / `deny` / `ask`) with a reason, or extra context.
- **Hooks as approval gates.** `PreToolUse` hooks enforce policy in code: block `rm -rf`, writes to `.env` or `migrations/`, `git push` to `main`, calls to production MCP tools; route risky actions to `ask` (human approval) and auto-approve safe ones. Combine with logging for audit.
- **Security of hooks themselves.** Hooks run with the user's full permissions: review hook scripts (especially from plugins/projects), quote variables, validate input, use absolute paths, don't touch secrets. Admins can restrict hooks to managed ones.

## 5.2 Permission modes

- **Modes.** `default` (asks for permission on first use of each tool), `acceptEdits` (auto-accepts file edits, still asks for other actions), `plan` (read-only analysis, no edits or commands), `bypassPermissions` (skips all prompts — only in isolated containers/VMs without internet/secrets). Newer modes include auto mode (a classifier approves low-risk actions and blocks risky ones) and `dontAsk` (deny anything not pre-approved). Shift+Tab cycles modes interactively; `--permission-mode` sets it for a run.
- **Permission rules.** `allow` / `ask` / `deny` lists in settings with tool specifiers, e.g. `Bash(npm run test:*)`, `Read(./.env)`, `WebFetch(domain:docs.example.com)`, `mcp__jira__create_issue`. **Deny wins** over ask and allow. Managed (enterprise) settings have the highest precedence and cannot be overridden by users; admins can disable bypass mode.
- **Defense in depth.** Permission rules + hooks + sandboxing (filesystem and network isolation for Bash) + least-privilege credentials + review. No single layer is sufficient.

## 5.3 Trust it: verifying unsupervised runs

- **Unsupervised = no human approving each step**, so controls move to the environment: run in a container/sandbox, restrict tools with `--allowedTools`/deny rules, cap turns and budget, give scoped, short-lived credentials, block network egress except needed hosts.
- **Verify results, not claims.** The agent's summary is not evidence. Verify with tests, linters, type checks, builds; compare the diff; check that tests were not deleted or skipped; require PR review before merge (never push to `main` directly).
- **Audit trail.** Keep transcripts/logs of tool calls (hooks can log every `PreToolUse`/`PostToolUse`), output formats like `stream-json` for machine checking, and alerts for anomalous actions.

## 5.4 MCP

- **Model Context Protocol** standardises how agents connect to external systems. Servers expose **tools** (actions), **resources** (data) and **prompts** (templates). Transports: stdio (local process) and Streamable HTTP (remote, usually OAuth). In Claude Code scopes are local, project (`.mcp.json`, shared via repo) and user. MCP tool names appear as `mcp__<server>__<tool>`.
- **Risks.** MCP servers run code and return content into the model's context: a malicious or compromised server can inject instructions (tool poisoning via descriptions, prompt injection via results), exfiltrate data, or perform destructive actions with your credentials.
- **Controls.** Use trusted/vetted servers only; admins allowlist/denylist servers via managed settings; scope OAuth tokens/API keys to least privilege (read-only where possible); separate read and write servers; permission rules and hooks per MCP tool (`ask` for write actions); treat all tool results as untrusted data; pin versions and review updates.

## 5.5 Connectors

- **Connectors** link Claude (claude.ai, Claude apps, Claude Code, API via MCP connector) to services such as Google Drive, Slack, Jira, GitHub — typically remote MCP servers with OAuth.
- **Admin vs user.** Admins decide which connectors are available to the organization; users authenticate individually, so Claude can only access what **that user** can access in the source system (permissions are inherited, not elevated).
- **Risks and controls.** Connected data can contain injected instructions (a shared doc, an email); enable only needed connectors, prefer read-only scopes, require confirmation for write actions, review audit logs, and educate users that connector actions are taken with their identity.

## 5.6 Claude Tag (Claude in Slack) and multiplayer agents

- **Multiplayer agent.** Unlike a single-user assistant, a multiplayer agent works in shared spaces (channels, threads) where many people talk to it and see its outputs. Context, memory and actions are shared, so the question "whose permissions and whose data?" becomes central.
- **Key differences.** Output is visible to everyone in the channel (don't surface data some members may not see); instructions can come from any participant (including external guests), so prompt injection and social engineering surface grows; actions affect shared resources; responsibility and auditability must be clear.
- **Admin guide principles.** Install and scope the app deliberately (which workspaces/channels), choose which connectors and tools are enabled in shared contexts, give the agent its own least-privilege identity rather than borrowing one person's broad credentials, require approvals for consequential actions, keep audit logs and retention policies aligned with company policy, and communicate clearly to users what the agent can see and do.
