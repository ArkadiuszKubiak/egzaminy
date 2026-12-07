## 🎯 Module 1 — key exam topics

**Related domains:** Model Selection and Optimization (16.8%: LLM Fundamentals 5.2%, Technical Fundamentals 6.1%, Model Selection 2.7%, Cost and Token 2.8%) · Claude API Mechanics (6.8%) · Output Handling (2.6%) · Debugging and Error Handling (2.6%).

Module 1 covers roughly **25–30% of the exam** in total.

### Very high probability

1. **Batch API vs real-time requests.** This was the topic of an **official sample question**. When work is non-urgent, high-volume and cost matters most, choose the Message Batches API (~50% cheaper, results within 24 h). For interactive chat, use standard requests with streaming.
2. **Model selection and tradeoffs.** Opus, Sonnet and Haiku differ in quality, latency and cost. Start with a capable model and an eval, then test cheaper options. Cost per completed task is what counts.
3. **Tokens and the context window.** Everything is measured in tokens. Input, tools, history, output and thinking share one window. The API is stateless.
4. **Thinking and effort.** `thinking: {type: "adaptive"}` and `output_config.effort`. Breaking changes across model releases: `budget_tokens`, `temperature`/`top_p`/`top_k` and prefill are removed.
5. **Handling `stop_reason`.** `max_tokens` means truncation, `refusal` means the model declined, `tool_use` means it wants a tool. Always check it before reading content.
6. **Errors and retries.** Fix a 400 rather than retrying it. Retry a 429 with backoff and `retry-after`. Retry 5xx/529 with backoff. The SDK retries twice by default.

### High probability

7. **Prompt caching.** It works by prefix match in the order tools → system → messages. It uses `cache_control`, has a 5 min (or 1 h) TTL, max 4 breakpoints and a minimum length, and reports cache `usage` fields.
8. **Structured outputs.** `output_config.format` or `messages.parse()` instead of asking for JSON. Add defensive parsing and skepticism toward confident output.
9. **Streaming.** Use it for long outputs (avoids timeouts) and in UIs (faster time to first token). SSE events, the `get_final_message()` helper.
10. **Prompting techniques.** Zero-shot, single-shot, multi-shot (few-shot).
11. **SDK vs REST.** The `x-api-key` and `anthropic-version` headers, the async client, third-party platforms (Bedrock, Vertex, Foundry) with dedicated clients.

### Common traps

- Confusing `max_tokens` (output cap, includes thinking) with the context window (`max_input_tokens`).
- "Set temperature=0 for determinism". On current models that parameter is removed.
- `display: "omitted"` doesn't reduce thinking cost. Lower `effort` does.
- Batch results are joined on `custom_id`, not by position.
