## Module 1: Production Integration, Reliability & Knowledge Grounding — summary with explanations

Module goal: keep high-volume Claude integrations and retrieval pipelines reliable through failures, migrations and model changes.

### 1.1 Web search — answers from the sites you trust

- **Server tool:** `{"type": "web_search_20260318", "name": "web_search"}` in `tools`. Claude decides when to search. The API runs the search, and results come back in the same response as `web_search_tool_result` blocks. You don't write a loop to execute the tool.
  *Why it matters:* less code on your side, but you control it through parameters, not through your own search code.
- **Web fetch** (`web_fetch_20260318`) retrieves full page content, but only for URLs already present in the conversation.
- **Dynamic filtering:** the `_20260209`+ variants (Claude 4.6+) filter results with code before they enter the context, which saves tokens.
- **Trusted sources:** `allowed_domains` restricts searches to a list of sites, and `blocked_domains` excludes sites. Use one or the other, never both. Subdomains are covered.
  *Trap:* "ask the model in the prompt to use only official sites" is a request, not a mechanism. The mechanism is `allowed_domains`.
- **`max_uses`** caps the number of searches per request, which bounds cost and loop risk. You pay per search plus the tokens of the results.
- **Citations:** grounded answers carry citations (URL, title, cited text). Show them to users and log them.
- **Errors don't raise:** you get HTTP 200, and `content` is an error object (e.g. `max_uses_exceeded`), not a list of results. Check the type before indexing.
- **`pause_turn`:** a long server-tool turn may pause. Resend the conversation, with the assistant content, so Claude can continue.

### 1.2 CI/CD — integration and deployment

- **Prompts and configs as code:** system prompts, tool schemas, model IDs, `effort` and agent configs live in the repo, go through review and are deployed by the pipeline. A prompt change is a deployment.
- **Pin exact model IDs** (e.g. `claude-opus-5-5`). A model upgrade should be a deliberate, reviewed change.
- **Eval gate in CI:** every PR that touches the prompt, tools or model runs the evals. Merge or deploy is blocked when the score falls below a threshold or below the baseline by more than noise.
  *Why it matters:* without a gate, quality regressions reach production unnoticed.
- **Secrets in CI:** keys are kept in the CI secret store, per environment (separate keys or workspaces for dev, staging and prod). Short-lived credentials (Workload Identity Federation) are preferable to long-lived keys.
- **Progressive delivery:** shadow traffic, canary, feature flags, fast rollback. Compare quality, latency, cost and errors before widening the rollout.
- **Managed Agents as code:** definitions in files synced with `ant apply`. Agents are versioned and sessions pin to a specific version, so rollback means pointing to the previous version.

### 1.3 Reliability at volume

- **Error classes:**
  - 429: honour `retry-after`,
  - 529 and 5xx: retry with exponential backoff and jitter,
  - 400: fix the request, don't retry,
  - 401/403: a credentials problem, raise an alert.
- **One retry layer:** the SDK already retries (`max_retries=2`). Retries also added in your code, the queue and the gateway multiply and create a *retry storm*.
- **Idempotent tools** (idempotency keys), so a retry doesn't send an email twice or charge a card twice.
- **Circuit breaker and degraded mode:** when errors spike, stop flooding the API with requests. Serve a cached answer, a cheaper model or a job queue.
- **Refusals:** `stop_reason: "refusal"` arrives with HTTP 200, not as an exception. Server-side `fallbacks` re-run the declined request on another model within the same call.
- **Timeouts:** stream long outputs. Timeouts are retried, so total time can reach `timeout × (max_retries+1)`.
- **Batches API** for non-urgent work (~50% cheaper). Results arrive in any order, so key them by `custom_id`. Handle `errored` and `expired` results individually.
- **Limits** are counted per organization and model (RPM, ITPM, OTPM). Smooth traffic bursts with a client-side concurrency limit.

### 1.4 Retrieval and migrations

- **Grounding:** documents in XML tags or `document` blocks, an instruction to "answer only from the documents and say when the answer isn't there", Citations for verifiable quotes.
  *Trap:* Citations don't work together with structured outputs (`output_config.format`).
- **Retrieval quality first:** most bad RAG answers come from retrieval, not generation. Measure recall@k separately from answer quality. Hybrid search (embeddings + BM25), contextual chunk headers and reranking all help.
- **Freshness:** re-index when a source changes and store the document version and date in metadata. Fast-changing facts are better taken from web search restricted to trusted domains.
- **Model migration:**
  1. read the breaking changes,
  2. recount tokens with `count_tokens` if the tokenizer changed,
  3. re-tune `effort`,
  4. run the full evals,
  5. roll out in order: shadow → canary → full, with the old ID ready for rollback.
- **Deprecations:** track model retirement dates. Plan the migration before retirement, not after.

### Key takeaways

1. Trusted sources are enforced by `allowed_domains` (or `blocked_domains`), not by a request in the prompt. `max_uses` controls cost.
2. Web search errors arrive as HTTP 200 with an error object in the content.
3. Prompt, model and config are code: review, versioning, an eval gate in CI.
4. Pin the model ID. An upgrade is a separate, reviewed change with evals, shadow and canary.
5. One retry layer, backoff with jitter, idempotent tools, a circuit breaker.
6. Always check `stop_reason`. `refusal` isn't an exception, and server-side `fallbacks` are the rescue.
7. In RAG, measure and fix retrieval first, then generation.
