## 🎯 Module 8 — key exam topics

**Exam domain:** Cost and Latency Optimization at Scale. The official weight is not known. Probabilities are an estimate.

Each topic follows the same layout: a typical **scenario**, the **correct answer** with reasoning, **why the wrong answers are wrong**, and **how to recognise it**.

---

### Very high probability

#### 1. Choosing the model with evals

**Scenario:** model X costs half as much per token as model Y, but on an agent task it needs 3× more turns and fails twice as often. Which to choose?

**Correct answer:** what decides is **cost per successful task**, not token price:

```
cost per successful task = (cost of all turns + retries) / number of successful tasks
```

- build an eval on your task,
- start with a strong model, then test cheaper models and lower `effort`,
- keep **the cheapest configuration that passes the quality bar**,
- **routing**: a small model (e.g. Haiku) for easy cases, a strong one for hard ones, escalation on low confidence.

Example prices (per million input / output tokens; check the current pricing page): Haiku 5.5 $0.10 / $0.50, Sonnet 5.5 $2 / $10, Opus 5.5 $4 / $20, Fable 5.2 $8 / $40. **Output tokens cost about 5× input tokens.**

**Why the wrong answers are wrong:**
- **"Always the cheapest model"**: more turns and failures can make the task pricier.
- **"Always the strongest model"**: overpaying for easy cases.
- **"Position on a public leaderboard"**: leaderboards don't measure your task.

**How to recognise it:** "which model", "cost and quality" → eval + cost per successful task + routing.

---

#### 2. `effort`

**Scenario:** in Claude Code a developer mostly does small renames, but sometimes debugs a hard race condition.

**Correct answer:** `effort` (`low`, `medium`, `high`, `xhigh`, `max`) is a **quality / cost / latency** knob:
- low for routine edits and lookups (faster, cheaper),
- high for hard debugging, architecture and multi-file refactors,
- in Claude Code via `/effort`, `/model`, settings or per subagent,
- in the API the `effort` parameter. On new models it's the main control of thinking depth (Opus 5.5: default `medium`, thinking can't be disabled).

*Rule:* the lowest level that passes the evals for that task type.

**Why the wrong answers are wrong:**
- **"`max` always, developer time costs more"**: slower and pricier on simple tasks.
- **"`effort` is temperature"**: it's a different parameter.
- **"On Opus 5.5 disable thinking with `thinking: disabled`"**: unsupported; the knob is `effort`.

**How to recognise it:** "simple vs hard tasks", "less thinking" → `effort` matched to the task.

---

#### 3. Thinking and its cost

**Scenario:** the app hides thinking from users (`display: "omitted"`), and the team assumes this will lower the bill.

**Correct answer:**
- thinking is **adaptive** (`thinking: {type: "adaptive"}`): the model decides how much to think, and `effort` steers it,
- thinking tokens are billed as **output tokens**, even when display is omitted or summarised. The display setting changes what you see, not what you pay,
- more thinking = a longer time to the first answer token,
- in a tool loop, thinking blocks are sent back **unchanged**.

**Why the wrong answers are wrong:**
- **"Hidden thinking is free"**: false.
- **"Set `budget_tokens: 1024`"**: deprecated or rejected on new models.
- **"Strip thinking blocks from history to save money"**: breaks continuity and can end in an error.

**How to recognise it:** "cost of thinking", "hidden reasoning" → billed as output, steered by `effort`.

---

#### 4. The cost of tool-heavy workflows

**Scenario:** an agent makes 25 turns per task, each tool returns about 20K tokens, and it has 400 tool definitions. Final answers are short, and the bill is huge.

**Correct answer:** every turn sends **the whole context** (definitions + history + all results), so cost rises with every turn. Levers:

| Lever | What it gives |
|---|---|
| **prompt caching** of the stable prefix | a cache read is a fraction of the input price. The prefix must be byte-identical: no timestamps, stable tool order |
| **tool search** (`defer_loading: true`) | definitions loaded when needed, not 400 every turn |
| **trimming results** | only the needed fields, pagination, summaries |
| **programmatic tool calling** | the model writes code that calls tools and filters data in a sandbox, and only the result enters the context |
| **context editing / compaction** | clearing old results, summarising history |
| **fewer turns** | one task-level tool instead of five "chatty" ones, parallel calls |
| **Batches API** | about 50% cheaper for work that needn't be immediate |

**Why the wrong answers are wrong:**
- **"A bigger context window"**: doesn't lower cost.
- **"Caching alone solves everything"**: cache reads aren't free, and large results keep growing in the history.
- **"A timestamp at the start of the system prompt"**: breaks the cache on every request.

**How to recognise it:** "many turns", "large tool results", "hundreds of tools" → caching, tool search, trimming, programmatic tool calling.

---

#### 5. Parallel tool calls

**Scenario:** the model returned three independent `tool_use` blocks in one response. How do you send back the results?

**Correct answer:** run them **concurrently** and send **all results in one user message**:

```python
results = await asyncio.gather(*(run_tool(b) for b in tool_use_blocks))
messages.append({"role": "user", "content": [
    {"type": "tool_result", "tool_use_id": b.id, "content": r}
    for b, r in zip(tool_use_blocks, results)
]})
```

- gain: fewer round trips = lower latency and fewer context re-sends,
- **dependent calls** (B needs A's result) can't be parallelised,
- `disable_parallel_tool_use` turns parallelism off when strict ordering is needed.

**Why the wrong answers are wrong:**
- **"Run them one by one, each result in its own message"**: loses the gain and **teaches the model to stop parallelising**.
- **"Merge the results into one text without `tool_use_id`"**: results must be tied to calls.

**How to recognise it:** "several independent calls", "latency" → concurrent + one message.

---

### High probability

#### 6. Streaming tool calls

**Scenario:** Claude writes a 3,000-line file with a `write_file` tool, and the user stares at a "frozen" spinner for a long time.

**Correct answer:** streaming with **`eager_input_streaming: true`** on the tool. Input fragments (`input_json_delta`) arrive as they're generated, so the UI shows progress. But:
- **don't run the tool on partial JSON**: it's for display only,
- once the block ends, **validate the input against the schema**,
- check **`stop_reason`**: with `max_tokens` the input may be truncated, and a tolerant parser can "silently" return an incomplete object. Then don't run it; retry with a higher limit.

**Trap:** running the tool on the first fragment that "parses".

#### 7. Perceived vs actual latency

**Scenario:** users wait 10+ s for the first character because the model is thinking. Answer quality is good.

**Correct answer:** **streaming** and summarised thinking or a progress indicator improve **perceived** latency without changing quality. Streaming **doesn't change cost** or token count. **Fast mode** is the same model with faster generation at a higher price (speed bought with money, not quality).

**Order of latency levers by risk:** settings (caching, streaming, thinking display) → loop changes (parallelism, fewer turns, shorter answers) → tradeoffs (lower `effort`, a smaller model, fast mode). An eval checks every change.

**Trap:** "turn on streaming to cut the bill", or starting with a smaller model.

#### 8. Metrics

**Scenario:** how do you measure whether an optimisation worked?

**Correct answer:** the **`usage`** field per request (`input_tokens`, `output_tokens`, `cache_read_input_tokens`, `cache_creation_input_tokens`), aggregated per task: **cost per successful task**, cache hit rate, turns per task, time to first token, time for the whole task. Success = lower cost **with quality maintained** (an eval).

**Trap:** "the bill dropped 45%, so it worked", without checking success rate.

---

### Common traps

- Picking the cheapest model "by eye", without evals.
- Counting price per token instead of cost per successful task.
- Believing hidden thinking is free.
- A timestamp at the start of the system prompt, or a changing tool order, breaking the cache.
- Running parallel calls one after another, or sending results back in separate messages.
- Running a tool on partial JSON from the stream.
- `max` effort everywhere "for quality".
- Fast mode for nightly batch jobs (instead of Batches).
