# Moduł 4: Evaluation Engineering & Quality Assurance

Lekcje: 4.1 Continuous evals in CI · 4.2 Creating tools that Claude picks · 4.3 Calibrating LLM-as-judge (uzupełnienie z opisu domeny)

Goal of the domain: build evaluation systems, calibrate LLM-as-judge evaluators, and gate releases on them.

## 4.1 Continuous evals in CI

- **Eval = dataset + harness + grader + threshold.** Dataset: representative real inputs, edge cases, adversarial cases, and every past production failure. Harness: runs the exact production prompt/tools/model config. Grader: code, LLM judge or human. Threshold: what score blocks a release.
- **Grader order of preference.** Code-based (exact match, regex, JSON schema validity, unit tests, tool-call assertions) → LLM-as-judge with a rubric → human review (gold standard, used to calibrate the others).
- **What triggers evals.** Any change to the system prompt, tool definitions/descriptions, model ID, effort, retrieval config or agent code runs the suite in CI; nightly runs on the full set catch slow drift; model upgrades run the full suite before canary.
- **Gating.** Fail the build on hard failures (critical cases must pass: safety, compliance, schema validity) and on aggregate drops beyond measured noise vs the main-branch baseline. Store results per commit so trends are visible.
- **Noise and statistics.** Model output varies between runs; measure run-to-run variance (repeat runs or bootstrap confidence intervals) and set thresholds accordingly. Small sets (e.g. 50 cases) cannot detect small differences; grow the set or gate on larger effects.
- **Cost and speed of CI evals.** Use a fast smoke subset on every PR and the full set nightly or before release; cache stable prefixes; use the Batches API for large offline runs; pick a cheaper judge model if calibration shows it agrees with humans.
- **Avoid contamination.** Don't put eval cases into the prompt as few-shot examples; keep a held-out split; refresh with new production samples.
- **Agent evals.** Grade outcomes (final state: tests pass, ticket updated correctly) and process constraints (no forbidden tool calls, number of steps, cost) rather than exact trajectories, since many paths can be valid.

## 4.2 Creating tools that Claude picks

- **Tool selection is evaluable.** Build a set of prompts with the expected tool (or "no tool") and measure selection accuracy and argument correctness; run it when you change tool names/descriptions or the model.
- **Names and descriptions.** Clear, distinct names (namespacing by service, e.g. `jira_search_issues` vs `github_search_issues`); descriptions say what the tool does, **when to use it and when not to**, what each parameter means, formats and examples; mention limitations. Descriptions are prompts — the most important factor in selection.
- **Fewer, better tools.** Consolidate overlapping tools into one well-designed tool (e.g. `schedule_event` instead of `list_users` + `list_events` + `create_event` when the workflow always chains them); avoid near-duplicates that confuse selection.
- **Schemas.** Precise JSON Schema (types, enums, required fields, patterns), `strict: true` for guaranteed valid inputs; meaningful parameter names (`user_id`, not `id`).
- **Responses designed for the model.** Return high-signal content (names, not opaque UUIDs only), paginate/truncate large outputs with guidance ("showing 20 of 340; refine with filter X"), and return **actionable error messages** (`is_error: true` with what went wrong and how to fix it).
- **Iterate with evidence.** Read transcripts of failures (wrong tool, wrong args, redundant calls), refine descriptions, re-run the tool-selection eval; Claude itself can help analyse transcripts and propose description improvements.

## 4.3 Calibrating LLM-as-judge

- **Rubric.** Specific, observable criteria (required facts, forbidden claims, format, tone), a defined scale with anchors, and ideally a reference answer. Ask for reasoning before the score; binary or small ordinal scales are more reliable than 1–10.
- **Calibration.** Label a sample with humans (ideally 2+ raters, measure inter-rater agreement), compare judge vs human (agreement, Cohen's kappa, confusion matrix), iterate on the rubric until agreement is acceptable, then re-check periodically and whenever the judge model or rubric changes.
- **Biases.** Position bias (in pairwise comparisons swap order and average), verbosity bias (longer looks better), self-preference (judge favours its own outputs — use a different/stronger judge model or verify against humans), leniency. One criterion per judge call reduces confusion.
- **Pairwise vs pointwise.** Pairwise (A vs B) is good for comparing versions; pointwise with rubric is good for absolute gates.
- **Judge as a versioned artifact.** Version the judge prompt, model and rubric; a judge change is a measurement change and must be validated before using its scores to gate releases.
