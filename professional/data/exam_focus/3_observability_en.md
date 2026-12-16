## 🎯 Module 3 — key exam topics

**Exam domain:** Observability and Production Monitoring. The official weight is not known. Probabilities are an estimate.

Each topic follows the same layout: a typical **scenario**, the **correct answer** with reasoning, **why the wrong answers are wrong**, and **how to recognise it**.

---

### Very high probability

#### 1. What to log on every call

**Scenario:** a customer reports getting a truncated answer yesterday at 14:00. The team can't work out what happened, because it logs only the answer text.

**Correct answer:** a structured record per call:

```json
{
  "request_id": "req_...",
  "model": "claude-opus-5-5",
  "prompt_version": "support-v14",
  "stop_reason": "max_tokens",
  "usage": {"input_tokens": 5120, "output_tokens": 4096,
            "cache_read_input_tokens": 4800, "cache_creation_input_tokens": 0},
  "latency_ms": 18200,
  "error_class": null,
  "tenant": "acme"
}
```

- **`request-id`** lets you find the specific request (including when contacting Anthropic support).
- **`stop_reason`** tells you at once whether the answer was cut off (`max_tokens`), refused (`refusal`) or ended normally.
- **`usage` with cache fields** shows cost and cache effectiveness.
- **Versions** (prompt, model, agent) let you tie a problem to a change.

**Why the wrong answers are wrong:**
- **"Log full prompts and answers for all users"**: PII and cost risk, and without metadata you still know nothing.
- **"Monitoring HTTP 5xx is enough"**: truncations and refusals are HTTP 200.

**How to recognise it:** "can't diagnose", "we don't know which version" → a field is missing from the log. The question often asks for exactly that **missing field**.

---

#### 2. The right metric for the symptom

**Scenario:** different teams report different problems. Which indicator shows the cause?

| Symptom | Metric |
|---|---|
| "Cost jumped" | cost per **completed task**, cache hit rate, output tokens, turn count |
| "Answers are cut off" | share of `stop_reason = max_tokens` |
| "Empty / refused answers" | share of `refusal` |
| "Slow" | p50/p95 latency, time to first token, turn count |
| "The agent doesn't finish tasks" | completion rate, turns per task, tool errors |

**Why the wrong answers are wrong:**
- **"Cost per request"**: cheaper requests can mean more requests per task.
- **"Average latency"**: hides the tail (p95) that users feel.

**How to recognise it:** match the metric to the symptom. An answer with a "generic" metric instead of a specific one is usually wrong.

---

#### 3. Regression after a deployment

**Scenario:** after Tuesday's deployment the agent's success rate fell from 91% to 84%, but only for customers in Germany.

**Correct answer:**
- **version labels** (prompt, model, agent) on every metric,
- **deployment markers** on charts,
- **comparison with the baseline** before the change,
- **segmentation** (language, customer, task type): the global average can look fine while one segment collapses.

**Why the wrong answers are wrong:**
- **"Look at the global average"**: a problem in one segment gets diluted.
- **"Roll back to the previous model blindly"**: without version labels you don't know which change is to blame (it may be the prompt).

**How to recognise it:** "after the deployment", "only for some users" → versions, deployment markers, segmentation.

---

#### 4. Cost anomalies and spend limits

**Scenario:** one agent got stuck in a loop over the weekend and spent the monthly budget in two days. Nobody got an alert.

**Correct answer:**
- **workspaces and separate keys** per team or product, to attribute cost,
- **spend limits** on the workspace (a hard ceiling),
- **alerts relative to a baseline** (e.g. "hourly cost > 3× normal"),
- **agent session budgets** and turn/time limits,
- **per-tenant quotas** in a multi-customer app.

**Why the wrong answers are wrong:**
- **"Review the invoice at month end"**: too late.
- **"Ask the agent in the prompt not to exceed the budget"**: a request, not a limit.

**How to recognise it:** "spent too much", "nobody noticed" → limits + alerts + cost attribution.

---

### High probability

#### 5. Drift

**Scenario:** after six months a support agent works worse, though nobody changed anything.

**Correct answer:** drift in inputs (new question types, a new product), data (an outdated knowledge base) or behaviour. Monitor distributions (topics, lengths, escalation rate) and refresh the eval set with production samples.

**Trap:** assuming a fixed prompt = fixed quality.

#### 6. Closing the loop

**Scenario:** there's a dashboard with 40 charts, but nobody looks at it.

**Correct answer:** every metric has **an owner, a threshold and an action**. Production failures become **eval cases**, so they don't come back.

**Trap:** a dashboard with no alerts and no owner.

#### 7. Claude Code telemetry

**Scenario:** a company wants to know what Claude Code costs per team and how it's used.

**Correct answer:** OpenTelemetry set centrally through **managed settings**:

```json
{"env": {
  "CLAUDE_CODE_ENABLE_TELEMETRY": "1",
  "OTEL_METRICS_EXPORTER": "otlp",
  "OTEL_EXPORTER_OTLP_ENDPOINT": "https://otel.company.internal"
}}
```

Metrics cover cost, tokens, sessions, lines changed, PRs and commits, plus tool-decision events. **Prompt content isn't logged by default** (it must be explicitly enabled).

**Trap:** asking developers to set the variables themselves. Some won't.

#### 8. Agent tracing

**Scenario:** a multi-step agent sometimes gives a wrong result, and it's unclear at which step.

**Correct answer:** a trace with **a span per model and tool call** (input, output, time, error, version). It lets you find the first step that failed.

**Trap:** logging only the final result.

---

### Common traps

- A dashboard with no alerts and no owner.
- Cost per request instead of per completed task.
- Drawing conclusions from one average without segmentation.
- Monitoring only HTTP errors, when truncations and refusals are HTTP 200.
- Logging full prompts with PII "just in case".
- No version labels, so nobody knows which change caused the regression.
