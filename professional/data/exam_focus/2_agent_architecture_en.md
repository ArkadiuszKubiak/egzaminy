## 🎯 Module 2 — key exam topics

**Exam domain:** Advanced Agent Architecture and Orchestration. The official weight is not known, but it's the longest course in the path (11 lessons), so expect many questions. Probabilities are an estimate.

Each topic follows the same layout: a typical **scenario**, the **correct answer** with reasoning, **why the wrong answers are wrong**, and **how to recognise it**.

---

### Very high probability

#### 1. When to use a subagent, and when not

**Scenario:** an agent must analyse logs from 40 microservices and find the common cause of errors. A single agent fills its context after a dozen services and starts losing details.

**Correct answer:** orchestrator + subagents. Each subagent analyses some of the services in **its own clean context** and returns a short summary with evidence. The orchestrator combines the conclusions.

- A subagent makes sense when work is **broad, parallel, mostly read-only and can be isolated** (research, reviewing many files, log analysis).
- Gain: the orchestrator's context stays clean, and parts can run in parallel.
- Cost: more tokens overall (each subagent has its own prompt and cold start) and an extra coordination step.

**Why the wrong answers are wrong:**
- **"A bigger context window"**: a longer context still gets cluttered (context rot) and costs on every turn.
- **"A subagent for every small step"**: the overhead (prompt, cold start, summary) outweighs the gain.
- **"Several subagents editing the same files in parallel"**: write conflicts. Sequential edits to the same files belong to one agent.

**How to recognise it:** "many independent sources", "context overflows", "in parallel" → subagents. "Small change", "steps depend on each other", "the same file" → one agent.

---

#### 2. Designing a subagent

**Scenario:** the team added a "code-reviewer" subagent, but the main agent almost never calls it, and when it does, results are chaotic.

**Correct answer:** a well-defined subagent has four elements:

```markdown
---
name: code-reviewer
description: Use after code changes to review the diff for bugs, security
  issues and missing tests. Not for style (the linter handles it).
tools: Read, Grep, Glob
---
Return: a ranked list of findings, each with file:line, evidence and a fix.
```

1. **The `description` says *when* to use it** (and when not). The model decides on delegation from it.
2. **Minimal tools**: a reviewer is read-only, with no `Edit` or `Bash`.
3. **An output contract**: format, evidence, paths and lines, so the orchestrator can act on the result.
4. **A self-contained brief** at invocation: the subagent can't see the parent conversation, so it gets the goal, context and criteria.

**Why the wrong answers are wrong:**
- **"description: helpful reviewer"**: doesn't say when to use it, so the model doesn't pick it.
- **"Full permissions just in case"**: a larger blast radius with no need.
- **A "continue the task" brief**: the subagent doesn't know the context.

**How to recognise it:** "subagent isn't invoked" → `description`. "Does too much / unsafely" → tools. "Useless results" → output contract and brief.

---

#### 3. Context management in long loops

**Scenario:** a research agent makes 60 tool calls. Cost rises with each turn, and after about 40 turns answers refer to outdated results.

**Correct answer:** limit what enters the context and clear what's no longer needed:
- **trimming and paginating tool results** (only the needed fields),
- **context editing**: removing old tool results,
- **compaction**: summarising history when the context grows,
- **notes in files / memory**: durable findings outside the context,
- **subagents** for isolated work,
- **tool search** (`defer_loading`) when there are very many tools.

*Why:* every turn sends the whole history, so cost grows quadratically with turn count, and old results distract the model.

**Mind the cache:** changes at the start of the context invalidate the prefix cache. Clearing and compaction have a cost, so do them when the gain is larger.

**Why the wrong answers are wrong:**
- **"A bigger model / higher `effort`"**: pricier, and the problem stays.
- **"Restart the agent every 10 turns"**: loses progress.

**How to recognise it:** "cost rises with each turn", "quality drops after many calls" → context hygiene.

---

#### 4. Managed Agents vs your own loop

**Scenario:** a company wants an agent that works for hours on a repository in a sandbox, uses secrets for internal APIs and has a per-session budget. The team is small and doesn't want to run infrastructure.

**Correct answer:** **Managed Agents**: a hosted harness and sandbox, with:
- **a versioned agent definition** (created once, not per request),
- **sessions** as the unit of work,
- **a vault** for secrets: the sandbox gets only a placeholder, and the secret is substituted on egress,
- **permission policies** for tools,
- **session budgets** (cost, time).

**When your own loop (Messages API / Agent SDK):** requirements like ZDR, running on your own infrastructure, full control of the loop, a very simple case.

**Why the wrong answers are wrong:**
- **"Secrets in the system prompt"**: the model sees them and can leak them.
- **"`agents.create` on every request"**: no versioning, needless overhead.
- **"Our own harness, it always gives more control"**: for a small team that's maintenance cost with no benefit.

**How to recognise it:** "long tasks", "sandbox", "no infrastructure of our own", "secrets" → Managed Agents with a vault. "ZDR", "on-prem" → your own loop.

---

#### 5. Skills as institutional knowledge

**Scenario:** everyone on the team prepares release notes differently. The company wants Claude to always follow the company process.

**Correct answer:** a **skill** (`SKILL.md` plus optional scripts and templates) with a precise description:

```markdown
---
name: release-notes
description: Use when preparing release notes or a changelog for a version.
  Follows the company template and pulls merged PRs since the last tag.
---
```

- **The description is the trigger**: the model sees only the name and description, and loads the full content only when the skill fits (**progressive disclosure**). So many skills cost little context.
- A skill captures **institutional knowledge** in one place, versioned and reviewed.
- **Validation** before distribution (e.g. in a plugin): correct structure, whether the skill triggers on the right requests (and not on the wrong ones), evals of the results.

**Why the wrong answers are wrong:**
- **"Description: useful tools"**: it will never trigger accurately.
- **"Paste the whole process into CLAUDE.md"**: takes context in every session, even when it's not needed.
- **"Everyone pastes the instruction into their prompt"**: inconsistent.

**How to recognise it:** "repeatable process", "team knowledge", "consistently" → a skill. "The skill doesn't trigger" → the description.

---

### High probability

#### 6. Tool use mechanics

**Scenario:** the tool loop is unstable: the model sometimes repeats the same calls and sometimes "forgets" a result.

**Correct answer:** all results of parallel calls in **one** user message (one `tool_result` per `tool_use_id`). Return a tool error as a `tool_result` with `is_error: true` and a description (don't drop it). `strict: true` enforces schema-conformant input. On the newest models a forced `tool_choice` returns 400, so steer the model with descriptions and instructions.

**Trap:** dropping a failed call. The model doesn't know what happened and guesses.

#### 7. Plugins and governance

**Scenario:** a company wants to distribute a set of skills, commands, agents, hooks and MCP servers to 200 developers.

**Correct answer:** a **plugin** in a company **marketplace**. Managed settings restrict the allowed marketplaces and MCP servers. Hooks and MCP servers go through review, because they run code with the user's permissions.

**Trap:** installing plugins from any source, or copying files to everyone by hand.

#### 8. Evolving the architecture on evidence

**Scenario:** the team designs a 6-agent system from day one "so it scales".

**Correct answer:** start with the simplest thing (one call, a workflow or one agent). Add complexity (subagents, parallelism) when **traces and evals** show a specific bottleneck: an overflowing context, time, a need for specialisation.

**Trap:** "more agents = better". Tokens, failure modes and debugging difficulty multiply.

---

### Common traps

- "Let's add more agents, it'll be better". Better context or a better tool is often enough.
- A subagent with full write permissions "just in case".
- A "continue the task" brief with no context.
- A skill description like "useful tools" will never trigger the skill.
- Dynamic data (time, request ID) at the start of the system prompt breaks the cache.
- Creating the agent (`agents.create`) on every request instead of once, with versioning.
- Secrets in the prompt instead of the vault.
