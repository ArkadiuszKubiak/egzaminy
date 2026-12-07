## 🎯 Module 3 — key exam topics

**Exam domain:** Observability and Production Monitoring. The official weight is not known. Probabilities are an estimate.

### Very high probability

1. **What to log.** `usage` (with the cache fields), `stop_reason`, `request-id`, model, latency, error class, prompt, model and agent version. A typical question is about the missing field that makes a problem impossible to diagnose.
2. **The right metric for the scenario:**
   - cost "jumped" → cost per completed task, cache hits, output tokens, number of turns,
   - "truncated answers" → `max_tokens` rate,
   - "empty answers" → refusal rate.
3. **Regression after a deploy.** Version labels on metrics, marked deploys, comparison with the baseline, segmentation (an average hides a problem in one segment).
4. **Cost anomalies and limits.** Workspaces and keys for cost attribution, spend limits, alerts against the baseline, agent session budgets, per-tenant quotas.

### High probability

5. **Drift:** in inputs, data and behaviour. Monitor distributions and refresh the evals with production samples.
6. **Closed loop:** every metric has an owner, a threshold and an action, and production failures become eval cases.
7. **Claude Code telemetry:** OpenTelemetry via environment variables (usually managed settings), cost and token metrics, lines changed, PRs, tool decisions. Prompts aren't logged by default.
8. **Agent tracing:** a span per model call and tool call. It lets you pinpoint the step that failed.

### Common traps

- A dashboard with no alerts and no owner.
- Cost per request instead of per completed task.
- Drawing conclusions from one average without segmentation.
- Logging full prompts with PII "just in case".
- No version labels, so you can't tell which change caused the regression.
