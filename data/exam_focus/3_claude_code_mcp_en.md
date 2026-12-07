## 🎯 Module 3 — key exam topics

**Related domains:** Tools and MCPs (10.6%: MCP Server Development 2.1%, Agentic Customization 4.1%) · Claude Application Design (8.6%) · Configuration Management (4.1%) · Claude Code (3.1%) · Claude Hooks (1.0%) · Identity, Secrets and Key Management (1.6%).

Module 3 covers roughly **20–25% of the exam** in total.

### Very high probability

1. **Choosing the extension type: built-in tool, custom tool, Skill or MCP.** This was the topic of an **official sample question**: an internal REST API that must serve several apps and be maintained independently is exposed as an **MCP server**.
   - **MCP** — connectivity to external systems, reusable across applications.
   - **Skill** — procedural knowledge (instructions, scripts), loaded when it is needed.
   - **Custom tool** — logic specific to one application.
   - **Built-in tools** — don't reach arbitrary internal APIs on their own.
2. **MCP servers.** Primitives: tools (model-invoked), resources (app-controlled), prompts (user-invoked). Transport: stdio locally (log to stderr!), Streamable HTTP remotely. Client vs server.
3. **CLAUDE.md and settings.json.** The CLAUDE.md hierarchy (user, project, subdirectories, `@` imports). Settings precedence: managed > CLI > local > project > user. `deny` beats `allow`.
4. **Configuration management.** Model version pinning, prompt versioning, plugin dependencies, `.mcp.json` with `${VAR}` variables instead of secrets.

### High probability

5. **Claude Code features.** Headless mode (`claude -p`, `--output-format json`), permission modes (default, acceptEdits, plan, auto, bypassPermissions), slash commands, session management (`/clear`, `/compact`), `/init`.
6. **Hooks as guardrails.** `PreToolUse` blocks (exit code 2, and stderr goes to Claude). `PostToolUse` reacts after the fact. `Stop`, `UserPromptSubmit`, `SessionStart`. CLAUDE.md is guidance, hooks are enforcement.
7. **Rules, Skills, Commands, Agents.** Subagents in `.claude/agents/` (without a `tools` field they inherit all tools), skills with progressive disclosure, plugins for distribution.
8. **Secrets and identity.** Minimally scoped tokens, OAuth for remote MCP servers, workload identity federation in CI, separate keys per environment.

### Common traps

- Logging to stdout in a stdio server corrupts the protocol.
- `PostToolUse` can't prevent a destructive action, because it has already run.
- `Bash(git:*)` also allows `git push --force`.
- Changing the tool or MCP server set mid-session invalidates the prompt cache.
- Servers from `.mcp.json` (project scope) require user approval.
