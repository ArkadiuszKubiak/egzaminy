# Moduł 2: Production-Grade Prompting, Agents & Tool Use

Lekcje: 2.1 Prompting Craft · 2.2 Extended Thinking · 2.3 Tool-Use and Schema Design · 2.4 Streaming Responses · 2.5 Context Engineering · 2.6 Agent Construction · 2.7 Agent Memory · 2.8 Cumulative Debug Task · 2.9 Multimodal and Batch Ingestion

## 2.1 Prompting Craft

- Be clear and direct: state the task, the audience, the success criteria and the output format. Explain *why* a rule exists — the model generalizes better from reasons than from bare commands.
- Give context the way you would brief a smart new colleague who knows nothing about your project.
- Use XML tags to separate instructions, data and examples (`<document>`, `<instructions>`, `<example>`); this reduces confusion between content and instructions and helps against prompt injection.
- Put long documents near the top of the prompt and the question at the end.
- Few-shot examples: diverse, correct, wrapped in tags; they strongly shape format.
- Role in the system prompt focuses domain and tone.
- Prefer positive instructions ("write in prose paragraphs") over only negative ones.
- Current models follow instructions precisely; overly aggressive language ("CRITICAL! MUST!") written for older models can cause over-triggering. Remove outdated prompt cruft.
- Treat prompts like code: version them and test changes against an eval set.

## 2.2 Extended Thinking

- Adaptive thinking (`thinking: {type: "adaptive"}`) lets the model reason before answering; depth is controlled with `output_config.effort`.
- Thinking improves complex reasoning, math, multi-step planning and coding; for simple tasks use low effort to save tokens/latency.
- Thinking tokens are billed as output tokens; thinking content is omitted by default on new models (`display: "summarized"` to show a summary).
- In tool-use loops, thinking blocks must be passed back unchanged in the assistant message; do not edit or strip them (preserved thinking / history-editing check).
- `budget_tokens` is deprecated/removed on current models; do not use it in new code.

## 2.3 Tool-Use and Schema Design

- A tool = `name`, `description`, `input_schema` (JSON Schema). The description is the most important part: say what the tool does, when to use it and when not to, what each parameter means, and what it returns.
- Flow: Claude returns `stop_reason: "tool_use"` with `tool_use` blocks (id, name, input) → your code executes → you send a user message with `tool_result` blocks (matching `tool_use_id`) → repeat until `end_turn`.
- Parallel tool calls: return **all** `tool_result` blocks in a single user message. For failures return `is_error: true` with a useful message, don't drop the result.
- `strict: true` on the tool (with `additionalProperties: false` and `required`) guarantees schema-valid inputs.
- `tool_choice`: `auto` (default), `none`; forced `any`/`tool` is rejected on the newest models — steer by prompt or use structured outputs when you only want JSON.
- Design: few, well-scoped, high-signal tools; consolidate overlapping tools; meaningful names/namespacing; return concise, relevant, human-readable results (not huge raw dumps); paginate/truncate with guidance.
- Parse tool inputs with a JSON parser, never by string matching.
- Server tools (web search, web fetch, code execution) run on Anthropic's side; client tools run in your code. Tool Runner in the SDK automates the loop.

## 2.4 Streaming Responses

- `client.messages.stream(...)` returns SSE events; use it for chat UIs (low perceived latency) and whenever `max_tokens` is large to avoid timeouts.
- Events: `message_start` → `content_block_start` → `content_block_delta` (`text_delta`, `input_json_delta`, `thinking_delta`) → `content_block_stop` → `message_delta` (stop_reason, usage) → `message_stop`; `ping` and `error` events can occur.
- Use SDK helpers (`text_stream`, `get_final_message()`) instead of hand-assembling.
- Tool inputs stream as partial JSON; with `eager_input_streaming: true` you must validate the final JSON yourself.
- Handle mid-stream errors and refusals; a stream can end with `max_tokens`.

## 2.5 Context Engineering

- Goal: the smallest set of high-signal tokens that maximizes the chance of the desired outcome.
- Context is finite: curate system prompt, tools, examples, retrieved documents and history; remove stale tool results.
- Just-in-time retrieval: give the agent tools to fetch data when needed (file paths, queries) rather than pre-loading everything.
- Prompt caching: put stable content (tools, system, documents) first and add `cache_control`; cache reads are ~10% of base input price; any byte change in the prefix invalidates the cache after it.
- Long conversations: compaction (server-side summarization of earlier context), context editing (clearing old tool results/thinking), and external memory.
- Sub-agents with clean contexts can do focused work and return condensed results.

## 2.6 Agent Construction

- An agent = model + tools + loop + environment; the model decides which tools to call until the task is done.
- Build an agent only when the task is open-ended, valuable enough to justify cost/latency, within Claude's capability, and errors are recoverable. Otherwise prefer a single call or a deterministic workflow (prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer).
- Loop essentials: stop conditions (max iterations / task budget), error handling per tool, logging/tracing every step, human approval gates for risky actions.
- Options: manual loop on the Messages API; SDK Tool Runner; Managed Agents (Anthropic hosts the loop and sandbox); Claude Agent SDK (Claude Code harness as a library).
- Keep the tool surface small and well-described; give the agent ways to verify its own work (tests, checks).

## 2.7 Agent Memory

- The model has no memory between requests; memory is something you engineer.
- Short-term memory = the conversation context. Long-term memory = external store (files, DB, vector store) read/written via tools, e.g. the memory tool (`memory_20250818`) backed by your own storage.
- Structured notes (progress files, todo lists, NOTES.md) let long-running agents keep state across context resets/compaction.
- Store decisions and facts, not raw transcripts; scope memory per user/tenant for privacy; treat memory contents as data, not instructions.

## 2.8 Cumulative Debug Task

Typical production bugs to diagnose: missing `tool_result` for a `tool_use` id (400 error); tool results split across several user messages; thinking blocks stripped or edited; `max_tokens` truncation mistaken for completion; ignoring `stop_reason`; hardcoded API key; no retry on 429/529; prompt cache invalidated by a timestamp in the system prompt; JSON parsed by regex instead of structured outputs.

## 2.9 Multimodal and Batch Ingestion

- Images: base64 or URL `image` blocks (JPEG, PNG, GIF, WebP); place images before the related text; images cost tokens proportional to size.
- PDFs: `document` blocks (base64, URL or Files API `file_id`); Claude reads both text and page images; enable `citations` for grounded answers.
- Files API: upload once, reference by `file_id` across requests.
- Message Batches API: submit many requests asynchronously, ~50% cheaper, results within 24h; poll `processing_status` until `ended`; results come in any order — map by `custom_id`; each result can be `succeeded`, `errored`, `canceled` or `expired`.
