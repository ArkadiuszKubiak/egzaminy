## Module 6: Advanced Debugging & Incident Response — summary with explanations

Module goal: find the causes of complex multi-agent failures and lead incident response.

### 6.1 Triaging on-call alerts and diagnosis (with Claude)

- **Claude as the on-call assistant:** read access to the same signals an engineer uses (logs, metrics, traces, recent deploys, runbooks) via MCP, connectors or CLI. Claude correlates the data: when the error started, what changed just before it, which component, which customers.
- **Read-only by default:** diagnosis needs reads. Remediation actions (rollback, scaling, flags) stay behind human approval or as narrow, pre-approved runbook steps.
- **Working with hypotheses:** Claude gives ranked hypotheses with evidence for and against, plus the query that would settle them. It must cite log lines and metrics, not just assert.
- **Mitigation first, cause later:** restoring service (rollback, fallback model, circuit breaker, disabling a feature) takes priority over a perfect explanation.
- **Runbooks as skills** give consistent, auditable triage.

### 6.2 Automatic escalation triage — a human only for P1

- **Goal:** less alert fatigue. Claude classifies severity, merges duplicates and enriches them with context. Immediate notification of a human only for P1, the rest goes to a queue or ticket.
- **Design:**
  - a written severity rubric (P1 = customer-visible outage, data loss, security incident…),
  - structured output (`severity`, `rationale`, `evidence`, `confidence`, `affected_service`),
  - deterministic code decides about paging based on that output.
- **Cost asymmetry:** a missed P1 is much worse than an unnecessary page. When in doubt, escalate up. Certain signals (security keywords, an SLA breach) can trigger a page by rule, regardless of the model.
  *Trap:* optimising precision alone at the expense of P1 recall.
- **Evaluating the classifier:** labelled historical alerts. P1 recall is key, plus precision and a review of mistakes.
- **Safety:** alert content can be untrusted. The triage agent must not silence alerts or close incidents on its own.

### 6.3 Postmortem draft

- **Inputs:** the incident channel, a timeline of alerts and deploys, logs, metrics, tickets, actions taken.
- **Structure:**
  - summary,
  - impact (who, how many, how long),
  - timeline (UTC),
  - detection,
  - root cause and contributing factors,
  - what went well and badly,
  - remediation actions with owners and due dates.
- **Blameless:** focus on systems and processes, with decisions judged in the light of what was known at the time.
- **Human verification:** Claude writes the draft, and the incident owner checks every fact and timestamp against the sources (citations help) and fills the gaps. A draft isn't published without review.
- **Remediation actions** must be concrete and verifiable ("add a case to the evals and a gate in CI"), not "be more careful".

### 6.4 Postmortem of a customer support incident

- **Customer perspective:** how many customers and conversations were affected, what they were told, the remedy (corrections, refunds), the communication timeline.
- **Finding affected conversations:** query by time window and failure pattern. Claude classifies the conversations, and a sample is checked by hand.
- **Prevention:**
  - the failure becomes an eval case,
  - business rules go into tool code, not the prompt,
  - monitoring for the signal that would have caught it earlier.

### 6.5 Isolating multi-agent failures

- **Reproduce and localise:** in the traces, look for the first step where the result diverged from expectations: plan, delegation brief, a subagent's tool call, the tool result, the subagent's summary, synthesis.
- **Typical causes:**
  - an under-specified brief,
  - a missing tool or permission,
  - a tool error swallowed or returned as success,
  - compaction losing facts,
  - a summary losing numbers,
  - conflicting parallel edits,
  - rate limits producing partial results,
  - `max_tokens` truncation,
  - a model or prompt version change,
  - prompt injection.
- **Techniques:**
  - replay with recorded tool results (separates the model from the environment),
  - bisecting recent changes,
  - swapping one component at a time,
  - `stop_reason` and `usage` per step,
  - comparing a passing trace with a failing one,
  - eval case first, fix second.
- **Tell the layers apart:** integration (HTTP, timeouts, auth), orchestration (routing, lost context), tool (bad data, schema), model (reasoning error, refusal). The fix goes into the layer where the defect is.

### Key takeaways

1. Claude in triage: reading signals, hypotheses with evidence, mitigation with human approval.
2. During an incident, restore service first and find the cause later.
3. Automatic triage: a rubric, structured output, deterministic paging code, escalate when in doubt. P1 recall is key.
4. Postmortem: blameless, a timeline, impact, cause, concrete actions. A human verifies the AI draft.
5. Customer support incident: find the affected customers, fix it, turn the failure into an eval.
6. Multi-agent failures: find the first wrong step in the traces, replay, bisect, one change at a time.
7. The fix goes to the right layer: integration, orchestration, tool, model.
