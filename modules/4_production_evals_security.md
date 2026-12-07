# Moduł 4: Production Engineering, Evals & Security

Lekcje: 4.1 Introduction · 4.2 Evals & Judges · 4.3 Testing & Tracing · 4.4 Failure Handling & Model Selection · 4.5 Cost & Orchestration · 4.6 Security · 4.7 Cumulative Task

## 4.1 Introduction

Goal: prove that an agent that works in development holds up under real production traffic — measurable quality, predictable cost and latency, graceful failure, and security.

## 4.2 Evals & Judges

- Define success criteria first: specific, measurable, achievable, relevant (e.g. "≥95% correct category on the labelled set", "p90 latency < 3 s").
- Eval set: representative real inputs plus edge cases and adversarial cases; keep a held-out test split to avoid overfitting prompts.
- Grading methods, in order of preference: **code-based** (exact match, regex, JSON schema validity, unit tests — fast, cheap, deterministic); **LLM-as-judge** (rubric-based grading for open-ended output — give a clear rubric, ask for reasoning before a score, calibrate against human labels, ideally use a different/stronger model and check for position/verbosity bias); **human grading** (gold standard, slow, expensive — use to calibrate the others).
- Run evals on every prompt/model change (regression testing); track scores over time. More test cases with automated grading beats a few hand-checked ones.

## 4.3 Testing & Tracing

- Unit-test deterministic code around the model (parsers, tool handlers); mock the API for unit tests, run evals for model behaviour.
- Trace every request and agent step: inputs, outputs, tool calls, stop reasons, token usage, latency, request IDs (`request-id` header). OpenTelemetry integration exists in the SDKs.
- Log `usage` (input, output, cache read/write tokens) to monitor cost and cache hit rate.

## 4.4 Failure Handling & Model Selection

- Errors: 429 rate limit (respect `retry-after`), 529 overloaded and 5xx (retry with exponential backoff + jitter), 400 (fix the request, don't retry), 401/403 (auth/config).
- Handle `stop_reason`: `max_tokens` (increase or continue), `refusal` (fallback model or graceful message), `pause_turn` (resume).
- Timeouts: stream long requests; set sensible client timeouts.
- Validate model output (structured outputs, schema validation) and have fallback paths (retry, alternative model, human escalation).
- Model selection: start with the most capable model, establish quality on evals, then test cheaper models / lower effort; consider latency, cost per completed task, and context needs. Server-side fallbacks for refusals.

## 4.5 Cost & Orchestration

- Free wins first: prompt caching (stable prefix, `cache_control`, cache reads ~0.1× price), trimming unneeded context, right-sized `max_tokens`, Batch API for non-urgent work (~50% off).
- Then trade-offs: lower `effort`, cheaper model for sub-tasks (Haiku/Sonnet workers with an Opus orchestrator), routing by difficulty.
- Orchestration patterns: prompt chaining, routing, parallelization (sectioning/voting), orchestrator-workers, evaluator-optimizer. Parallel sub-agents reduce latency but multiply tokens.
- Rate limits are per organization/model (RPM, input TPM, output TPM); cached input tokens may not count toward ITPM limits.

## 4.6 Security

- **Prompt injection:** untrusted content (web pages, emails, documents, tool results) can contain instructions. Mitigate: separate data from instructions (XML tags), treat tool output as data, least-privilege tools, human confirmation for consequential actions, output filtering, sandboxing.
- **Secrets:** API keys in env vars/secret managers, never in code or prompts; rotate keys; separate keys per environment; workspaces and spend limits.
- **Data protection:** minimize PII sent; redact; data retention settings (ZDR where eligible); tenant isolation for memory/RAG.
- **Agent sandboxing:** restrict filesystem and network, permission rules, hooks to block dangerous commands, no `bypassPermissions` outside isolated containers.
- **Output handling:** never execute model-generated code/SQL/shell without validation; escape output rendered in web pages.
- **Jailbreaks/harmful use:** input moderation (e.g. Haiku as a fast pre-screen), clear system prompt policies, monitoring.

## 4.7 Cumulative Task

Take a dev prototype → define success metrics → build eval set and graders → add tracing and cost logging → add retries/fallbacks and stop-reason handling → apply caching and model routing → threat-model and harden → re-run evals and compare against baseline before shipping.
