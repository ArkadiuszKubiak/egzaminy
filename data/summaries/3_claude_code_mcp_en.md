## Module 3: Claude Code, MCP & Integration — summary with explanations

The module shows how to make a Claude integration configurable, shareable across a team and safe to connect to real systems: Claude Code workflow, permissions, configuration, project context, hooks, subagents, skills, plugins and MCP.

### Workflow: Explore → Plan → Code (→ Commit)

- First Claude **reads** the relevant files without editing, then produces a **plan** (plan mode) that you review, only then **implements** and verifies (tests, linters), and finally commits.
- *Why:* skipping exploration and planning leads to solving the wrong problem.
- The biggest quality lever: **give Claude a way to verify its work** (tests, screenshots, expected output).

### Permission Modes

- **default** — asks before edits and risky commands.
- **acceptEdits** — auto-accepts file edits, asks for the rest.
- **plan** — analysis and planning only, no changes.
- **auto** — a classifier approves/blocks actions automatically.
- **bypassPermissions** — skips prompts; **only in an isolated sandbox/container**.
- `allow` / `ask` / `deny` rules in settings, e.g. `Bash(npm test:*)`. **Deny beats** allow.

### Settings Hierarchy

- Highest priority first: **managed/enterprise policy** → CLI arguments → `.claude/settings.local.json` (local, personal, git-ignored) → `.claude/settings.json` (project, committed, shared) → `~/.claude/settings.json` (user).
- *Why:* an organisation can enforce rules users cannot override.

### Placing the Human Review Gate

- Where an error is **expensive or irreversible**: merge, deploy, deleting data, sending externally, spending money.
- Cheap, reversible steps can be automated. **Enforce** gates with permissions and hooks, not just prompt instructions.

### Durable Project Context: CLAUDE.md

- Loaded automatically at session start. Locations: `~/.claude/CLAUDE.md` (user, all projects), `./CLAUDE.md` (project, committed, for the team), local variants (personal), subdirectory CLAUDE.md files (loaded when working there). Import other files with `@path`.
- Content: build/test commands, code style, architecture, gotchas. **Keep it concise** — every line costs context in every session. `/init` generates a starter file.

### Rules Files

- `.claude/rules/*.md` — modular topic-specific instructions, can be scoped to paths (glob in frontmatter), so they load only when relevant.

### Hooks

- Commands (or prompts) run **deterministically** by the harness at lifecycle events: `PreToolUse`, `PostToolUse`, `UserPromptSubmit`, `Stop`, `SubagentStop`, `SessionStart`, `PreCompact`, `Notification`.
- For things that must **always** happen: format after edit, block edits to protected files, run tests, audit logging. `PreToolUse` can **block** a tool call.
- *Key distinction:* CLAUDE.md is guidance, **hooks are enforcement**.

### Subagents

- Defined in `.claude/agents/*.md` (frontmatter: name, description, tools, model), with **their own context window**, prompt and restricted tools.
- Benefits: context isolation, parallelism, least privilege, cheaper models for simple tasks. They return a summary to the main agent.

### Skills

- A folder with `SKILL.md` (frontmatter `name`, `description` + instructions) and optional scripts/resources.
- **Progressive disclosure:** only name and description sit in context; the full body loads when needed. Works across Claude Code, the API and Claude apps.

### Commands and Plugins

- Slash commands: markdown prompt files invoked with `/name`, taking `$ARGUMENTS`.
- **Plugins** bundle commands, skills, subagents, hooks and MCP servers for distribution via marketplaces.

### Building an MCP Server

- **Model Context Protocol** — an open standard connecting AI apps (hosts/clients) to external systems (servers).
- Server primitives: **tools** (model-invoked actions), **resources** (app-controlled data), **prompts** (user-invoked templates).
- SDKs: Python (`FastMCP`), TypeScript. Good tool descriptions and schemas matter as much as in plain tool use; validate input, return concise results and clear errors.

### MCP Transport

- **stdio** — local subprocess over stdin/stdout; simple local tools.
- **Streamable HTTP** — remote servers (successor to the older HTTP+SSE); multiple clients, OAuth authorisation.

### Prompt Caching and Tools

- Tool definitions come first in the prompt (tools → system → messages). Keep a **stable, deterministic tool list** — adding/removing MCP servers mid-session invalidates the cache.

### RAG — Two Forms

- **Pre-retrieval (classic RAG):** search for chunks and inject them into the prompt before the call. Contextual retrieval (chunk context, hybrid BM25 + embeddings, reranking) improves accuracy.
- **Agentic retrieval:** the model gets search/read tools (or MCP resources) and fetches what it needs itself.

### MCP Configuration Scope

- **local** (default, personal, current project), **project** (`.mcp.json` committed, shared with the team — users approve it), **user** (all your projects). `claude mcp add --scope ...`. Secrets in environment variables, never in the repo.

### MCP Tool-Level Permissions

- Rules can target individual tools: `mcp__<server>__<tool>` — allow reads, require approval or deny destructive ones. Least privilege.

### GitHub MCP — Authentication Example

- A **minimally scoped** token (fine-grained PAT or OAuth), passed via env var/secret store, not in code; prefer the remote server with OAuth; restrict enabled tools (e.g. read-only).

### Enterprise Authentication

- SSO/OAuth for people, service accounts and **workload identity federation** for machines (short-lived tokens instead of long-lived keys), secrets managers, key rotation, separate keys/workspaces per environment, audit logs.

### Regulated Deployment Requirements

- Data residency (`inference_geo`, cloud regions), zero data retention, HIPAA/BAA, managed settings, egress control, audit trails, human approval for sensitive actions, Bedrock/Vertex/Foundry within existing cloud agreements.

### Case Study: Code Modernisation

- First **understand** the legacy code (explore, document, map dependencies), write **characterisation tests** to lock behaviour, migrate **incrementally** in small reviewed steps, verify with tests after each step, humans review PRs.

### Key takeaways

1. Explore → Plan → Code; give Claude a way to verify.
2. `bypassPermissions` only in an isolated sandbox; deny > allow.
3. Managed policy > CLI > local > project > user.
4. CLAUDE.md = guidance (concise); hooks = enforcement.
5. Subagents = context isolation + least privilege.
6. Skills = progressive disclosure; plugins = distribution.
7. MCP: tools / resources / prompts; stdio locally, Streamable HTTP remotely.
8. `.mcp.json` = project scope; secrets in env vars; per-tool MCP permissions.
