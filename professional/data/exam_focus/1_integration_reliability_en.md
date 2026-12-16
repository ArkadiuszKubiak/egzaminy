## 🎯 Module 1 — key exam topics

**Exam domain:** Production Integration, Reliability, and Knowledge Grounding. The official weight is not known. Probabilities are an estimate based on the domain description and course lessons.

Each topic follows the same layout: a typical **scenario** from a question, the **correct answer** with reasoning, **why the wrong answers are wrong**, and **how to recognise it** in the exam.

---

### Very high probability

#### 1. Trusted sources in web search

**Scenario:** an assistant must answer only from the vendor's documentation (`docs.vendor.com`) and the regulator's site (`regulator.gov`). Users must see where information comes from, and cost must stay under control.

**Correct answer:** `allowed_domains` + citations + `max_uses`.

```python
tools=[{
    "type": "web_search_20260318",
    "name": "web_search",
    "allowed_domains": ["docs.vendor.com", "regulator.gov"],
    "max_uses": 3
}]
```

- **`allowed_domains`** is the list of permitted sites. The filter runs **server-side**, so results from other domains never reach the model. It's a mechanism, not a request. The model can't "ignore" it, even when a user or page content tries to talk it into that.
- **Citations.** An answer grounded in web search carries citations (URL, title, quoted passage). The app shows them, so the answer can be verified.
- **`max_uses`** caps the number of searches per request. Each search is billed separately, on top of tokens, and results add input tokens.

**Why the wrong answers are wrong:**
- **"Add to the system prompt: only use…"**: a request, not enforcement. The tool still returns results from the whole web. The classic trap: **a request instead of a mechanism**.
- **`blocked_domains` with "suspicious" sites**: a blocklist instead of an allowlist. You can't list every untrusted site. `blocked_domains` fits a different scenario: "search everywhere, but skip specific sites".
- **`allowed_domains` and `blocked_domains` together**: the API doesn't allow it, and the request fails. It sounds like "double protection", but a blocklist adds nothing on top of an allowlist.

**How to recognise it:** "**only** from", "exclusively", "trusted sources", "regulations" → `allowed_domains`. "Cost", "scale" → `max_uses`. "Verifiability", "audit" → citations.

---

#### 2. Eval gate in CI/CD

**Scenario:** the team changed the system prompt and answer quality dropped in production. Nobody noticed before deployment. How do you prevent this?

**Correct answer:** evals that run automatically in CI on every change to the prompt, model, `effort` or tool schema. A score below the baseline (with a margin for noise) **blocks the merge or deployment**.

```yaml
on:
  pull_request:
    paths: ["prompts/**", "tools/**", "config/model.yaml"]
jobs:
  eval:
    steps:
      - run: python evals/run.py --suite smoke --fail-below-baseline 0.02
```

- Prompts, tool descriptions and model configuration are **versioned like code** (in the repo, through PRs).
- A fast smoke suite on PRs, the full suite nightly or before a release (e.g. via Batches, cheaper).
- Critical cases (security, compliance) are hard tests: one failure = stop.

**Why the wrong answers are wrong:**
- **"Manually test a few examples before deploying"**: doesn't scale and isn't repeatable.
- **"Monitor production and roll back when users report problems"**: detects after the fact, once harm is done. Monitoring complements a gate but doesn't replace it.
- **"Run evals once a month"**: changes between runs go unchecked.

**How to recognise it:** "a prompt / model change broke production", "prevent regressions" → a blocking eval gate in CI, compared with a baseline.

---

#### 3. Safe migration to a new model

**Scenario:** a new, more capable model is out. The company wants to use it in a production customer-facing agent.

**Correct answer:** a staged, evidence-based migration:
1. **A pinned model ID** in configuration (not "latest"), so the change is deliberate.
2. **Release notes and breaking changes**: e.g. new models reject `budget_tokens`, prefill, forced `tool_choice`.
3. **`count_tokens`** when the tokenizer changes: the same text can yield a different token count, so a different cost and different limits.
4. **Retuning `effort`**: defaults and level calibration differ between models.
5. **Full evals** on the new model.
6. **Shadow → canary → rollout**: first a parallel run with no user impact, then a small share of traffic with monitoring, then everything.
7. **The old ID ready for rollback** (a config flag).

**Why the wrong answers are wrong:**
- **"Switch 100% of traffic at once, the new model is stronger"**: no evidence on your task; stronger on benchmarks doesn't mean better for you.
- **"Alias always pointing at the latest model"**: behaviour changes with no control and no way to pin down a regression's cause.
- **"Stay on the old model forever"**: old models get retired, and the migration will come anyway.

**How to recognise it:** "new model", "upgrade", "model deprecation" → pinned ID, evals, shadow/canary, rollback.

---

#### 4. Retries and idempotency

**Scenario:** at peak hours the app gets 429 and 529 errors. The team added retries in the app, the queue and the gateway, and the outage got worse.

**Correct answer:** retry the right errors, the right way, in one layer.

| Code | Meaning | What to do |
|---|---|---|
| 429 | rate limit | wait per `retry-after`, then retry |
| 529 / 5xx | overload / server error | exponential backoff with jitter |
| 400 | bad request | **don't retry**, fix the request |
| 401 / 403 | authorisation | don't retry, check the key and permissions |

- **The SDK already retries** (a few attempts with backoff by default, configurable `max_retries`). Extra retries in other layers multiply attempts (3 × 3 × 3 = 27) and hammer an overloaded system.
- **Jitter** spreads retries over time so all clients don't come back in the same second.
- **Idempotency for side-effecting tools**: retrying a request must not send an email twice or charge a card twice. An idempotency key or an "already done?" check.

**Why the wrong answers are wrong:**
- **"Retry immediately with no delay"**: amplifies the overload.
- **"Retry 400s until they succeed"**: the same request always gives the same error.
- **"Retries at every layer to be safe"**: multiplied attempts.

**How to recognise it:** "429", "529", "overload", "duplicate actions after a retry" → `retry-after`, backoff with jitter, one layer, idempotency.

---

### High probability

#### 5. A result that isn't an exception

**Scenario:** the app treats every HTTP 200 as success, and users get empty or odd answers.

**Correct answer:** check the response content, not just the HTTP code:
- **`stop_reason: "refusal"`**: the model declined (HTTP 200). Handle it in the UI; consider server-side `fallbacks` to another model.
- **A web search error** comes back as an error object in `content` (HTTP 200), not as an exception. Code must recognise it.
- **`pause_turn`**: long server-tool work was paused. Send the response back so the model continues.
- **`max_tokens`**: the answer was cut off. Don't treat it as complete.

**Trap:** "HTTP 200 = success". In the exam the correct answer almost always checks `stop_reason`.

#### 6. RAG diagnosis

**Scenario:** a RAG assistant answers questions about specific procedures incorrectly.

**Correct answer:** check **retrieval** first: was the right passage in the results (recall@k)? Only if it was, and the answer is still wrong, work on the prompt or model. Retrieval fixes: hybrid search (keywords + vectors), reranking, better chunking, metadata (document version, date).

**Trap:** changing the model or temperature before measuring whether the model even got the right context.

#### 7. Batches for large volumes

**Scenario:** nightly processing of 100,000 documents, results needed by morning.

**Correct answer:** the Message Batches API: about 50% cheaper, results asynchronous and **in any order**, so they're matched by **`custom_id`**. Handle `errored` and `expired` results individually (retry only those).

**Trap:** assuming results come back in submission order, or retrying the whole batch because of a few errors.

#### 8. Secrets and environments in CI/CD

**Scenario:** the deployment pipeline uses one API key for dev, staging and production, stored in a repository variable.

**Correct answer:** separate keys and workspaces per environment (isolating cost, limits and permissions), keys in a secrets vault, short-lived credentials (e.g. workload identity federation instead of static keys), rotation.

**Trap:** a key in code, in the workflow file, or one key "for everything".

---

### Common traps

- "Switch to the new model for 100% of traffic right away, it's stronger". No evals, shadow or canary.
- Retries at every layer (app + queue + gateway + SDK) multiply attempts and deepen the outage.
- Retrying 400s "until it works".
- "Tell the prompt to use only trusted sites" instead of `allowed_domains`.
- Blaming temperature or the model for bad RAG answers before measuring retrieval.
- Citations together with `output_config.format` return 400.
