## 🎯 Module 4 — key exam topics

**Related domains:** Security and Safety (8.1%: AI Application Security 3.2%, Guardrails 2.3%, Hooks 1.0%, Identity/Secrets 1.6%) · Eval, Testing and Debugging (2.6%) · Cost and Token Management (2.8%) · Output Handling (2.6%) · Model Selection and Tradeoffs (2.7%).

Module 4 covers roughly **15–20% of the exam** in total.

### Very high probability

1. **Prompt injection.** This was the topic of an **official sample question**: hidden instructions on a page an agent summarises. The correct defence:
   - treat external content as **untrusted data**, kept separate from trusted instructions,
   - apply **least privilege and guardrails or hooks**, so injected text can't trigger sensitive actions.

   The wrong options in that question were temperature, a "polite request" in the prompt, and a larger model (which can be even more susceptible).
2. **Layered guardrails and secure-by-design.** Least privilege, IAM, privacy, content policy. Business rules are enforced in tool code, not in the prompt.
3. **Debugging and error handling.** Identify the error type (400, 401/403, 429, 5xx/529, `refusal`, `max_tokens`) and choose a recovery strategy. Use tracing to tell whether the problem is in the integration layer or in the model output.
4. **Secrets and keys.** Environment variables or a secrets manager, rotation after a leak, separate keys and workspaces with limits. Never in the prompt or the repo.

### High probability

5. **Evals.** Success criteria, a representative set with edge cases, a held-out split. Grading order: code > rubric-based LLM judge (calibrated against humans) > human. Regression tests on every change.
6. **Cost and latency.** Free wins first: caching, context trimming, batches. Then `effort`, cheaper models and routing. Streaming cuts time to first token, not total generation time.
7. **Resilience.** Backoff with jitter, bounded retries in a single layer, idempotent tools, circuit breakers, a fallback model.
8. **PII and data leakage.** Minimise and redact data, in logs and traces too. Tenant isolation. Watch for exfiltration via Markdown images.
9. **Model output is untrusted.** Escape HTML, sandbox code, validate SQL and commands.

### Common traps

- "Add a line to the prompt asking users not to send malicious instructions". That isn't an enforceable mechanism.
- Assuming the system prompt will stay secret.
- Eval contamination (test cases used as prompt examples).
- A 2-point difference on 50 cases is within statistical noise.
