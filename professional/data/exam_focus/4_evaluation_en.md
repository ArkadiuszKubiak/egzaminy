## 🎯 Module 4 — key exam topics

**Exam domain:** Evaluation Engineering and Quality Assurance. The official weight is not known. Probabilities are an estimate.

Each topic follows the same layout: a typical **scenario**, the **correct answer** with reasoning, **why the wrong answers are wrong**, and **how to recognise it**.

---

### Very high probability

#### 1. Eval gate in CI

**Scenario:** the full eval set (2,000 cases) takes 3 hours, so developers skip it, and regressions reach production.

**Correct answer:** layered evals, each in its place:

| When | What | Purpose |
|---|---|---|
| Every PR changing a prompt, tool descriptions, model, `effort` | **smoke** (e.g. 50–100 cases) + hard critical cases | fast feedback, block obvious regressions |
| Nightly / before a release | **full set**, e.g. via Batches (cheaper) | precise measurement |

- **What blocks:** a failure of a hard critical case (security, compliance) **or** a drop larger than the measured noise.
- **What triggers:** a change in paths with prompts, tools and model configuration.

**Why the wrong answers are wrong:**
- **"The full set on every commit"**: too slow and too expensive, so people work around it.
- **"Remove evals from CI, we'll test manually"**: no control.
- **"Block on any 0.1-point drop"**: noise causes false blocks.

**How to recognise it:** "too slow", "people skip it" → layers (smoke + nightly full). "False alarms" → a noise-based threshold.

---

#### 2. Calibrating an LLM judge

**Scenario:** an LLM judge scores answers on a 1–10 scale, and the scores don't match experts' ratings.

**Correct answer:**
- **a rubric with anchors**: what each score concretely means (e.g. "2 = one factual error"),
- **a reference answer** to compare against,
- **reasoning before the score** (the model analyses first, then scores),
- **comparison with human labels** (agreement, e.g. kappa) on a sample,
- **recalibration** after every change of the judge model.

**Known judge biases:** position (prefers the first answer, so swap the order), length (prefers longer), preference for its own answers.

**Why the wrong answers are wrong:**
- **"A 1–10 scale with no description"**: everyone (and the model) reads it differently.
- **"The same model judges its own answers without calibration"**: self-assessment is biased.
- **"Higher judge temperature for diversity"**: more noise.

**How to recognise it:** "the judge disagrees with experts" → rubric, anchors, calibration against humans.

---

#### 3. Statistical noise

**Scenario:** a new prompt scored 83% instead of 81% on a 50-case set. The team wants to ship it as "better".

**Correct answer:** 2 points on 50 cases is one case, so probably noise. Before deciding:
- **repetitions** (several runs) and measured variance,
- **confidence intervals**,
- **a larger set**,
- **a decision threshold** larger than the measured noise.

**Why the wrong answers are wrong:**
- **"Every improvement counts"**: without checking noise, it's a lottery.
- **"Temperature 0 removes noise"**: it reduces it but doesn't remove it, and the set is still too small.

**How to recognise it:** "small difference", "small set", "results fluctuate" → repetitions, confidence intervals, a larger set.

---

#### 4. Tools the model picks correctly

**Scenario:** an agent has tools `search` and `find`. It often picks the wrong one or passes wrong parameters.

**Correct answer:**

```json
{
  "name": "crm_search_customers",
  "description": "Search customers by email or name. Use for questions about a specific customer. Do NOT use for orders (use orders_search).",
  "strict": true,
  "input_schema": {"type": "object", "properties": {
      "query": {"type": "string", "description": "Email or full name"}},
    "required": ["query"]}
}
```

- **unambiguous, namespaced names** (`crm_…`, `orders_…`),
- **a "when to use, when not to" description**,
- **merging overlapping tools** into one,
- **`strict: true`** for correct parameters,
- **errors with fix instructions** ("no customer found; try the full email"),
- **an eval of tool-selection accuracy** (did the model pick the right one on a set of questions).

**Why the wrong answers are wrong:**
- **"Tell the prompt to be careful when choosing"**: doesn't remove the ambiguity.
- **"A bigger model"**: pricier, and the design problem stays.

**How to recognise it:** "picks the wrong tool", "similar tools" → names, descriptions, merging, a selection eval.

---

### High probability

#### 5. Agent evals

**Scenario:** an agent test requires the exact sequence `search` → `read` → `write`. An agent that does `read` → `search` → `write` with a correct result fails the test.

**Correct answer:** grade **the final outcome and the constraints** (task done, no forbidden actions, cost and turns within limits), not the exact trajectory.

**Trap:** requiring an identical sequence of calls. Brittle, and it penalises correct solutions.

#### 6. A good eval set

**Scenario:** the set contains only "nice" examples from the docs, everything passes, and production has bugs.

**Correct answer:** a set representative of production traffic, with edge and adversarial cases, topped up with production failures, with a held-out part. Examples from the prompt (few-shot) **must not** be in the test set (contamination).

**Trap:** the same example in the prompt and in the test set.

#### 7. Pairwise comparison vs pointwise scoring

**Scenario:** the team is choosing between two prompt versions, and separately needs a "quality ≥ 4/5" gate.

**Correct answer:** **pairwise comparison** (A vs B, with swapped order) to choose a version, since it's more sensitive to differences. **Pointwise scoring with a rubric** for an absolute gate.

**Trap:** changing the judge and the product prompt at the same time. You can't tell what changed the score.

---

### Common traps

- "Let's ask the model whether its answer is good" (self-assessment without calibration).
- A 1–10 scale with no anchors.
- Conclusions from a 2-point difference on 50 cases.
- The same example in the prompt and in the test set.
- Requiring an identical sequence of tool calls from an agent.
- Two tools with nearly the same description ("search" and "find").
- Changing the judge and the product prompt at the same time.
