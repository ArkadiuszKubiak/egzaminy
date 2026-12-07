# Moduł 3: Claude Code, MCP & Integration

Lekcje: Explore → Plan → Code · Permission Modes · Settings Hierarchy · Human Review Gate · CLAUDE.md · Rules Files · Hooks · Subagents · Skills · Custom Commands & Plugins · Building an MCP Server · MCP Transport · Prompt Caching for tools · RAG (two forms) · MCP Configuration Scope · MCP Tool-Level Permissions · GitHub MCP authentication · Enterprise Authentication · Regulated Deployment · Code Modernization case study

## Claude Code workflow

- **Explore → Plan → Code (→ Commit).** First let Claude read relevant files without editing, then produce a plan (plan mode), review the plan, then implement and verify (tests, linters), then commit. Skipping exploration/planning leads to solving the wrong problem.
- Give Claude a way to verify its work (tests, screenshots, expected output) — the biggest quality lever.

## Permission Modes

- **default** — asks before edits and commands that need permission.
- **acceptEdits** — auto-accepts file edits, still asks for other risky actions.
- **plan** — read-only analysis and planning, no edits.
- **auto** — a classifier approves/blocks actions automatically.
- **bypassPermissions** — skips prompts; only for isolated sandboxes/containers.
- Allow/deny rules (`permissions.allow`, `permissions.deny`, `ask`) in settings, e.g. `Bash(npm test:*)`. Deny wins over allow.

## Settings Configuration Hierarchy

- Precedence (highest first): enterprise/managed policy → command-line arguments → local project (`.claude/settings.local.json`, git-ignored, personal) → shared project (`.claude/settings.json`, committed) → user (`~/.claude/settings.json`).
- Managed policy cannot be overridden by users — used by organizations to enforce rules.

## Placing the Human Review Gate

- Put humans where errors are expensive or irreversible: before merging, deploying, deleting data, sending external messages, spending money.
- Low-risk, reversible steps can be automated; use permission rules and hooks to enforce gates rather than relying on prompt instructions.

## Durable Project Context: CLAUDE.md

- Loaded automatically at session start. Locations: `~/.claude/CLAUDE.md` (user, all projects), `./CLAUDE.md` (project, committed, shared with team), `CLAUDE.local.md` / local variants (personal), subdirectory CLAUDE.md files loaded when working there. Can import other files with `@path`.
- Content: build/test commands, code style, architecture notes, gotchas. Keep it concise — every line costs context on every session. `/init` generates a starter file.

## Rules Instruction Files

- `.claude/rules/*.md` hold modular, topic-specific instructions; can be scoped to file paths (glob patterns in frontmatter) so they apply only when relevant.

## Hooks

- Shell commands (or prompts) the harness runs deterministically at lifecycle events: `PreToolUse`, `PostToolUse`, `UserPromptSubmit`, `Stop`, `SubagentStop`, `SessionStart`, `PreCompact`, `Notification`...
- Use hooks for things that must *always* happen (format after edit, block edits to protected files, run tests, audit logging). A PreToolUse hook can block a tool call (exit code 2 / deny decision). Instructions in CLAUDE.md are guidance; hooks are enforcement.

## Subagents

- Specialized agents defined in `.claude/agents/*.md` (frontmatter: name, description, tools, model) with their own context window, system prompt and tool restrictions.
- Benefits: context isolation (exploration noise doesn't pollute main context), parallelism, least-privilege tools, cheaper models for simple subtasks. They return a summary to the main agent.

## Packaging Workflows: Skills

- A skill = folder with `SKILL.md` (frontmatter `name`, `description` + instructions) plus optional scripts/resources. Progressive disclosure: only name+description sit in context; the full body loads when relevant.
- Works across Claude Code, the API (container skills) and Claude apps.

## Custom Commands & Plugin Packaging

- Slash commands: markdown prompt files (`.claude/commands/` or skills) invoked with `/name`, can take `$ARGUMENTS`.
- Plugins bundle commands, skills, subagents, hooks and MCP servers for distribution via marketplaces.

## Building an MCP Server

- Model Context Protocol = open standard connecting AI apps (clients/hosts) to external systems (servers). Server primitives: **tools** (model-invoked actions), **resources** (app-controlled data), **prompts** (user-invoked templates).
- Build with official SDKs (Python `FastMCP`, TypeScript). Good tool descriptions and input schemas matter as much as in direct tool use. Validate inputs, return concise results and clear errors.

## MCP Transport

- **stdio** — local subprocess, communicates via stdin/stdout; simple, for local tools.
- **Streamable HTTP** — remote servers over HTTP (replaces older HTTP+SSE transport); supports multiple clients and OAuth authorization.

## Prompt Caching applied to tools

- Tool definitions render first in the prompt (tools → system → messages); keep the tool list stable and deterministic (same order) so it stays cached. Adding/removing MCP tools mid-session invalidates the cache.

## RAG — two forms

- **Pre-retrieval (classic RAG):** embed/search documents, inject top chunks into the prompt before the call. Contextual retrieval (adding chunk context, hybrid BM25 + embeddings, reranking) improves accuracy.
- **Agentic retrieval:** give the model search/read tools (or MCP resources) and let it fetch what it needs just-in-time.

## MCP Configuration Scope

- **local** (default, personal, current project), **project** (`.mcp.json` committed and shared with the team; users approve it), **user** (all your projects). Configure with `claude mcp add --scope ...`. Use environment variables for secrets, never commit tokens.

## MCP Tool-Level Permissions

- Permission rules can target individual MCP tools: `mcp__<server>__<tool>`; allow read-only tools, require approval or deny destructive ones. Principle of least privilege.

## GitHub MCP Server — authentication example

- Authenticate with a token scoped to minimum permissions (fine-grained PAT or OAuth), passed via env var/secret store, not hardcoded; prefer the remote server with OAuth when available; restrict which tools (e.g. read-only) are enabled.

## Enterprise Authentication Patterns

- SSO/OAuth for users, service accounts and workload identity federation for machines (short-lived tokens instead of long-lived API keys), secrets managers, key rotation, separate workspaces/keys per environment, audit logs.

## Regulated / Enterprise Deployment Requirements

- Data residency (`inference_geo`, cloud platform regions), zero data retention eligibility, HIPAA/BAA, managed settings policies, network egress control, audit trails, human approval for sensitive actions, using Bedrock/Vertex/Foundry to stay inside existing cloud agreements.

## Code Modernization case study

- Use Claude Code to understand legacy code first (explore, document, map dependencies), write characterization tests to lock in behaviour, migrate incrementally in small reviewed steps, verify with tests at each step, keep humans reviewing PRs.
