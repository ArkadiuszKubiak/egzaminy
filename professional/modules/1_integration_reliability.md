# Moduł 1: Production Integration, Reliability & Knowledge Grounding

Lekcje: 1.1 Web search: Answers from the sites you trust · 1.2 CI/CD integration and deployment · 1.3 Reliability at volume (uzupełnienie z opisu domeny) · 1.4 Retrieval & migrations (uzupełnienie z opisu domeny)

Goal of the domain: keep high-volume Claude integrations and retrieval pipelines reliable through failures, migrations and model changes.

## 1.1 Web search: Answers from the sites you trust

- **Server tool.** Web search is an Anthropic-hosted server tool: declare `{"type": "web_search_20260318", "name": "web_search"}` in `tools`; Claude decides when to search, the API runs the search and returns `web_search_tool_result` blocks in the same response. No client-side loop to execute it. Web fetch (`web_fetch_20260318`) retrieves full page content, but only for URLs already present in the conversation.
- **Dynamic filtering.** The `_20260209`+ variants (Claude 4.6 and later) filter results with code before they reach the context, which saves tokens; older models use the basic `web_search_20250305` / `web_fetch_20250910`.
- **Trusted sources.** `allowed_domains` restricts searches to a list of sites (e.g. your docs, a regulator, a vendor knowledge base); `blocked_domains` excludes sites. Use one or the other, not both. Subdomains are covered. This is the main control for "answers from the sites you trust".
- **Cost and loop control.** `max_uses` caps how many searches one request can run; each search is billed per use plus the tokens of results that enter the context. `user_location` localizes results.
- **Citations.** Responses grounded in web results carry citations (URL, title, cited text). Show them to users and log them; for regulated answers, require that every claim is backed by a citation from an allowed domain.
- **Errors don't raise.** A failed search returns HTTP 200 with a `web_search_tool_result` whose `content` is an error object (e.g. `error_code: "max_uses_exceeded"`), not a list of results. Branch on the type before indexing.
- **`pause_turn`.** Long server-tool turns may stop with `stop_reason: "pause_turn"`; resend the conversation (including the paused assistant content) to let Claude continue.
- **Org-level controls.** Admins can enable/disable web search for the organization; in Managed Agents the environment's `allowed_hosts` (limited networking) also restricts web tools.

## 1.2 CI/CD integration and deployment

- **Prompts and configs as code.** System prompts, tool schemas, model IDs, effort levels and agent configs live in version control, are reviewed like code and deployed through the same pipeline. A change to a prompt is a deployment.
- **Pin exact model IDs** (e.g. `claude-opus-5-5`, no invented date suffixes) so behaviour does not change underneath you; a model upgrade is an explicit, reviewed change.
- **Eval gate in CI.** Every PR that touches prompts, tools or model settings runs the eval suite; merge/deploy is blocked if scores drop below thresholds or below the baseline beyond noise. Deterministic unit tests (parsers, tool handlers) run with a mocked API; model behaviour is checked by evals.
- **Secrets in CI.** API keys come from the CI secret store, scoped per environment (separate keys/workspaces for dev, staging, prod), never committed. Prefer short-lived credentials (e.g. Workload Identity Federation) over long-lived keys where available.
- **Progressive delivery.** Shadow traffic (new version runs on copies of real requests, output not shown), canary (small % of users), feature flags and fast rollback. Compare quality, latency, cost and error rate between versions before widening the rollout.
- **Managed Agents as code.** Agent and environment definitions stored as files and synced with `ant apply`; agents are versioned objects and sessions pin to a version, so a rollout = new version, rollback = point sessions back to the previous version.

## 1.3 Reliability at volume

- **Error classes.** 429 rate limit (honour `retry-after`), 529 overloaded and 5xx (retry with exponential backoff + jitter), 400 (fix the request, never retry blindly), 401/403 (credentials/permissions, page someone), 413 (request too large).
- **One retry layer.** The SDK already retries (default `max_retries=2`); adding retries in your code, the queue and the gateway multiplies attempts (retry storms). Choose one owning layer and cap total attempts.
- **Idempotency.** Make tool side effects idempotent (idempotency keys) so that a retried request or a repeated tool call does not double-charge, double-send or double-write.
- **Circuit breakers and degradation.** When the error rate spikes, stop hammering the API, serve a degraded mode (cached answer, simpler model, queued job, "try later") and recover gradually.
- **Refusals.** Check `stop_reason` before reading `content`. `refusal` is HTTP 200, not an exception; server-side `fallbacks` (`fallbacks: "default"` with the `server-side-fallback-2026-07-01` beta) re-run a declined request on another model inside the same call.
- **Timeouts and streaming.** Stream long outputs (SDKs require streaming for very large `max_tokens`); set client timeouts deliberately; timeouts are retried, so wall-clock can reach `timeout × (max_retries+1)`.
- **Queues and batch.** Non-urgent volume goes through the Message Batches API (~50% cheaper, results in any order — key by `custom_id`, handle `errored` / `expired` results individually).
- **Rate limits** are per organization and model (RPM, input TPM, output TPM). Cached input tokens may not count toward ITPM. Smooth bursts with client-side concurrency limits.

## 1.4 Retrieval and migrations

- **Grounding.** Put retrieved documents in the prompt (in XML tags or `document` blocks), instruct the model to answer only from them and to say when the answer is not there; enable Citations (`citations: {enabled: true}` on document blocks) for verifiable quotes. Citations are incompatible with structured outputs (`output_config.format`).
- **Retrieval quality first.** Most wrong RAG answers come from retrieval, not generation: measure retrieval (recall@k, whether the right chunk was retrieved) separately from answer quality. Hybrid search (embeddings + BM25), contextual chunk headers and reranking improve recall.
- **Freshness and stale indexes.** Re-index on source change; record document version/date in metadata; for fast-changing facts, prefer web search restricted to trusted domains over a stale index.
- **Model migration checklist.** Read the migration notes (breaking changes: e.g. on Opus 5.5 thinking cannot be disabled and effort defaults to `medium`; forced `tool_choice` `any`/`tool` returns 400; prefill returns 400; sampling parameters removed), re-baseline token counts with `count_tokens` when the tokenizer changes, re-tune effort, re-run the full eval suite, then shadow → canary → full rollout, keeping the old model ID ready for rollback.
- **Deprecations.** Track model deprecation and retirement dates; a retired model ID returns errors, so migrations must be planned before retirement, not after.
