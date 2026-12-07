## Module 2: Advanced Agent Architecture & Orchestration — summary with explanations

Module goal: orchestrate durable multi-agent systems and evolve the architecture based on evidence from production.

### 2.1 Subagents

- **What they are:** a separate Claude instance with its **own context window**, its own prompt, a restricted tool set and optionally a different model. The orchestrator delegates a task, and the subagent hands back only a **condensed result**. In Claude Code they're defined in Markdown files with YAML frontmatter (`name`, `description`, `tools`, `model`) in `.claude/agents/` (project) or `~/.claude/agents/` (user).
- **Why:**
  1. context isolation: searching, reading logs and dozens of files happens outside the main thread,
  2. parallelism: independent tasks run at the same time,
  3. specialization: a narrow prompt and minimal tools per role,
  4. cost: a cheaper model for reading.
  *Why it matters:* the parent sees the conclusion, not the file dumps.
- **Costs:** every subagent starts cold and has to re-derive context. Multi-agent systems multiply total token use and add new failure modes: duplicated work, conflicting edits, details lost in summaries.
- **Design:**
  - a specific `description` that says **when** to use it (automatic delegation depends on it),
  - a single responsibility,
  - minimal tools (a reviewer gets Read/Grep/Glob, no Write/Bash),
  - an explicit **output contract**: what to return, in what format, with evidence or paths.
- **The delegation brief must be self-contained:** the subagent doesn't see the parent's conversation. Give the goal, context, constraints, the definition of "done" and the output format.
  *Trap:* "do what we discussed" leaves the subagent with no context.
- **When not to use them:** for small tasks of a few calls, for tightly coupled sequential edits of the same files, or when the parent needs the raw details anyway.
- **Patterns:** orchestrator-workers, fan-out/fan-in, pipeline, a verifier subagent. Keep the hierarchy shallow.

### 2.2 Tool use

- **The loop:**
  1. Claude returns `tool_use` blocks (`stop_reason: "tool_use"`),
  2. your code executes them,
  3. in the next user message you send back `tool_result` with the matching `tool_use_id`,
  4. you repeat until `end_turn`.
- **Parallel calls:** **all** results in **one** message. Report a failure with `is_error: true` rather than dropping the result.
- **Client vs server tools:** web search, web fetch and code execution run on Anthropic's side. Tool Runner (SDK) automates the loop. A manual loop is better when you need approvals, custom logging or conditional execution.
- **Reliability:** `strict: true` guarantees schema-valid input. Forced `tool_choice` (`any`/`tool`) returns a 400 on Opus 5.5 and Sonnet 5.5, so use `auto` with an instruction or structured outputs.
- **Scale:** tool search (`defer_loading: true`) when there are many tools. Programmatic tool calling keeps intermediate results out of the context.

### 2.3 Managed Agents

- **What they are:** Anthropic hosts the agent loop **and** a per-session container (bash, files, code). You create a versioned **Agent** once (model, prompt, tools, skills, MCP), then start **Sessions** that reference it and stream events.
- **Your first agent:** definitions in files (`ant apply`), a session with the stored agent ID, `tool_confirmation` handling for tools that need approval, finish when the session goes idle. Never create the agent in the request-handling path.
- **Controls:**
  - permission policies (`always_allow` / `always_ask` / `auto`),
  - `limited` networking with `allowed_hosts`,
  - **vault** (the secret is substituted at egress, and the sandbox sees only a placeholder),
  - a session budget in dollars,
  - memory stores, schedules (cron), outcomes (a grader with a rubric), multi-agent workflows.
- **When not to use them:** when you must host the compute yourself, need ZDR/HIPAA, or the platform doesn't support Managed Agents. Then it's the Messages API and your own loop.

### 2.4 Context management

- **Context is a budget:** every turn sends the whole history, so input cost grows with each turn. Irrelevant material lowers accuracy (context rot).
- **Techniques:**
  - short, high-value tool results (pagination, filtering),
  - context editing (`clear_tool_uses_20250919`) clears old results,
  - compaction (`compact_20260112`, `/compact` in Claude Code) summarizes history,
  - notes and memory in files,
  - subagents for exploration,
  - tool search.
- **Caching vs editing context:** a stable prefix is cheap (reads ~0.1×), but any edit to early context invalidates the cache from that point.
  *Trap:* "I'll put a timestamp at the start of the system prompt" turns caching off.

### 2.5 Skills

- **Structure:** a folder with `SKILL.md` (frontmatter `name` + `description`, then instructions) plus scripts, templates and reference files.
- **Progressive disclosure:** only the name and description load at startup, the body only when the skill is needed, and files only on demand. So many skills cost little.
- **The description is the trigger:** it must say what the skill does **and when to use it**. A vague description means the skill never fires, or fires in the wrong place.
- **Institutional knowledge:** release checklists, brand rules, runbooks, data conventions, quirks of internal APIs. Write them down once, version them and review them. Deterministic steps go into scripts, not prose.
- **Sharing:**
  - personal: `~/.claude/skills/`,
  - project: `.claude/skills/` in the repo,
  - via plugins (marketplace),
  - Skills API for the Claude API and Managed Agents.
- **Validation:**
  - structure: the frontmatter and the files the skill references exist,
  - trigger tests: prompts that should and shouldn't activate it,
  - output evals,
  - script safety,
  - re-validation after a model change.

### 2.6 Plugins

- **What they are:** a Claude Code bundle of skills, commands, subagents, hooks and MCP server configs, with a `.claude-plugin/plugin.json` manifest. Installed from a **marketplace** with the `/plugin` command.
- **Why:** a consistent setup for the whole team and versioned updates.
- **Governance:**
  - managed settings restrict the allowed marketplaces and plugins,
  - review a plugin's hooks and MCP servers before approval (they run code),
  - pin versions.

### Key takeaways

1. Subagent = separate context + narrow tools + an output contract. Gain: isolation and parallelism. Cost: more tokens and a cold start.
2. The brief for a subagent must be self-contained. `description` decides delegation.
3. Results of parallel tools go back in one message, and errors via `is_error: true`.
4. Managed Agents: a versioned Agent → Sessions. A vault instead of secrets in the sandbox, permission policies, session budgets.
5. Context is a budget: compaction, clearing tool results, notes, subagents. A stable prefix for the cache.
6. Skill: the description is the trigger, progressive disclosure, institutional knowledge versioned like code.
7. A plugin is a bundle of skills, commands, agents, hooks and MCP from a marketplace. It goes through governance and review before it's allowed.
