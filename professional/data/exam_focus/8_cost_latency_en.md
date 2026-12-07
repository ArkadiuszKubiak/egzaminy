## 🎯 Module 8 — key exam topics

**Exam domain:** Cost and Latency Optimization at Scale. The official weight is not known. Probabilities are an estimate.

### Very high probability

1. **Choosing the model with evals.** The cheapest configuration that passes the eval. The metric is cost per **successful** task, not token price. Routing: a cheap model for easy cases, a strong one for hard ones.
2. **`effort`.** A quality / cost / latency knob. Low for simple tasks, high for hard ones. On new models it controls thinking depth (Opus 5.5: default `medium`, thinking can't be disabled).
3. **Thinking.** Adaptive, billed as output tokens, even when display is omitted. `budget_tokens` is deprecated.
4. **Cost of tool workflows.** Caching the stable prefix, `defer_loading` / tool search, trimming results, programmatic tool calling, compaction, Batches (~50%).
5. **Parallel tool calls.** Concurrent execution, all `tool_result` blocks in one user message.

### High probability

6. **Streaming tool calls:** `input_json_delta`, `eager_input_streaming`, don't run the tool before the input is complete and validated, check `stop_reason`.
7. **Perceived vs actual latency:** streaming improves time to first token, not cost. Fast mode is speed bought with money.
8. **Metrics:** `usage` (input, output, cache read/write), cache hit rate, turns per task, cost per successful task.

### Common traps

- Picking the cheapest model "by eye", without evals.
- Counting price per token instead of cost per successful task.
- Believing hidden thinking is free.
- A timestamp at the start of the system prompt that breaks the cache.
- Running parallel calls one after another, or sending results back in separate messages.
- Running a tool on partial JSON from the stream.
- `max` effort everywhere "for quality".
