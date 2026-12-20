## The CCDV-P exam — what to know

Source: the *Claude Certified Developer – Professional Prep Courses* list. **The official exam guide (format, domain weights, passing score) couldn't be found**, so those fields are empty. Fill them in once the guide is available.

### Format

| | |
|---|---|
| Items | **70** (per a full-length practice test that follows exam guide v1.0) |
| Item types | multiple-choice and **select two** (about 14 of 70); select-two items score only if both answers are correct |
| Time | **120 minutes** (about 1 min 45 s per item) |
| Passing score | unknown (the app's mock exam assumes 72%, as in Foundations) |

### Domains and app modules

| Module | Domain | Course lessons |
|---|---|---|
| 1 | Production Integration, Reliability, and Knowledge Grounding | 2 |
| 2 | Advanced Agent Architecture and Orchestration | 11 |
| 3 | Observability and Production Monitoring | 3 |
| 4 | Evaluation Engineering and QA | 2 |
| 5 | Runtime Guardrails and Production Security | 9 |
| 6 | Advanced Debugging and Incident Response | 4 |
| 7 | Agent Fleet Operations for Software Delivery | 8 |
| 8 | Cost and Latency Optimization at Scale | 6 |

The weights aren't known. The lesson count is only a hint of how much material a domain covers.

### How Professional differs from Foundations

- **Production instead of basics:** reliability, monitoring, runtime security, incident response, cost at scale.
- **A fleet of agents:** many sessions, schedules, CI/CD, governance of customizations.
- **Decisions based on measurement:** evals, metrics, cost per successful task.

### Question style in this app

- A scenario with a specific constraint (cost, latency, security, no supervision, scale).
- Wrong answers usually:
  - **ignore the constraint** in the scenario,
  - rely on **a request instead of a mechanism** ("ask the model to…", "add it to CLAUDE.md") where enforcement is needed (a hook, permissions, CI, managed settings),
  - **remove the human** from high-stakes decisions (merge, deploy, P1),
  - treat **the symptom instead of the cause**,
  - contain **absolute words** ("always", "regardless", "never").

### Answering strategy

1. Find the **constraint** and the **stakes** in the scenario (what happens on an error).
2. Prefer **deterministic mechanisms** (hooks, permissions, managed settings, CI) over prompt instructions for security and compliance.
3. Prefer **measurable** solutions (evals, metrics, `usage`) over guesswork.
4. Cheap and safe levers first, tradeoffs after.
5. **Don't guess by length.** In this app the length of the correct answer is deliberately varied.
