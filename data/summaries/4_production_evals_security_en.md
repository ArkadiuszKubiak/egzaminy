## Module 4: Production Engineering, Evals & Security — summary with explanations

Goal of the module: prove that an agent that works in development holds up under real production traffic — measurable quality, predictable cost and latency, graceful failure and security.

### 4.2 Evals & Judges

- **Success criteria first:** specific, measurable, achievable, relevant (e.g. "≥95% correct category on the labelled set", "p90 latency < 3 s").
  *Why:* without criteria you can't tell whether a change helped.
- **Eval set:** representative real inputs + edge cases + adversarial cases; a separate **held-out test set** so you don't overfit the prompt to known examples.
- **Grading methods, in order of preference:**
  1. **Code-based** — exact match, regex, JSON schema validation, unit tests. Fast, cheap, deterministic.
  2. **LLM-as-judge** — grade open-ended output against a **rubric**; ask for reasoning before the score, **calibrate against human labels**, watch for position and length bias.
  3. **Human** — the gold standard, slow and expensive; use it to calibrate the others.
- **Run evals on every prompt/model change** (regression testing). Many cases with automated grading beat a few hand-checked ones.

### 4.3 Testing & Tracing

- Unit-test deterministic code (parsers, tool handlers); mock the API in unit tests and check model behaviour with evals.
- **Trace every step:** inputs, outputs, tool calls, `stop_reason`, token usage, latency, `request-id`. The SDKs integrate with OpenTelemetry.
- Log `usage` (input, output, cache read/write) — monitor cost and cache hit rate.

### 4.4 Failure Handling & Model Selection

- **Errors:** 429 (honour `retry-after`), 529/5xx (retry with exponential backoff + jitter), 400 (fix, don't retry), 401/403 (configuration/permissions).
- **`stop_reason`:** `max_tokens` (raise or continue), `refusal` (fallback model or graceful message), `pause_turn` (resume).
- Stream long requests and set sensible timeouts.
- **Validate output** (structured outputs, schemas) and have fallback paths: retry, alternative model, human escalation.
- **Model selection:** most capable first → quality on eval → test cheaper models/lower effort; consider latency, cost per completed task, context needs. Server-side fallbacks for refusals.

### 4.5 Cost & Orchestration

- **Free wins first:** prompt caching (stable prefix, `cache_control`, reads ~0.1× price), trimming unneeded context, right-sized `max_tokens`, Batches API for non-urgent work (~50% off).
- **Then trade-offs:** lower `effort`, cheaper model for sub-tasks (Haiku/Sonnet workers, Opus orchestrator), routing by difficulty.
- **Patterns:** prompt chaining, routing, parallelisation (sectioning/voting), orchestrator-workers, evaluator-optimizer. Parallel sub-agents cut latency but multiply tokens.
- **Rate limits** are per organisation/model (RPM, ITPM, OTPM); cached tokens may not count toward the ITPM limit.

### 4.6 Security

- **Prompt injection:** untrusted content (web pages, emails, documents, tool results) can contain instructions. Defences: separate data from instructions (XML tags), treat tool output as data, least-privilege tools, human confirmation for consequential actions, output filtering, sandboxing.
  *Key:* it can't be solved by prompting alone — you need layered defence.
- **Secrets:** keys in env vars / vaults, never in code or prompts; rotation; separate keys per environment; workspaces and spend limits.
- **Data protection:** minimise PII, redact; retention settings (ZDR where available); tenant isolation in memory/RAG.
- **Agent sandboxing:** restricted filesystem and network, permission rules, hooks blocking dangerous commands, no `bypassPermissions` outside an isolated container.
- **Output handling:** never execute generated code/SQL/commands without validation; escape output rendered in HTML.
- **Jailbreaks / abuse:** input moderation (e.g. Haiku as a fast pre-screen), clear system prompt policies, monitoring.

### 4.7 Cumulative Task

Prototype → success metrics → eval set and graders → tracing and cost logging → retries, fallbacks, `stop_reason` handling → caching and model routing → threat modelling and hardening → re-run evals and compare against baseline before shipping.

### Key takeaways

1. Success criteria before building; measurable and specific.
2. Grading: code > rubric-based LLM judge (calibrated) > human (for calibration).
3. Run evals on every prompt/model change; keep a held-out set.
4. Retry 429/5xx with backoff; fix 400; always handle `stop_reason`.
5. Cost: caching, context trimming and Batches first; then effort and cheaper models.
6. Prompt injection: layered defence, data ≠ instructions, least privilege, human for important actions.
7. Secrets out of code and prompts; separate keys per environment.
8. Never execute model output without validation.
