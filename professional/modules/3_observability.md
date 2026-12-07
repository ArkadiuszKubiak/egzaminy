# Moduł 3: Observability & Production Monitoring

Lekcje: 3.1 Visibility: what you can measure · 3.2 Closing the loop on metrics · 3.3 Managing spend

Goal of the domain: instrument Claude systems and monitor for regressions, drift and cost anomalies.

## 3.1 Visibility: what you can measure

- **Per request (Claude API).** `usage` on every response: `input_tokens`, `output_tokens`, `cache_creation_input_tokens`, `cache_read_input_tokens` (plus server-tool usage such as web search requests). `stop_reason` (`end_turn`, `max_tokens`, `tool_use`, `pause_turn`, `refusal`) and `stop_details` for refusals. The `request-id` header / `_request_id` for correlating with Anthropic support. Model actually used (with fallbacks, `response.model` and `usage.iterations` show which model served).
- **Derived metrics.** Latency (time to first token and total, p50/p95/p99), tokens and cost per request and **per completed task**, cache hit rate (`cache_read / (cache_read + cache_creation + uncached input)`), error rate by class (429, 5xx/529, 400), refusal rate, `max_tokens` truncation rate, tool-call count and tool error rate per run, turns per task, retries per request.
- **Quality signals.** Online evals on a sample of production traffic (code checks, LLM-judge with rubric), user feedback (thumbs, edits, escalations to humans), task success/acceptance (ticket resolved, PR merged, suggestion accepted).
- **Tracing agents.** One trace per task, spans per model call and tool call (inputs/outputs, timing, tokens, stop reason). The SDKs integrate with OpenTelemetry; Managed Agents sessions can be inspected in the Console session viewer. Traces turn "the agent got it wrong" into "step 7 received an empty tool result".
- **Claude Code telemetry.** Claude Code can export OpenTelemetry metrics and events (enabled with `CLAUDE_CODE_ENABLE_TELEMETRY=1` and standard `OTEL_*` exporter variables, usually pushed via managed settings): sessions, token usage and cost, lines of code changed, commits/PRs, active time, tool decisions (accepted/rejected). Prompt content is not logged by default (opt-in). Org admins also get usage analytics dashboards.
- **Privacy in logs.** Logs and traces contain user data: redact PII and secrets before storage, restrict access, set retention, and avoid logging full prompts where not needed.

## 3.2 Closing the loop on metrics

- **Metrics must drive decisions.** For each metric define: owner, target/threshold, alert, and the action it triggers (rollback, investigate, re-tune). A dashboard nobody acts on is not observability.
- **Baselines and segmentation.** Compare against a baseline (previous version, last week) and segment by route, customer tier, prompt version, model, language. Averages hide regressions in one segment.
- **Regression detection.** Alert on changes in eval scores, refusal rate, truncation rate, tool error rate, latency percentiles and cost per task, especially right after deployments (annotate deploys on dashboards). Tie every metric to a version label (prompt hash, model ID, agent version) so a shift can be attributed.
- **Drift.** Input drift (users ask new kinds of questions, new languages, longer docs), data/source drift (KB or website changed), and behaviour drift after model or prompt changes. Detect by monitoring input distributions, sampling and labelling production traffic, and refreshing the eval set with real failures.
- **Feedback into evals.** Every production failure that matters becomes a test case; the eval set grows from production evidence and gates future releases.
- **Leading vs lagging.** Leading indicators (tool errors, retries, truncations, cache hit rate) warn before lagging ones (complaints, churn, bill).

## 3.3 Managing spend

- **Attribution.** Separate workspaces and API keys per team/product/environment so cost is attributable; tag requests by feature in your own logs. The Usage and Cost Analytics API (and Console usage/cost pages) report usage and cost by workspace, key and model.
- **Limits.** Workspace spend limits and rate limits cap the blast radius of a bug or abuse; Managed Agents session budgets cap a single session; per-user/tenant quotas in your app stop one customer from consuming the budget.
- **Anomaly detection.** Alert on cost per task / per user / per hour against baseline, sudden drops in cache hit rate, spikes in output tokens or turns per task (agent loops), and unusual traffic sources.
- **Main cost drivers to watch.** Model mix, effort level, output and thinking tokens, context size per turn (history growth), cache hit rate, number of agent turns and subagents, retries, web search uses.
- **Claude Code spend.** `/cost` (session cost) for individuals; admins use org usage analytics, workspace spend limits and managed settings (e.g. default model) to steer team spend; telemetry shows cost per user/team.
- **Unit economics.** Track cost per completed task and per business outcome, not only per request: a cheaper request that needs retries or human rework is not cheaper.
