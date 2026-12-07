## 🎯 Module 4 — key exam topics

**Exam domain:** Evaluation Engineering and Quality Assurance. The official weight is not known. Probabilities are an estimate.

### Very high probability

1. **Eval gate in CI.** What triggers it (prompt, tool descriptions, model, `effort`), what it blocks on (hard critical cases plus a drop larger than noise) and how to speed it up (smoke on PRs, the full set nightly, Batches).
2. **LLM judge calibration.** A rubric with anchors and a reference answer, reasoning before the score, comparison with human labels (kappa), recalibration after a judge change. Biases: position, length, preference for its own answers.
3. **Statistical noise.** A small difference on a small set isn't proof. Remedies: repeats, confidence intervals, a bigger set, a threshold based on measured variance.
4. **Designing tools for accurate selection.** Unambiguous namespaced names, "when yes and when no" descriptions, merging overlapping tools, `strict: true`, errors with fixing instructions, a selection-accuracy eval.

### High probability

5. **Agent evals:** score the outcome and constraints instead of the exact trajectory.
6. **Eval set:** representative, with edge and adversarial cases, extended with production failures, with a held-out split, no prompt contamination.
7. **Pairwise vs pointwise:** choosing a version vs an absolute gate.

### Common traps

- "Let's ask the model whether its answer is good" (self-assessment without calibration).
- A 1–10 scale with no anchors.
- The same example in the prompt and in the test set.
- Requiring an agent to make an identical sequence of tool calls.
- Two tools with nearly the same description ("search" and "find").
- Changing the judge and the product prompt at the same time.
