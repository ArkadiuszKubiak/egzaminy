## The CCDV-F exam — what to know

Source: official *Claude Certified Developer – Foundations Exam Guide*, version 1.1 (November 2026).

### Format

| | |
|---|---|
| Items | **53** |
| Item types | multiple-choice **and multiple-response** — each item states how many to select |
| Time | **120 minutes** (about 2 min 15 s per item) |
| Passing score | **720** on a 100–1000 scale |
| Result | pass/fail plus percent correct per domain |
| Validity | 12 months, free renewal (non-proctored assessment) |
| Retakes | after 14, 30, then 90 days; max 4 attempts per 12 months |

### Domain weights (blueprint)

| # | Domain | Weight | Course modules |
|---|---|---|---|
| 2 | **Applications and Integration** | **33.1%** | 1, 2, 3, 5 |
| 5 | **Model Selection and Optimization** | **16.8%** | 1, 4 |
| 1 | **Agents and Workflows** | **14.7%** | 2, 5 |
| 6 | Prompt and Context Engineering | 11.0% | 2 |
| 8 | Tools and MCPs | 10.6% | 2, 3 |
| 7 | Security and Safety | 8.1% | 3, 4 |
| 3 | Claude Code | 3.1% | 3 |
| 4 | Eval, Testing, and Debugging | 2.6% | 4 |

The top three domains are **about 65% of the exam**. Largest single skills: Claude Application Design (8.6%), Software Engineering Foundations (7.4%), Claude API Mechanics (6.8%), Technical Fundamentals (6.1%), Agent Construction (5.3%), LLM Fundamentals (5.2%).

### Item style (from the official samples)

- A short **scenario** (2–3 sentences) with a concrete constraint, e.g. "cost is the primary concern, results needed by morning".
- Question: *"Which approach best fits the requirement?"*, *"Which mitigation is most effective?"*.
- Distractors are plausible but have one of these traits:
  - they **ignore the key constraint** (e.g. speed when cost matters),
  - they rely on a **non-enforceable control** ("ask users to…"),
  - they use **absolute wording** ("regardless of quality", "can reach any API", "always"),
  - they **confuse parameters** (e.g. temperature has nothing to do with prompt injection).

### Answering strategy

1. Find the **constraint** in the scenario first (cost, latency, security, reuse, maintainability).
2. Eliminate options that don't address it or are "requests" rather than mechanisms.
3. Be wary of "always", "never", "any", "regardless".
4. For multiple-response items, select **exactly** the stated number.
5. **Don't guess by length.** In the 3 official samples the correct option happened to be the longest, but that's too small a sample to rely on. In this app option length is deliberately random.

### Blueprint topics weakly covered by the course modules

Study these separately:
- **Software Engineering Foundations (7.4%)** — REST APIs, JSON, async programming, version control (git), SDLC, code review, small- and large-scale refactoring.
- **Agentic frameworks** — Strands, LangGraph, PydanticAI (what they're for, when to use them).
- **Claude interfaces** — how Claude interprets instructions across Claude Code, Desktop, claude.ai, the API and SDKs.
- **Fast mode**, websockets, session hygiene, plugin dependencies.
