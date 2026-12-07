## 🎯 Module 1 — key exam topics

**Exam domain:** Production Integration, Reliability, and Knowledge Grounding. The official weight is not known (see the exam section below). Probabilities are an estimate based on the domain description and the course lessons.

### Very high probability

1. **Trusted sources in web search.** A scenario like "the assistant must answer only from the vendor's docs and the regulator's site". The correct answer is `allowed_domains` with a list of sites, citations in the answer and `max_uses` for cost. Wrong answers:
   - a request in the prompt,
   - `blocked_domains` listing "suspicious" sites (the list is never complete),
   - using `allowed_domains` and `blocked_domains` together.
2. **Eval gate in CI/CD.** A change to the prompt, model or tool schema triggers the evals. A drop below the baseline blocks the deploy. Prompts and configs are versioned like code.
3. **Safe model migration.** Pinned ID, release notes and breaking changes, `count_tokens` when the tokenizer changes, `effort` re-tuned, full evals, then shadow → canary → rollout. The old ID stays ready for rollback.
4. **Retries and idempotency.** 429 with `retry-after`, 5xx/529 with backoff and jitter, 400 without retries. One retry layer (the SDK already retries). Tools with side effects must be idempotent.

### High probability

5. **Handling outcomes that aren't exceptions:** `refusal` (HTTP 200, `stop_details`, server-side `fallbacks`), web search errors as an object in `content`, `pause_turn` with server tools.
6. **RAG diagnosis:** a bad answer? First check whether the right chunk was retrieved at all (recall@k), only then the prompt and the model. Hybrid search, reranking, version metadata.
7. **Batches for volume:** ~50% cheaper, results in any order, keyed by `custom_id`, `errored` and `expired` handled individually.
8. **Secrets and environments in CI:** separate keys and workspaces per environment, a secrets vault, short-lived credentials (WIF).

### Common traps

- "Let's move 100% of traffic to the new model right away, it's stronger." No evals, no shadow, no canary.
- Retries at every layer (app + queue + gateway + SDK) multiply attempts and deepen the outage.
- Retrying a 400 "until it goes through".
- Blaming temperature or the model for bad RAG answers before measuring retrieval.
- Citations together with `output_config.format` return a 400.
