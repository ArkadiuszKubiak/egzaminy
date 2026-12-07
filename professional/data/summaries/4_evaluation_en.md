## Module 4: Evaluation Engineering & Quality Assurance — summary with explanations

Module goal: build evaluation systems, calibrate LLM judges and make releases depend on them.

### 4.1 Continuous evals in CI

- **An eval has four parts:**
  1. a dataset: representative inputs, edge cases, adversarial cases and every past production failure,
  2. a harness: the same prompt, tools and configuration as production,
  3. a grader: scoring by code, an LLM judge or a human,
  4. a threshold that blocks the release.
- **Grader order:** code (exact match, regex, JSON schema, tests, assertions on tool calls), then an LLM judge with a rubric, and finally a human (the gold standard, used for calibration).
- **When to run:** every change to the prompt, tool descriptions, model, `effort`, retrieval config or agent code runs the evals in CI. Nightly runs on the full set catch slow drift.
- **Gating:**
  - hard failures on critical cases (safety, compliance, schema),
  - a score drop against the main-branch baseline that's larger than noise.
  Results are stored per commit.
- **Noise:** results vary between runs. Measure the variance (repeats, bootstrap confidence intervals) and choose the threshold accordingly.
  *Trap:* 50 cases won't detect a 2-point difference.
- **CI cost:** a fast smoke subset on every PR, the full set nightly or before release, the Batches API for big runs, a cheaper judge if calibration justifies it.
- **Contamination:** eval cases must not end up in the prompt as few-shot examples. Keep a held-out set.
- **Agent evals:** score the outcome (final state: tests pass, ticket correctly updated) and the constraints (forbidden tools, number of steps, cost), not the exact path. There are often many correct paths.

### 4.2 Tools that Claude picks well

- **Tool choice can be measured:** a set of prompts with the expected tool (or "no tool") lets you compute selection accuracy and argument correctness.
- **Names and descriptions:**
  - unambiguous names with namespacing (`jira_search_issues` vs `github_search_issues`),
  - the description says what the tool does, **when to use it and when not to**, what the parameters mean, with formats, examples and limitations.
  *Why it matters:* a tool description works like a prompt and has the biggest effect on selection.
- **Fewer, better tools:** merge tools that always appear in a chain (e.g. `schedule_event` instead of three separate ones). Avoid near-duplicates.
- **Schema:** types, enums, required fields, patterns, `strict: true`. Parameter names should explain themselves (`user_id`, not `id`).
- **Responses for the model:**
  - high-signal (names, not bare UUIDs),
  - pagination with a hint ("20 of 340, narrow with filter X"),
  - **errors with instructions for fixing them** (`is_error: true`).
- **Iterate on evidence:** read transcripts of failures (wrong tool, wrong arguments, redundant calls), improve descriptions, re-run the selection eval.

### 4.3 Calibrating an LLM judge

- **Rubric:** concrete criteria (required facts, forbidden claims, format), a scale with described levels, ideally a reference answer. Reasoning before the score. A binary or short scale is more stable than 1–10.
- **Calibration:**
  1. human labels, ideally 2+ raters with measured agreement,
  2. compare the judge with humans (agreement, Cohen's kappa, confusion matrix),
  3. fix the rubric,
  4. check again after every change of the judge model or rubric.
- **Biases:**
  - position (swap the order in pairwise comparisons),
  - length,
  - preference for its own answers (a different or stronger judge model, human checks),
  - leniency.
  One criterion per judge call reduces confusion.
- **Pairwise vs pointwise:** pairwise comparison is for choosing a version, pointwise scoring with a rubric is for absolute gates.
- **The judge is a versioned artifact:** changing it changes the measuring instrument, which must be validated before it starts gating releases.

### Key takeaways

1. Eval = dataset + production harness + grader + threshold. Every change to the prompt, tools or model runs it.
2. Code > LLM judge with a rubric > human (calibration).
3. Gate: hard critical cases plus a drop beyond measured noise.
4. Production failures become test cases. Don't contaminate the prompt with eval examples.
5. Agents are scored on outcome and constraints, not the exact trajectory.
6. Tools: unambiguous names, "when yes and when no" descriptions, fewer tools, `strict: true`, errors with fixing instructions, a selection eval.
7. Judge: a rubric with anchors, calibration against humans, bias checks, versioning.
