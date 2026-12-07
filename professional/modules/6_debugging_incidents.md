# Moduł 6: Advanced Debugging & Incident Response

Lekcje: 6.1 Triage on-call alerts and diagnose incidents · 6.2 Triage escalations automatically and alert a person only for a P1 · 6.3 Draft the incident postmortem · 6.4 Support incident postmortem · 6.5 Isolating multi-agent failures (uzupełnienie z opisu domeny)

Goal of the domain: isolate the cause of complex multi-agent failures and lead incident response.

## 6.1 Triage on-call alerts and diagnose incidents (with Claude)

- **Claude as on-call assistant.** Give Claude read access to the signals an engineer would use (logs, metrics, traces, recent deploys, runbooks) via MCP servers/connectors or CLI tools, and let it correlate: when did the error start, what changed just before (deploy, config, dependency, traffic), which component, which customers.
- **Read-only by default.** Diagnosis needs reads, not writes; mitigation actions (rollback, scaling, feature-flag flips) stay behind human approval or narrowly scoped, pre-approved runbook steps.
- **Hypothesis-driven.** Ask for ranked hypotheses with the evidence for and against each and the next query that would discriminate between them; require it to cite log lines/metrics rather than assert.
- **Mitigate first, root-cause later.** During an incident, restoring service (rollback, fallback model, circuit breaker, disabling a feature) takes priority over a perfect explanation.
- **Runbooks as skills.** Encode team runbooks (how to check queue depth, how to roll back) as skills so triage is consistent and auditable.

## 6.2 Automatic escalation triage — page a person only for P1

- **Goal.** Reduce alert fatigue: Claude classifies incoming escalations/alerts by severity, deduplicates related ones, enriches them with context, and pages a human immediately only for P1; lower severities go to a queue or ticket.
- **Design.** Explicit, written severity rubric (P1 = customer-facing outage, data loss, security breach, …) in the prompt or a skill; structured output (`severity`, `rationale`, `evidence`, `confidence`, `affected_service`); deterministic code decides who to page based on that output.
- **Asymmetric costs.** A missed P1 is far worse than an unnecessary page: when uncertain or when confidence is low, escalate up; certain signals (e.g. security keywords, SLA breach) can trigger paging by rule regardless of the model.
- **Evaluate the classifier.** Labelled historical alerts as an eval set; measure P1 recall (most important) and precision; review misclassifications regularly; re-run on model/prompt changes.
- **Safety.** Alert text can contain untrusted content (user-reported tickets) — treat as data; the triage agent should not be able to silence alerts or close incidents on its own.

## 6.3 Draft the incident postmortem

- **Inputs.** Incident channel/Slack thread, timeline of alerts and deploys, logs/metrics, tickets, actions taken.
- **Structure.** Summary, impact (who, how many, how long), timeline (UTC timestamps), detection, root cause and contributing factors, what went well / poorly, action items with owners and due dates.
- **Blameless.** Focus on systems and processes, not people; describe decisions in the context of what was known at the time.
- **Human verification.** Claude drafts; the incident owner verifies every fact and timestamp against sources (citations to messages/log lines help), and fills gaps the transcript does not contain. Never publish a draft without review.
- **Action items** must be specific and testable (e.g. "add an eval case for X and gate CI", "add circuit breaker on Y"), not "be more careful".

## 6.4 Support incident postmortem

- **Customer-facing view.** For support-impacting incidents (e.g. the AI support agent gave wrong refund information): number of affected customers/conversations, what they were told, remediation (corrections sent, refunds), communication timeline.
- **Find affected conversations** by querying logs/transcripts for the time window and failure pattern; classify each conversation (affected / not) with Claude, verifying a sample by hand.
- **Prevent recurrence.** Turn the failure into eval cases, add guardrails (business rules in tool code, not prompts), add monitoring for the signal that would have detected it earlier.

## 6.5 Isolating multi-agent failures

- **Reproduce and localise.** Use traces to find the first step where output diverged from expectation: orchestrator plan, delegation brief, subagent tool call, tool result, subagent summary, or final synthesis.
- **Common root causes.** Under-specified delegation brief; subagent missing a tool or permission; tool error swallowed or returned as success; context overflow/compaction dropping key facts; summary losing numbers; conflicting parallel edits; rate limits causing partial results; `max_tokens` truncation; a model or prompt version change; untrusted content injecting instructions.
- **Techniques.** Replay a failing run with recorded tool results (deterministic inputs) to separate model behaviour from environment; bisect recent changes (prompt, model, tool schema, dependency); swap one component at a time; inspect `stop_reason` and `usage` per step; compare a passing and failing trace side by side; add a failing case to the eval set before fixing.
- **Distinguish layers.** Integration (HTTP errors, timeouts, auth), orchestration (wrong routing, lost context), tool (bad data, schema mismatch), model (reasoning error, refusal). The fix goes to the layer where the defect is.
