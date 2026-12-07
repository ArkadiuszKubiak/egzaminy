## Module 8: Cost and Latency Optimization at Scale — summary with explanations

Module goal: lower cost and latency without losing the quality the task needs, and prove it with measurement.

### 8.1 Choosing the model

- **Model tiers:**
  - Haiku: fast and cheapest, for classification, routing, extraction and sub-agent tasks,
  - Sonnet: a balance of quality, speed and price,
  - Opus: long-running agentic work and hard knowledge work, the default starting point for complex agents,
  - Fable: the most capable and most expensive, used when evals at higher `effort` still fall short.
- **Example prices** (per million input / output tokens; check the current pricing page before quoting): Haiku 5.5 $0.10 / $0.50 (prompts up to 100K tokens), Sonnet 5.5 $2 / $10, Opus 5.5 $4 / $20, Fable 5.2 $8 / $40. Output tokens cost about 5× input tokens.
- **Choose with evals.** Start with a strong model, build an eval, then test cheaper models or lower `effort` and keep the cheapest configuration that passes. *Why:* what counts is the **cost per successful task**, not the token price. A cheaper model that needs more attempts and turns can cost more.
- **Mix models:** a small model classifies and handles easy cases, a large one handles hard ones. An orchestrator on a strong model, sub-agents on cheaper ones. Escalate on low confidence.

### 8.2 Effort level in Claude Code

- **`effort`** controls how much the model thinks and how thorough it is (`low`, `medium`, `high`, `xhigh`, `max`). Higher = more tokens and time, usually a better result on hard tasks. Lower = faster and cheaper on simple ones.
- **In Claude Code:** `/effort` or `/model`, settings, or per subagent or skill. Low for quick edits and lookups, high for hard debugging, architecture and multi-file refactors.
- **In the API:** the `effort` parameter. On new models it's the main control of thinking depth (e.g. Opus 5.5 defaults to `medium` and thinking can't be disabled; `effort` is the only knob).
- *Rule:* pick the lowest level that passes the evals for that task type, and raise it only where it measurably helps.

### 8.3 What thinking is

- **Thinking** is the model's reasoning before the answer. On current models it's **adaptive** (`thinking: {type: "adaptive"}`): the model decides how much to think, and `effort` steers it. The old fixed `budget_tokens` is deprecated or rejected.
- **Billing:** thinking tokens are billed as **output tokens**, even when display is omitted or summarised. *Trap:* `display: "omitted"` changes what you see, not what you pay.
- **Latency:** more thinking means a longer time to the first visible answer token. Streaming and summarised thinking improve perceived latency.
- **In a tool loop**, thinking blocks are sent back unchanged along with the tool results.

### 8.4 Cheaper tool-heavy workflows

- **Where the money goes:** every turn sends the whole context: tool definitions, history and every previous tool result. Large results and many turns multiply input tokens.
- **Levers:**
  - **prompt caching** of the stable prefix (tools, system prompt, early history), with the prefix byte-identical (no timestamps, stable tool order),
  - **tool search / deferred loading** (`defer_loading: true`), so hundreds of definitions aren't sent every turn,
  - **trimming tool results:** only the needed fields, pagination, summaries,
  - **programmatic tool calling:** the model writes code that calls tools and filters results in a sandbox, so intermediate data never enters the context,
  - **context editing / compaction:** clearing old results, summarising long history,
  - **fewer turns:** better tool design (one tool that does the job instead of five "chatty" ones), parallel calls,
  - **Batches API** (about 50% cheaper) for work that doesn't need an immediate answer.
- **Measure** the `usage` fields (input, output, cache read/write) per request and per task.

### 8.5 Parallel tool calls

- **What it is:** the model returns several independent `tool_use` blocks in one response. Your code runs them **concurrently** and sends back **all results in one user message** (one `tool_result` per `tool_use_id`).
- **Gain:** fewer round trips and turns, so lower latency and fewer re-sends of the context.
- *Traps:*
  - running them one after another wastes the gain,
  - results in separate messages teach the model to stop parallelising,
  - dependent calls (B needs A's result) can't be parallelised.
  `disable_parallel_tool_use` turns parallelism off when strict ordering is required.

### 8.6 Streaming tool calls

- **Problem:** without streaming, a large tool input (a file, a long document) arrives only after it's fully generated, and the UI looks frozen.
- **Streaming** sends events during generation: text deltas and `input_json_delta` fragments. **`eager_input_streaming: true`** on a tool sends the input without server-side buffering.
- **Client duties:**
  - show progress early, but **don't run** the tool before the input is complete,
  - parse partial JSON tolerantly for display only, and validate the final input against the schema,
  - check `stop_reason` (`max_tokens` means the input may be truncated).
- *Trap:* streaming improves **perceived** latency (time to first token, progress), not token count or cost.

### Cross-cutting

- **Fast mode** (where available): faster generation from the same model at a higher price, i.e. latency bought with money.
- **Order of latency levers by risk:** settings (caching, streaming, thinking display) → loop and output changes (parallelism, fewer turns, shorter answers) → tradeoffs (lower `effort`, a smaller model, fast mode). An eval checks every change.
- **Metrics:** time to first token, time for the whole task, cost per successful task, cache hit rate, turns per task.

### Key takeaways

1. You choose the model and `effort` with evals. The goal is the lowest cost per **successful** task.
2. Routing: a cheap model for easy cases, a strong one for hard ones, escalation on low confidence.
3. Thinking is adaptive, steered by `effort` and billed as output tokens, even when you can't see it.
4. Tool cost: prefix caching, tool search, trimming results, programmatic tool calling, compaction, Batches.
5. Parallel calls: run them concurrently, all results in one message.
6. Streaming tool calls: show progress, but run the tool only after complete, validated input.
7. Fast mode and smaller models are tradeoffs. Free levers first, paid ones after.
