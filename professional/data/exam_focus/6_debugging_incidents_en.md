## 🎯 Module 6 — key exam topics

**Exam domain:** Advanced Debugging and Incident Response. The official weight is not known. Probabilities are an estimate.

### Very high probability

1. **Isolating the cause in a multi-agent system.** In the traces, find the first step that diverged from expectations. Replay with recorded tool results, bisect changes, one change at a time. Typical causes: the brief, a swallowed tool error, compaction, truncation, a version change.
2. **Automatic triage with a page only for P1.** A severity rubric, structured output, a deterministic paging decision in code, escalate when in doubt. The most important metric is P1 recall. Certain signals trigger a page by rule.
3. **Mitigation before cause.** During an incident, rollback, fallback or a flag first, analysis later.
4. **Claude in diagnosis:** read-only access, hypotheses with evidence (quotes from logs and metrics), remediation with human approval or as narrow runbook steps.

### High probability

5. **Postmortem:** blameless, a UTC timeline, impact, cause and factors, concrete actions with owners. A human verifies the AI draft.
6. **Customer support incident:** finding the affected conversations, making it right with customers, turning the failure into an eval case, rules in tool code.
7. **Telling the layers apart:** integration, orchestration, tool, model. The fix goes where the defect is.

### Common traps

- "Let's switch to a stronger model" before you know which layer the bug is in.
- Several changes at once while debugging.
- A triage agent that closes incidents or silences alerts on its own.
- Optimising the P1 classifier for precision at the expense of recall.
- Publishing an AI-written postmortem without checking the facts.
- A remediation action of "be more careful".
