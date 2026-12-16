## 🎯 Module 6 — key exam topics

**Exam domain:** Advanced Debugging and Incident Response. The official weight is not known. Probabilities are an estimate.

Each topic follows the same layout: a typical **scenario**, the **correct answer** with reasoning, **why the wrong answers are wrong**, and **how to recognise it**.

---

### Very high probability

#### 1. Isolating the cause in a multi-agent system

**Scenario:** a system with an orchestrator and three subagents has produced wrong reports since Thursday. This week the orchestrator prompt, one tool and the model version all changed.

**Correct answer:** methodically, step by step:
1. **Traces**: find **the first step that deviated from expectations** (not the last one, where the error is visible).
2. **Replay** with recorded tool results: rerun deterministically, without depending on external systems.
3. **Bisect the changes**: revert changes **one at a time** (prompt, tool, model) to find the culprit.
4. **One change at a time** when fixing.

**Typical causes in agent systems:**
- an incomplete brief for a subagent,
- a swallowed tool error (an empty result instead of `is_error`),
- details lost during compaction,
- truncation (`max_tokens`),
- an unintended version change.

**Why the wrong answers are wrong:**
- **"Revert all three changes at once"**: the problem goes away, but you don't know which change caused it, so it returns on redeploy.
- **"Switch to a stronger model"**: without a diagnosis it's a shot in the dark.
- **"Add 'be precise' to the prompt"**: doesn't address the cause.

**How to recognise it:** "several changes", "unclear what" → traces, replay, bisection, one change at a time.

---

#### 2. Automated triage that pages only for P1

**Scenario:** the on-call team gets 400 alerts a day. The company wants Claude to triage, and to wake a human **only for P1**.

**Correct answer:**
- **a severity rubric** (what P1, P2, P3 mean, with examples),
- **structured output**: classification as JSON with a schema (`severity`, `confidence`, `evidence`),
- **the paging decision in code**, not in the model:

```python
result = triage(alert)          # structured output: severity, confidence, evidence
if result.severity == "P1" or result.confidence < 0.7 or rule_based_p1(alert):
    page_oncall(alert, result)  # when in doubt: escalate
else:
    create_ticket(alert, result)
```

- **escalate when in doubt** (low confidence = page),
- **certain signals page by rule**, with no model (e.g. "production database unreachable"),
- **the key metric: P1 recall**: a missed P1 costs far more than a false alarm.

**Why the wrong answers are wrong:**
- **"The model sends the page itself via a tool"**: non-deterministic and hard to audit.
- **"Optimise precision to reduce false alarms"**: at the cost of missed P1s.
- **"The agent may close incidents and silence alerts itself"**: removes the human from a high-stakes decision.

**How to recognise it:** "only P1", "wake a human" → structured output + decision in code + escalation on uncertainty + recall.

---

#### 3. Mitigation before root cause

**Scenario:** after deploying a new prompt version, 30% of the agent's answers are wrong. Customers can see it.

**Correct answer:** **stop the harm first**: roll back to the previous version, fall back, or disable the feature with a flag. Root-cause analysis comes **afterwards**, calmly, with logs and traces preserved.

**Why the wrong answers are wrong:**
- **"Find the cause first, then decide"**: customers keep getting wrong answers.
- **"A quick prompt fix in production"**: an untested change mid-incident can make things worse.

**How to recognise it:** "incident ongoing", "customers affected" → rollback/flag/fallback, then analysis.

---

#### 4. Claude in incident diagnosis

**Scenario:** a company wants Claude to help on-call engineers analyse logs and metrics during incidents.

**Correct answer:**
- **read-only access** to logs, metrics and dashboards,
- **hypotheses with evidence**: every claim with a quote from a log or metric (so a human can check),
- **remediation with human approval**, or as narrow, approved runbook steps (e.g. restarting a specific service).

**Why the wrong answers are wrong:**
- **"Full production access so it fixes things faster"**: blast radius at the worst possible moment.
- **"Trust conclusions without evidence"**: the model can be confidently wrong.

**How to recognise it:** "Claude helps during an incident" → read-only + evidence + human approves actions.

---

### High probability

#### 5. Postmortem

**Scenario:** Claude is to draft a postmortem from the incident channel, logs and timeline.

**Correct answer:** structure: **blameless** (systems and processes, not people to blame), a timeline in **UTC**, impact (who, how long, how many), cause and contributing factors, **specific actions with owners and due dates**. A **human verifies** the AI draft before publishing (facts, numbers, times).

**Trap:** a remediation item like "be more careful", or publishing the draft unverified.

#### 6. A customer-support incident

**Scenario:** for two days a support agent promised customers refunds they weren't entitled to.

**Correct answer:** find all affected conversations (logs), make it right with customers, turn the failure into an **eval case**, and move the business rule **into the tool code** (e.g. the refund tool checks entitlement), not only into the prompt.

**Trap:** a prompt-only fix, with no eval and no enforcement in the tool.

#### 7. Telling layers apart

**Scenario:** an agent answers wrongly. Where's the defect?

**Correct answer:** check the layers in turn:
- **integration**: API errors, truncation, timeouts,
- **orchestration**: brief, ordering, compaction,
- **tool**: a wrong or empty result, a swallowed error,
- **model**: reasoning on correct context.

The fix goes where the defect is.

**Trap:** "switch the model" when the tool returns empty results.

---

### Common traps

- "Switch to a stronger model" before knowing which layer the bug is in.
- Several changes at once while debugging.
- Hunting the cause before stopping the harm.
- A triage agent that closes incidents or silences alerts on its own.
- Optimising a P1 classifier for precision at the cost of recall.
- Publishing an AI-written postmortem without fact-checking.
- A remediation item "be more careful".
