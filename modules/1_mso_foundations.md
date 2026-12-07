# Moduł 1: MSO Foundations

Lekcje: 1.1 How LLMs Behave · 1.2 Models & Reasoning · 1.3 Prompting Modes · 1.4 Technical Substrate

## 1.1 How LLMs Behave

- **Tokens.** Claude reads and writes tokens, not characters or words. A token is a chunk of text (on average ~3-4 characters of English; other languages, code and JSON often use more tokens per word). Pricing, rate limits, latency and the context window are all measured in tokens. Use the token counting endpoint (`POST /v1/messages/count_tokens`) to measure, never a third-party tokenizer.
- **Context window as a fixed budget.** Everything the model sees in one request (system prompt, tool definitions, the full message history, documents, images, and its own output and thinking) shares one window. Current models have a 1M-token window. Input + `max_tokens` must fit. More context is not free: it costs money, adds latency, and irrelevant material can dilute attention ("context rot"), so curate what goes in.
- **Statelessness.** The Messages API is stateless: the model remembers nothing between requests. Multi-turn conversations work because the client resends the whole history each time (user/assistant turns alternating).
- **Next-token prediction and non-determinism.** The model generates one token at a time, conditioned on everything before it. Output can vary between identical requests; do not design systems that depend on byte-identical output. Reliability comes from clear prompts, structured outputs, validation and evals, not from hoping for determinism.
- **Sampling.** Historically `temperature`, `top_p`, `top_k` controlled randomness. On current models these sampling parameters are removed (requests with them return 400 on newer models / API versions); behaviour is steered through the prompt and `effort` instead.
- **Hallucination.** Models can produce fluent but wrong statements, especially about facts not in context. Mitigations: ground the model in supplied documents, allow it to say "I don't know", ask for quotes/citations (Citations feature), and verify critical outputs.
- **`max_tokens`** is a hard per-response cap the model is not aware of. Hitting it gives `stop_reason: "max_tokens"` and a truncated answer. Don't lowball it (≈16K for non-streaming, ≈64K for streaming is a sensible default).

## 1.2 Models & Reasoning

- **Model family tiers.** Opus = most capable general model (default choice for complex work; Claude Opus 5.5 is current). Sonnet = balance of speed, cost and intelligence for everyday coding/agent work (Claude Sonnet 5.5). Haiku = fastest and cheapest, for high-volume, latency-sensitive, simple tasks and sub-agents (Claude Haiku 5.5). Fable = the most capable widely released model, priced above Opus, for the hardest long-horizon tasks.
- **Choosing a model.** Start with the most capable model to establish a quality bar, then measure whether a cheaper model or a lower effort level holds quality on your eval. Judge cost per completed task, not per request.
- **Model IDs.** Use exact IDs such as `claude-opus-5-5`; aliases and dated snapshots matter for reproducibility. Query the Models API (`client.models.list()` / `retrieve`) for context window (`max_input_tokens`), output cap (`max_tokens`) and capabilities.
- **Extended / adaptive thinking.** Models can reason before answering. Current API: `thinking: {type: "adaptive"}` — the model decides how much to think. The old `budget_tokens` style is deprecated/removed on new models. On Opus 5.5 thinking cannot be disabled.
- **Effort.** `output_config: {effort: "low"|"medium"|"high"|"xhigh"|"max"}` trades thoroughness for tokens and latency. Low for simple/classification/chat, high or xhigh for hard coding and agentic work. Default on Opus 5.5 is `medium`.
- **Thinking display.** Thinking content is `"omitted"` by default on recent models; `display: "summarized"` returns a readable summary. Thinking is billed as output tokens regardless.
- **Refusals.** A safety classifier may stop a request: HTTP 200 with `stop_reason: "refusal"` and `stop_details`. Always check `stop_reason` before reading content. Server-side `fallbacks` can retry automatically on another model.

## 1.3 Prompting Modes

- **System prompt vs user turn.** The `system` parameter sets role, rules, tone, and stable context; the user turn carries the task and variable data. Keep stable material first (helps prompt caching).
- **Zero-shot vs few-shot.** Zero-shot = instructions only. Few-shot = include examples (ideally diverse, wrapped in `<example>` tags) to show format and edge cases; examples are powerful, so they must be correct and representative.
- **Single call vs chaining vs agent.** Start with the simplest tier: one call for classification/summarization/extraction; a code-orchestrated workflow (prompt chaining, routing, parallelization) for multi-step but well-specified processes; an agent (model chooses tools in a loop) only when the task is open-ended and hard to specify in advance.
- **Structured output mode.** `output_config.format` with a JSON schema (or `client.messages.parse()` with Pydantic) guarantees schema-valid JSON — better than "please answer in JSON".
- **Prefill removed.** Prefilling the assistant turn returns 400 on current models; use structured outputs or system-prompt instructions instead.
- **Interactive vs batch.** Chat/streaming for real-time UX; Message Batches API for non-urgent bulk work at ~50% cost, results arrive asynchronously in any order (key by `custom_id`).

## 1.4 Technical Substrate

- **Access paths.** Official SDKs (Python `anthropic`, TypeScript `@anthropic-ai/sdk`, Java, Go, Ruby, C#, PHP), raw REST (`POST https://api.anthropic.com/v1/messages` with `x-api-key` and `anthropic-version` headers), and cloud platforms (Amazon Bedrock, Google Vertex AI, Microsoft Foundry), each with its own client class and model ID format.
- **Authentication.** SDK clients read `ANTHROPIC_API_KEY` (or an auth token / `ant auth login` profile) from the environment. Never hardcode keys in source.
- **Request shape.** `model`, `max_tokens`, `messages` (list of `{role, content}`), optional `system`, `tools`, `thinking`, `output_config`. Response `content` is a list of typed blocks (`text`, `thinking`, `tool_use`, ...); check `.type` before reading `.text`. `usage` reports input/output/cache tokens.
- **Streaming.** Server-Sent Events (`message_start`, `content_block_start`, `content_block_delta`, `content_block_stop`, `message_delta`, `message_stop`). Use streaming for long outputs / large `max_tokens` to avoid HTTP timeouts and to show progress; SDK helpers like `get_final_message()` assemble the final message.
- **Async.** `AsyncAnthropic` for concurrent requests in async apps; respect rate limits.
- **Errors and retries.** 400 invalid request, 401 auth, 403 permission, 404 not found, 429 rate limit (honour `retry-after`), 500/529 server/overloaded. SDKs retry 408/409/429/5xx with exponential backoff (default 2 retries). Catch specific exception classes, most-specific first; distinguish retryable from non-retryable errors.
- **Stop reasons.** `end_turn`, `max_tokens`, `stop_sequence`, `tool_use`, `pause_turn`, `refusal` — every integration should branch on them.

## 1.5 SDK functions and call parameters

- **Clients:** `anthropic.Anthropic()` (sync), `anthropic.AsyncAnthropic()` (async). Options: `max_retries` (default 2; retries 408/409/429/5xx and connection errors, not 400), `timeout` (Python seconds, default 10 min; timeouts are retried), `base_url`. Per-call override: `client.with_options(timeout=..., max_retries=...)`.
- **Methods:** `client.messages.create(...)`; `create(..., stream=True)` for raw SSE; `client.messages.stream(...)` context manager with `text_stream` and `get_final_message()`; `client.messages.parse(..., output_format=PydanticModel)` → `parsed_output`; `client.messages.count_tokens(...)` → `input_tokens`; `client.messages.batches.create(requests=[{custom_id, params}])`, `.retrieve(id)` (`processing_status` `in_progress`/`canceling`/`ended`, `request_counts`), `.results(id)` (any order), `.cancel(id)`; `client.models.list()` / `.retrieve(id)`; `client.files.upload(...)` → `file_id`; `client.beta.messages.*` with `betas=[...]` (sent as the `anthropic-beta` header).
- **`messages.create` parameters:** required `model`, `max_tokens`, `messages` (list of `{role, content}` starting with `user`; content is a string or a list of blocks). Optional: `system` (string or list of text blocks — not a `system` role message at the start of `messages`), `stop_sequences` (→ `stop_reason: "stop_sequence"` and the `stop_sequence` field), `stream`, `tools` (`name`, `description`, `input_schema`, `strict`), `tool_choice` (`auto`, `none`; `any`/`tool` rejected on newest models; `disable_parallel_tool_use`), `thinking` (`{type: "adaptive", display?}`), `output_config` (`effort`, `format: {type: "json_schema", schema}`), `cache_control` (`{type: "ephemeral", ttl?: "1h"}`, default TTL 5 minutes, max 4 breakpoints), `metadata.user_id` (opaque ID, no PII), `service_tier`, `inference_geo`. `temperature`/`top_p`/`top_k` are removed on current models.
- **Response:** `id`, `type`, `role`, `model`, `content` (blocks: `text`, `thinking`, `tool_use` with `id`/`name`/`input`), `stop_reason`, `stop_sequence`, `stop_details` (only on refusal), `usage` (`input_tokens`, `output_tokens`, `cache_creation_input_tokens`, `cache_read_input_tokens`).
- **Input blocks:** `text`; `image` (`source.type` `base64` with `media_type`/`data`, or `url`); `document` (base64/URL/`file` with `file_id`, optional `citations: {enabled: true}`); `tool_result` (`tool_use_id`, `content`, `is_error`) in a user turn.
- **Exceptions:** `BadRequestError` 400, `AuthenticationError` 401, `PermissionDeniedError` 403, `NotFoundError` 404, `RateLimitError` 429, `InternalServerError` ≥500 — all subclasses of `APIStatusError` (`status_code`, `message`); plus `APIConnectionError` and `APITimeoutError`.
