## Module 3: Observability & Production Monitoring — summary with explanations

Module goal: instrument Claude systems and monitor them for regressions, drift and cost anomalies.

### 3.1 Visibility — what you can measure

- **From every API response:**
  - `usage`: `input_tokens`, `output_tokens`, `cache_creation_input_tokens`, `cache_read_input_tokens`, plus server-tool usage,
  - `stop_reason` (`end_turn`, `max_tokens`, `tool_use`, `pause_turn`, `refusal`) and `stop_details` on a refusal,
  - `request-id` for correlating with Anthropic support,
  - with fallbacks, the model that actually served the request (`response.model`, `usage.iterations`).
- **Derived metrics:**
  - latency (TTFT and total, p50/p95/p99),
  - cost per request and **per completed task**,
  - cache hit rate,
  - errors by class (429, 5xx/529, 400),
  - refusal and truncation (`max_tokens`) rates,
  - tool calls and tool errors per run, number of turns and retries.
- **Quality signals:** online evals on a sample of traffic (code, an LLM judge with a rubric), user feedback (ratings, edits, escalations) and task success (ticket resolved, PR merged).
- **Agent tracing:** one trace per task, spans for model and tool calls (input, output, time, tokens, `stop_reason`). The SDKs integrate with OpenTelemetry, and Managed Agents sessions can be inspected in the Console.
  *Why it matters:* "the agent got it wrong" turns into "step 7 got an empty tool result".
- **Claude Code telemetry:** OpenTelemetry (`CLAUDE_CODE_ENABLE_TELEMETRY=1` + `OTEL_*` variables, usually via managed settings). It gives sessions, tokens and cost, lines changed, commits and PRs, active time, tool decisions. Prompt content isn't logged by default (opt-in).
- **Log privacy:** redact PII and secrets, restrict access, set retention.

### 3.2 Closing the loop on metrics

- **A metric must lead to a decision:** an owner, a threshold, an alert and an action (rollback, investigation, tuning). A dashboard nobody reacts to isn't observability.
- **Baseline and segmentation:** compare with the previous version or the previous week. Split data by route, customer, prompt version, model and language.
  *Trap:* an average hides a regression in one segment.
- **Regression detection:** alerts on eval score, refusals, truncations, tool errors, latency percentiles and task cost, especially after deploys (mark deploys on dashboards). Every metric carries a version label (prompt hash, model ID, agent version).
- **Drift:**
  - in inputs (new kinds of questions, languages, longer documents),
  - in data (a changed knowledge base),
  - in behaviour (after a model or prompt change).
  You detect it by monitoring distributions, labelling samples and refreshing the eval set.
- **Feedback into evals:** every significant production failure becomes a test case that blocks future releases.
- **Leading indicators** (tool errors, retries, truncations, a drop in cache hits) warn earlier than **lagging** ones (complaints, churn, the bill).

### 3.3 Managing spend

- **Cost attribution:** separate workspaces and keys per team, product and environment, plus feature tags in your own logs. The Usage and Cost Analytics API reports cost by workspace, key and model.
- **Limits:**
  - workspace spend limits and rate limits contain the damage of a bug or abuse,
  - a Managed Agents session budget caps a single session,
  - per-user or per-tenant quotas in your app.
- **Anomalies:** alert on cost per task, per user or per hour against the baseline, a sudden drop in cache hits, and a jump in output tokens or turns (an agent loop).
- **Main cost drivers:** model mix, `effort`, output and thinking tokens, context size per turn, cache hits, number of turns and subagents, retries, number of searches.
- **Claude Code:** `/cost` shows the session cost. Admins have usage analytics, spend limits and managed settings (e.g. the default model).
- **Unit economics:** cost per completed task or business outcome, not cost per request.
  *Trap:* a cheaper request that needs retries or human fixes isn't actually cheaper.

### Key takeaways

1. Log `usage`, `stop_reason`, `request-id`, the model, latencies, errors and the version (prompt, model, agent).
2. Key metrics: cost per completed task, cache hits, refusals, truncations, tool errors, p95.
3. Per-task tracing with model and tool spans (OpenTelemetry).
4. A metric without a threshold, an alert, an owner and an action is useless.
5. Segment and compare against a baseline. Mark deploys.
6. Production failures come back as eval cases.
7. Spend: workspaces and keys for attribution, spend limits, anomaly alerts, session budgets.
