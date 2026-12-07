## Module 1: MSO Foundations — summary with explanations

This module lays the groundwork for the rest of the course: how a language model behaves, how to choose a model and reasoning level, which modes to use it in, and how to connect to it technically.

### 1.1 How LLMs Behave

- **Tokens** — the model reads and writes tokens (chunks of text), not characters or words. In English a token averages ~3–4 characters; other languages, code and JSON use more tokens per word.
  *Why it matters:* pricing, rate limits, latency and the context window are all measured in tokens. Use the `count_tokens` endpoint to measure, not third-party tokenizers.
- **Context window as a fixed budget** — everything in one request (system prompt, tool definitions, full history, documents, images, plus the model's own output and thinking) shares one window (currently 1M tokens).
  *Why it matters:* more context = higher cost and latency, and irrelevant material dilutes attention ("context rot"). Curate context instead of dumping everything in.
- **Statelessness** — the Messages API remembers nothing between requests. Multi-turn chat works because the client resends the whole history every time.
  *Trap:* "the model remembered it from the previous request" — no, your application had to send it again.
- **Non-determinism** — the model generates token by token; identical requests can produce different outputs. Reliability comes from prompts, structured outputs, validation and evals, not from expecting identical output.
- **Sampling** — `temperature`, `top_p`, `top_k` are removed on newer models / API versions (400 error). Behaviour is steered via the prompt and `effort`.
- **Hallucination** — the model can state falsehoods confidently. Mitigate by grounding in supplied documents, allowing "I don't know", quotes / the Citations feature, and verifying critical outputs.
- **`max_tokens`** — a hard cap on response length that the model is not aware of. Hitting it yields `stop_reason: "max_tokens"` and a truncated answer. Don't lowball it (~16K non-streaming, ~64K streaming).

### 1.2 Models & Reasoning

- **Model family:** Opus (most capable general model, default for complex work), Sonnet (balance of speed, cost and intelligence), Haiku (fastest and cheapest, for simple high-volume tasks and sub-agents), Fable (most capable, priced above Opus).
- **Choosing a model:** start with the most capable one, establish a quality bar on an eval, then test whether a cheaper model or lower `effort` holds it. Measure **cost per completed task**, not per request.
- **Model IDs** — use exact IDs (e.g. `claude-opus-5-5`). The Models API returns context window, output cap and capabilities.
- **Adaptive thinking** — `thinking: {type: "adaptive"}`: the model decides how much to reason before answering. The old `budget_tokens` is deprecated / removed on new models.
- **Effort** — `output_config.effort` (`low` → `max`) trades thoroughness for tokens and time. Low for classification and chat, high for hard coding and agentic work.
- **Thinking display** — omitted by default; `display: "summarized"` returns a summary. Thinking is billed as output tokens regardless of display.
- **Refusals** — a safety classifier may stop a response: HTTP 200 with `stop_reason: "refusal"`. Always check `stop_reason` before reading content.

### 1.3 Prompting Modes

- **System prompt vs user turn:** system = role, rules, stable context; user turn = the specific task and variable data. Stable content first (helps caching).
- **Zero-shot vs few-shot:** examples (diverse, correct, wrapped in `<example>` tags) strongly shape format and edge-case handling.
- **Single call → workflow → agent:** start at the simplest tier. Use an agent only when the task is open-ended and hard to specify up front.
- **Structured outputs** — `output_config.format` with a JSON schema (or `messages.parse()` with Pydantic) guarantees valid JSON. Better than asking "answer in JSON".
- **Prefill removed** — prefilling the assistant turn returns 400 on current models; use structured outputs or instructions instead.
- **Interactive vs batch:** streaming for chat; Message Batches API for non-urgent work (~50% cheaper, results asynchronous and in any order — join on `custom_id`).

### 1.4 Technical Substrate

- **Access:** official SDKs (Python, TypeScript, Java, Go, Ruby, C#, PHP), REST (`POST /v1/messages` with `x-api-key` and `anthropic-version` headers), cloud platforms (Bedrock, Vertex AI, Foundry) with their own clients and model-ID formats.
- **Authentication:** key from `ANTHROPIC_API_KEY`, never hardcoded.
- **Request and response shape:** `model`, `max_tokens`, `messages`, optional `system`, `tools`, `thinking`, `output_config`. The response is a list of blocks (`text`, `thinking`, `tool_use`…) — check `.type`. `usage` reports tokens.
- **Streaming (SSE):** events `message_start` → `content_block_*` → `message_delta` → `message_stop`. Use it for long outputs (avoids timeouts) and in UIs. SDK helpers (`get_final_message()`) assemble the result.
- **Async:** `AsyncAnthropic` for concurrent requests.
- **Errors:** 400 (fix the request, don't retry), 401/403 (key/permissions), 429 (rate limit — honour `retry-after`), 500/529 (retry with exponential backoff). SDKs retry twice by default. Catch specific exceptions, most specific first.
- **Stop reasons:** `end_turn`, `max_tokens`, `stop_sequence`, `tool_use`, `pause_turn`, `refusal` — every integration should handle them.

### 1.5 SDK functions and call parameters — cheat sheet

#### Client and configuration

| Item | What it does | Watch out for |
|---|---|---|
| `anthropic.Anthropic()` | Synchronous client; key from `ANTHROPIC_API_KEY` | Don't hardcode the key |
| `anthropic.AsyncAnthropic()` | Asynchronous client (`await`) | For async apps (FastAPI etc.) |
| `max_retries=` | Number of automatic retries (default 2) | Retries 408/409/429/5xx and network errors, not 400 |
| `timeout=` | Request timeout (Python: seconds, default 10 min) | Timeouts are retried too — total time can multiply |
| `client.with_options(timeout=..., max_retries=...)` | Per-call override | Doesn't change global settings |
| `base_url=` / `ANTHROPIC_BASE_URL` | Different API address (e.g. a proxy) | For Bedrock/Vertex/Foundry use their dedicated clients |

#### Main methods

| Method | Use |
|---|---|
| `client.messages.create(...)` | Basic Messages API call (returns `Message`) |
| `client.messages.create(..., stream=True)` | Raw SSE event stream |
| `client.messages.stream(...)` (context manager) | Streaming helper: `stream.text_stream`, `stream.get_final_message()` |
| `client.messages.parse(..., output_format=PydanticModel)` | Structured outputs with validation; result in `response.parsed_output` |
| `client.messages.count_tokens(...)` | Counts input tokens (`input_tokens`) for the same params as `create` |
| `client.messages.batches.create(requests=[...])` | Batch: list of `{custom_id, params}` |
| `client.messages.batches.retrieve(id)` | Status (`processing_status`: `in_progress` → `ended`) and `request_counts` |
| `client.messages.batches.results(id)` | Results (any order — join on `custom_id`) |
| `client.messages.batches.cancel(id)` | Cancel a batch |
| `client.models.list()` / `client.models.retrieve(id)` | Models and capabilities (`max_input_tokens`, `max_tokens`, `capabilities`) |
| `client.files.upload(...)` | Files API — returns an `id` used as `file_id` |
| `client.beta.messages.*` | Beta features; `betas=[...]` parameter (`anthropic-beta` header) |

#### `messages.create` parameters

| Parameter | Required | Meaning and pitfalls |
|---|---|---|
| `model` | yes | Exact ID, e.g. `claude-opus-5-5`; pin it in config |
| `max_tokens` | yes | Hard output cap (thinking included); the model isn't aware of it |
| `messages` | yes | List of `{role: "user"/"assistant", content}`; starts with `user`; `content` = string or list of blocks |
| `system` | no | System prompt: string or list of text blocks (e.g. with `cache_control`). **Not** a `system`-role message at the start of `messages` |
| `stop_sequences` | no | Strings that stop generation → `stop_reason: "stop_sequence"`, `stop_sequence` field |
| `stream` | no | `True` = response as SSE |
| `tools` | no | Tool definitions: `name`, `description`, `input_schema`, optional `strict: true`; also server tools (`type`, `name`) |
| `tool_choice` | no | `auto` (default), `none`; `any`/`tool` rejected on newest models; `disable_parallel_tool_use: true` = at most one call |
| `thinking` | no | `{type: "adaptive"}` (+ optional `display: "summarized"`); `budget_tokens` deprecated/rejected |
| `output_config` | no | `effort` (`low`…`max`) and `format` (`{type: "json_schema", schema: ...}`) for structured outputs |
| `cache_control` | no | `{type: "ephemeral"}` — request-level (auto caching) or on a block; optional `ttl: "1h"` (default 5 min); max 4 breakpoints |
| `metadata` | no | E.g. `user_id` (opaque end-user identifier, no PII) |
| `service_tier` | no | Service tier selection (e.g. `auto` / `standard_only`) |
| `inference_geo` | no | Inference location (where supported) |
| `temperature`, `top_p`, `top_k` | — | **Removed** on current models/API versions (400) |

#### Response (`Message`)

- `id`, `type: "message"`, `role: "assistant"`, `model`.
- `content` — list of blocks: `text`, `thinking`, `tool_use` (`id`, `name`, `input`), server-tool blocks, etc. Always check `block.type`.
- `stop_reason` — `end_turn`, `max_tokens`, `stop_sequence`, `tool_use`, `pause_turn`, `refusal`; `stop_sequence` — which string stopped it; `stop_details` — only on `refusal`.
- `usage` — `input_tokens`, `output_tokens`, `cache_creation_input_tokens`, `cache_read_input_tokens`.

#### Input content blocks

- `{"type": "text", "text": ...}`
- `{"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": ...}}` or `source.type: "url"`
- `{"type": "document", "source": {...}}` — PDF/text (base64, URL or `{"type": "file", "file_id": ...}`); `citations: {enabled: true}`
- `{"type": "tool_result", "tool_use_id": ..., "content": ..., "is_error": false}` — in a `user` turn

#### SDK exceptions (most specific first)

`BadRequestError` (400) · `AuthenticationError` (401) · `PermissionDeniedError` (403) · `NotFoundError` (404) · `RateLimitError` (429) · `InternalServerError` (≥500) → all inherit from `APIStatusError` (`status_code`, `message`); separately `APIConnectionError` (network) and `APITimeoutError`.

### Key takeaways

1. Everything is measured in tokens: cost, limits, context window.
2. The API is stateless — the client resends history.
3. Context is a budget: less, but more relevant.
4. Most capable model and an eval first, cost optimisation second.
5. Adaptive thinking + `effort` instead of `budget_tokens` and sampling parameters.
6. Structured outputs instead of "please return JSON" and instead of prefill.
7. Always check `stop_reason`; retry 429/5xx with backoff, never 400.
8. Long outputs → streaming; non-urgent work → Batches API.
