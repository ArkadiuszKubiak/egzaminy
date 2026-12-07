# Moduł 8: Cost and Latency Optimization at Scale

Lekcje: 8.1 Choosing the right model · 8.2 Choosing the right effort level in Claude Code · 8.3 What is thinking · 8.4 Cut the cost of tool-heavy workflows · 8.5 Parallel tool calling: Cut the latency · 8.6 Streaming tool calls: No more frozen spinners

Goal of the domain: reduce cost and latency without giving up the quality the task needs, and prove it with measurements.

## 8.1 Choosing the right model

- **Tiers.** Haiku (fast, cheapest: classification, routing, extraction, sub-agent tasks), Sonnet (strong balance of quality, speed and price), Opus (long-running agentic coding and hard knowledge work; the default starting point for complex agents), Fable (most capable, highest price: move up only when evals at higher effort still fall short).
- **Illustrative list prices (per million input / output tokens; check the current pricing page before quoting):** Haiku 5.5 $0.10 / $0.50 (prompts ≤100K tokens), Sonnet 5.5 $2 / $10, Opus 5.5 $4 / $20, Fable 5.2 $8 / $40. Output tokens cost about 5× input tokens.
- **Choose by evals, not by name.** Start from a capable model, build an eval, then try cheaper models (or lower effort) and keep the cheapest configuration that still passes. Measure **cost per successful task**, not cost per token: a cheaper model that needs more retries or turns can cost more.
- **Mix models.** Route by difficulty: a small model classifies or handles easy cases, a large model handles hard ones; orchestrator on a strong model, sub-agents on cheaper ones; escalate on low confidence.

## 8.2 Choosing the right effort level in Claude Code

- **Effort** controls how much the model thinks and how thorough it is (`low`, `medium`, `high`, `xhigh`, `max`). Higher effort = more tokens, more time, usually better results on hard tasks; lower effort = faster and cheaper for simple tasks.
- **In Claude Code** set it with `/effort` or `/model`, in settings, or per subagent/skill. Use lower effort for quick edits, lookups and routine changes; higher for difficult debugging, architecture and multi-file refactors.
- **On the API** it is the `effort` parameter (`output_config`); on recent models it is the main control of thinking depth (e.g. Opus 5.5 defaults to `medium` and its thinking can't be disabled — effort is the knob).
- **Rule:** effort is a quality/cost/latency dial — pick the lowest level that passes your evals for that task type, and raise it only where it measurably helps.

## 8.3 What is thinking

- **Thinking** is the model's reasoning before the answer. On current models it is **adaptive** (`thinking: {type: "adaptive"}`): the model decides how much to think, guided by effort. The old fixed `budget_tokens` is deprecated or rejected on new models.
- **Billing.** Thinking tokens are billed as **output tokens**, even when the displayed thinking is omitted or summarised (`display: "omitted"` / `"summarized"` changes what you see, not what you pay).
- **Latency.** More thinking = longer time to the first visible answer token. Streaming and summarised thinking help perceived latency.
- **In tool loops**, thinking blocks must be passed back unchanged with the tool results; editing or dropping them breaks continuity.

## 8.4 Cut the cost of tool-heavy workflows

- **Where the money goes.** Every turn re-sends the whole context: tool definitions, history and every previous tool result. Large tool results and many turns multiply input tokens.
- **Levers:**
  - **Prompt caching** for the stable prefix (tools, system prompt, early history); keep the prefix byte-identical (no timestamps, stable tool order). Cache reads are a small fraction of the input price.
  - **Tool search / deferred loading** (`defer_loading: true`) so hundreds of tool definitions aren't sent every turn.
  - **Trim tool results**: return only needed fields, paginate, summarise; don't dump whole files or JSON blobs.
  - **Programmatic tool calling**: the model writes code that calls tools and filters results in a sandbox, so intermediate data never enters the context.
  - **Context editing / compaction**: clear stale tool results, summarise long histories.
  - **Fewer turns**: better tool design (one tool that does the job vs five chatty ones), parallel calls, clear instructions.
  - **Batches API** (~50% cheaper) for work that doesn't need an immediate answer.
- **Measure** with `usage` (input, output, cache read/write tokens) per request and per task.

## 8.5 Parallel tool calling: Cut the latency

- **What.** The model can request several independent tool calls in one response (several `tool_use` blocks). Your code runs them **concurrently** and returns **all results in one user message** (one `tool_result` per `tool_use_id`).
- **Gains.** Fewer round trips and turns → lower latency and fewer re-sends of context (lower cost).
- **Pitfalls.** Running the calls sequentially wastes the gain; returning results in separate messages teaches the model to stop parallelising. Dependent calls (B needs A's output) can't be parallel. `disable_parallel_tool_use` turns it off when needed (e.g. strict ordering).
- **Encourage it** with a short instruction ("when calls are independent, make them in parallel") and tools that are independent by design.

## 8.6 Streaming tool calls: No more frozen spinners

- **Problem.** Without streaming, a large tool input (a file, a long document) arrives only after it is fully generated — the UI looks frozen.
- **Streaming** sends events as tokens are produced: text deltas and `input_json_delta` fragments of tool input. With **`eager_input_streaming: true`** on a tool, input streams without server-side buffering.
- **Client responsibilities.** Show progress early, but **don't execute** a tool until its input is complete; parse partial JSON tolerantly for display only, then validate the final input against the schema; check `stop_reason` (`max_tokens` means the input may be truncated).
- **Streaming improves perceived latency** (time to first token, progress), not total tokens or cost. Use it also to avoid timeouts on long outputs.

## Cross-cutting

- **Fast mode** (where available) buys faster output from the same model for a higher price — a latency lever paid in dollars.
- **Latency levers ranked by risk:** settings (caching, streaming, thinking display) → loop/output changes (parallel calls, fewer turns, shorter outputs) → tradeoffs (lower effort, smaller model, fast mode). Every change is checked against an eval.
- **Metrics:** time to first token, total time per task, cost per successful task, cache hit rate, turns per task.
