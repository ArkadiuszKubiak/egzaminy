## 🎯 Module 2 — key exam topics

**Exam domain:** Advanced Agent Architecture and Orchestration. The official weight is not known, but this is the longest course in the path (109 min), so expect many questions. Probabilities are an estimate.

### Very high probability

1. **When to use a subagent and when not to.** A subagent makes sense for broad, parallel, reading-heavy work that can be isolated (e.g. searching 40 sites, analysing many logs). It doesn't make sense for small tasks or for sequential edits of the same files. Remember the cost: more tokens and a cold start.
2. **Subagent design.** A specific `description` that says *when* to use it, minimal tools (a reviewer is read-only), an output contract (format, evidence, paths), a self-contained brief.
3. **Context management in long loops.** Recognise the symptom: cost grows every turn, quality drops after many tool calls. Remedies: trimming and paginating tool results, context editing, compaction, notes in files, subagents, tool search. Remember the effect on the cache.
4. **Managed Agents vs your own loop.** When to use the hosted harness and sandbox, and when the Messages API (ZDR, your own infrastructure, unsupported platform). Vault for secrets, permission policies, session budgets, agent versioning.
5. **Skills.** The description is the trigger, and progressive disclosure means many skills cost little context. A skill is a way to capture institutional knowledge. Validation: structure, triggering, evals.

### High probability

6. **Tool use mechanics:** all results of parallel calls in one message, `is_error: true` instead of dropping, `strict: true`, no forced `tool_choice` on the newest models.
7. **Plugins and governance:** a bundle (skills, commands, agents, hooks, MCP), marketplace, restrictions through managed settings, review of hooks and MCP servers.
8. **Evolving the architecture from evidence:** start simple (one agent or a workflow). Add complexity (subagents, parallelism) only when traces and evals show a bottleneck: an overflowing context, time, specialization.

### Common traps

- "Let's add more agents, it'll be better." It multiplies tokens and failure modes, and better context or a better tool is often enough.
- A subagent with full write permissions "just in case".
- A brief like "continue the task" with no context.
- A skill description like "useful tools" will never trigger the skill.
- Dynamic data (time, request ID) at the start of the system prompt breaks the cache.
- Creating the agent (`agents.create`) on every request instead of once, with versioning.
