## Module 2: Production-Grade Prompting, Agents & Tool Use — summary with explanations

The module takes you from a first integration to a reliable agent: how to write prompts, when to use thinking, how to design tools, stream, manage context and memory, and process images, PDFs and large volumes.

### 2.1 Prompting Craft

- **Clear and direct:** task, audience, success criteria, output format. Imagine briefing a smart new colleague who knows nothing about the project.
- **Explain the "why":** the model generalises a rule better when it knows the reason (e.g. "no ellipses, because a text-to-speech engine reads this").
- **XML tags** (`<document>`, `<instructions>`, `<example>`) separate instructions from data — fewer mix-ups and better protection against prompt injection.
- **Long documents at the top, question at the end.**
- **Examples (few-shot):** diverse and correct — they have a very strong effect on format.
- **Positive instructions** ("write in paragraphs") rather than only prohibitions.
- **No shouting:** "CRITICAL! MUST!" written for older models can cause over-triggering in new ones — remove that cruft.
- **Prompts are code:** version them and test changes on an eval.

### 2.2 Extended Thinking

- `thinking: {type: "adaptive"}` + `output_config.effort` — the model picks how much to reason.
- *When:* maths, multi-step planning, hard code. Low effort for simple tasks.
- Thinking tokens are billed as output; content is omitted by default (`display: "summarized"` for a summary).
- **In tool loops, pass thinking blocks back unchanged** — do not edit or drop them (preserved thinking, history-editing check).
- `budget_tokens` is deprecated/removed on new models.

### 2.3 Tool-Use and Schema Design

- **Tool = `name` + `description` + `input_schema`.** The description matters most: what it does, when to use it, when not to, parameter meanings, what it returns.
- **Flow:** `stop_reason: "tool_use"` → your code executes → a `user` message with `tool_result` blocks (matching `tool_use_id`) → repeat until `end_turn`.
- **Parallel calls:** all `tool_result` blocks in **one** user message. Tool failure → `is_error: true` with a clear message; never drop the result.
- **`strict: true`** (with `additionalProperties: false` and `required`) guarantees schema-valid input.
- **`tool_choice`:** `auto` / `none`; forced `any`/`tool` is rejected on the newest models — steer via the prompt or use structured outputs if you only need JSON.
- **Tool design:** few, well-scoped tools; merge overlapping ones; clear names; concise, relevant results (pagination, truncation with guidance) instead of raw dumps.
- Parse tool input with a JSON parser, never by string matching.
- **Server tools** (web search, web fetch, code execution) run on Anthropic's side; client tools run in your code. The SDK **Tool Runner** automates the loop.

### 2.4 Streaming Responses

- `client.messages.stream(...)` — SSE events; for chat UIs and large `max_tokens`.
- Order: `message_start` → `content_block_start` → `content_block_delta` (`text_delta`, `input_json_delta`, `thinking_delta`) → `content_block_stop` → `message_delta` (stop_reason, usage) → `message_stop`; `ping` and `error` may occur.
- Use SDK helpers (`text_stream`, `get_final_message()`).
- Tool input streams as partial JSON; with `eager_input_streaming` you validate the final JSON yourself.
- Handle mid-stream errors and `max_tokens`/`refusal` endings.

### 2.5 Context Engineering

- Goal: **the smallest set of high-signal tokens** that maximises the chance of a good outcome.
- **Just-in-time retrieval:** give the agent tools to fetch data instead of pre-loading everything.
- **Prompt caching:** stable content first + `cache_control`; cache reads cost ~10% of input price; any byte change in the prefix invalidates the cache after it.
- **Long sessions:** compaction (server-side summarisation of earlier context), context editing (clearing old tool results), external memory.
- **Sub-agents** with clean contexts do focused work and return a summary.

### 2.6 Agent Construction

- **Agent = model + tools + loop + environment.**
- Build an agent only if: the task is open-ended, the value justifies the cost, the model can do it, and errors are recoverable. Otherwise: a single call or a workflow (chaining, routing, parallelisation, orchestrator-workers, evaluator-optimizer).
- **Essentials:** stop conditions (iteration limit / task budget), per-tool error handling, logging/tracing, human approval gates for risky actions.
- **Options:** manual loop, Tool Runner (SDK), Managed Agents (Anthropic hosts the loop and sandbox), Claude Agent SDK (Claude Code harness as a library).
- Give the agent a way to **verify its own work** (tests, checks).

### 2.7 Agent Memory

- The model does not remember between requests — memory is **engineered**.
- Short-term = conversation context; long-term = external store read/written via tools (e.g. the memory tool `memory_20250818` backed by your storage).
- Structured notes (progress files, todo lists) carry state across context resets/compaction.
- Store decisions and facts, not raw transcripts; isolate memory per user/tenant; memory content is **data, not instructions**.

### 2.8 Cumulative Debug Task — typical production bugs

Missing `tool_result` for a `tool_use` (400) · tool results split across several messages · thinking blocks stripped/edited · `max_tokens` truncation mistaken for completion · ignoring `stop_reason` · key in code · no retries on 429/529 · cache invalidated by a timestamp in the system prompt · JSON parsed by regex instead of structured outputs.

### 2.9 Multimodal and Batch Ingestion

- **Images:** `image` blocks (base64 or URL; JPEG, PNG, GIF, WebP); image before the related text; cost grows with size.
- **PDF:** `document` blocks (base64, URL, `file_id`); the model reads text and page images; `citations` for grounded answers.
- **Files API:** upload once, reference by `file_id` across requests.
- **Batches API:** ~50% cheaper, results within 24 h; poll `processing_status` until `ended`; join results on `custom_id`; types: `succeeded`, `errored`, `canceled`, `expired`.

### Key takeaways

1. A clear prompt with context and reasons beats shouty rules.
2. XML tags separate data from instructions.
3. The tool description is the most important part of its definition.
4. All `tool_result` blocks in one message; failures as `is_error: true`.
5. Pass thinking blocks back unchanged.
6. Context: small, relevant, with a cached stable prefix.
7. An agent only when a simpler tier won't do — with limits and gates.
8. Agent memory = external store + notes; treat it as data.
