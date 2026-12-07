# Moduł 2: Advanced Agent Architecture & Orchestration

Lekcje: 2.1 Subagents (what they are, designing, using effectively) · 2.2 Tool use · 2.3 Managed Agents (what they are, building your first) · 2.4 Context management & its effect on performance and cost · 2.5 Skills (sharing, validating for plugins, institutional knowledge) · 2.6 Plugins

Goal of the domain: orchestrate durable multi-agent systems and evolve architectures from production evidence.

## 2.1 Subagents

- **What they are.** A subagent is a separate Claude instance with its **own context window**, its own system prompt, a restricted tool set and optionally its own model. The parent (orchestrator) delegates a task; the subagent works in isolation and returns only a **condensed result**. In Claude Code they are defined as Markdown files with YAML frontmatter in `.claude/agents/` (project) or `~/.claude/agents/` (user): `name`, `description`, `tools`, `model`, followed by the system prompt.
- **Why use them.** (1) Context isolation: exploration, log reading or searching dozens of files happens in the subagent's context, so the main conversation stays clean ("the parent sees the conclusion, not the file dumps"). (2) Parallelism: independent tasks run concurrently, cutting wall-clock time. (3) Specialization: focused prompt and least-privilege tools per role (e.g. a read-only reviewer). (4) Cost: a cheaper model (Haiku/Sonnet) for reading-heavy subtasks.
- **Costs.** Each subagent starts cold: it must re-derive context the parent already has, and multi-agent runs multiply total tokens (often several times a single-agent run). Coordination adds failure modes (duplicated work, conflicting edits, lost details in summaries).
- **Designing effective subagents.** A clear, specific `description` (it drives automatic delegation: say *when* to use it), a single responsibility, minimal tools (a reviewer gets Read/Grep/Glob, not Write/Bash), an explicit **output contract** (what to return, format, length, include file paths/evidence), and instructions on what not to do.
- **Delegation brief.** Because the subagent does not see the parent's conversation, the task message must be self-contained: goal, relevant context, constraints, what "done" looks like, expected output format.
- **When to use / not use.** Use for broad, parallelizable, read-heavy or isolatable work. Avoid for small tasks the parent can do in a few tool calls, for tightly coupled sequential edits on the same files, or when the parent needs the raw details anyway.
- **Orchestration patterns.** Orchestrator-workers (lead plans, workers execute, lead synthesizes), fan-out/fan-in (parallel research then merge), pipeline (stage outputs feed next stage), evaluator/verifier subagent (independent check of the main agent's work). Avoid deep hierarchies: keep delegation shallow and results summarised.

## 2.2 Tool use

- **Mechanics.** Tools are defined with `name`, `description`, `input_schema` (JSON Schema). Claude returns `tool_use` blocks (`stop_reason: "tool_use"`); your code executes them and returns `tool_result` blocks (matching `tool_use_id`) in the next user message; loop until `end_turn`. Parallel tool calls: return **all** results in **one** user message; failed tools return `is_error: true` instead of being dropped.
- **Client vs server tools.** Client tools run in your code; server tools (web search, web fetch, code execution) run on Anthropic's infrastructure. Tool Runner (SDK beta) automates the loop for your own tools; a manual loop is better when you need approvals, custom logging or conditional execution.
- **Reliability.** `strict: true` guarantees inputs validate against the schema. Forced `tool_choice` (`any`/`tool`) returns 400 on Opus 5.5 / Sonnet 5.5 / Fable 5.1+, so use `auto` + clear instructions or structured outputs. Always parse tool inputs as JSON; never string-match.
- **Scale.** With many tools, use tool search (`defer_loading: true` on rarely used tools) so their definitions don't fill the context; programmatic tool calling lets Claude call tools from code execution and keep intermediate results out of the context.

## 2.3 Managed Agents

- **What they are.** Anthropic-hosted agents: Anthropic runs the agent loop **and** a per-session sandbox container (bash, file ops, code execution). You create a persisted, **versioned Agent** (model, system prompt, tools, skills, MCP servers) once, then start **Sessions** that reference it; sessions stream events, and you send user messages and custom tool results.
- **Building your first.** Define agent + environment (as files, synced with `ant apply`), start a session with the stored agent ID, stream events, handle `tool_confirmation` for tools that need approval, and stop when the session is idle. Never create the agent in the request path.
- **Controls.** Permission policies per tool (`always_allow`, `always_ask`, `auto`), environment networking (`limited` with `allowed_hosts`), vault credentials (secrets substituted at egress; the sandbox sees a placeholder), session budgets (hard dollar caps), memory stores, scheduled deployments (cron-driven sessions), outcomes (a grader iterates the agent against a rubric), multiagent workflows (a lead with subagents, including cheaper worker agents).
- **When to choose.** Default for agents when you do not want to host the harness and sandbox. Choose Messages API + your own loop when you must host compute yourself, need ZDR/HIPAA coverage, or are on a platform without Managed Agents.

## 2.4 Context management

- **Context is a budget.** Everything (system prompt, tool definitions, history, tool results, thinking) shares the window. More context = more cost, more latency and diluted attention (context rot). Long agent loops accumulate tool results fast.
- **Techniques.** Keep tool results short and high-signal (paginate, filter, truncate with a note); clear stale tool results (context editing `clear_tool_uses_20250919`); summarise history (server-side compaction `compact_20260112`, or `/compact` in Claude Code); offload to files or memory (memory tool, notes files, todo lists) and re-read when needed; use subagents to keep exploration out of the main context; use tool search instead of loading every tool definition.
- **Effect on cost.** Every turn re-sends the whole history: input cost grows with each turn. Prompt caching makes the stable prefix cheap (reads ~0.1×), but editing early context invalidates the cache from that point. Compaction and context editing trade cache hits for smaller prompts; design so the prefix stays stable.
- **Effect on performance.** Irrelevant or duplicated material lowers accuracy; put key instructions in the system prompt, important documents near the top, and the question at the end; restate goals after compaction.

## 2.5 Skills

- **What a skill is.** A folder with `SKILL.md` (YAML frontmatter `name` + `description`, then instructions) plus optional scripts, templates and reference files. **Progressive disclosure:** only name + description are loaded up front; the body is read when the skill is relevant; bundled files only when needed. So many skills cost little context.
- **The description is the trigger.** It must say what the skill does **and when to use it** (concrete trigger phrases and file types). A vague description means the skill never fires or fires on the wrong tasks.
- **Skills as institutional knowledge.** Capture how *your* organization does things (release checklist, brand rules, incident runbook, data conventions, internal API quirks) once, version it, review it, and let every agent and person reuse it. Deterministic steps go into bundled scripts rather than prose.
- **Sharing skills.** Personal (`~/.claude/skills/`), project (`.claude/skills/` committed to the repo), plugins (distributed via a marketplace), and the Skills API for Claude API / Managed Agents. Shared skills need an owner, versioning and change review like code.
- **Validating skills.** Check structure (valid frontmatter, name/description present, referenced files exist), test triggering (prompts that should and should not activate it), test outputs on representative tasks (evals), and check scripts are safe (no secrets, least privilege). Re-validate when the model changes.

## 2.6 Plugins

- **What a plugin is.** A distributable bundle for Claude Code that can contain skills, slash commands, subagents, hooks and MCP server configs, described by a manifest (`.claude-plugin/plugin.json`). Installed from **marketplaces** (a repo with a marketplace manifest) via `/plugin`.
- **Why.** One install gives a team a consistent setup (same skills, reviewers, hooks, MCP servers); versioned updates propagate to everyone.
- **Governance.** Admins can restrict which marketplaces/plugins are allowed through managed settings; review plugin hooks and MCP servers before approving (they run code and can access data); pin versions and validate before publishing.
