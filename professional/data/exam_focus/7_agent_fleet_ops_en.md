## 🎯 Module 7 — key exam topics

**Exam domain:** Agent Fleet Operations for Software Delivery. The official weight is not known. Probabilities are an estimate.

### Very high probability

1. **Feedback loop.** The most common correct answer to "the agent hands back code that doesn't work": give it tests, types, a build or screenshots to verify its own work (CLAUDE.md, allow rules, a `Stop` hook). Make sure it doesn't weaken the tests.
2. **Parallelism.** Separate worktrees or branches for parallel sessions. Subagents for side tasks within one session. The constraint is review throughput.
3. **Headless and scheduling.** `claude -p`, `--output-format json`, `--allowedTools`, `--max-turns`, `--permission-mode`. The result as a PR or report, a sandbox, short-lived credentials, an owner and monitoring.
4. **GitHub Actions.** `@claude`, `anthropics/claude-code-action`, the key in secrets, minimal token `permissions`, triggering on relevant events, turn limits.
5. **Governing customizations.** Settings layers (managed > … > user), deny wins, project customizations in the repo with review (CODEOWNERS), approved marketplaces, avoiding sprawl.

### High probability

6. **AI in PR review:** high-confidence findings with lines, review guidelines, an independent session, a human decides the merge, an agent doesn't approve its own PR.
7. **Steering long sessions:** Esc, `/rewind`, plan mode, `/clear` and `/compact`, `/context`, durable knowledge in CLAUDE.md.
8. **Choosing recurring tasks:** idempotent, with a clear output and bounded scope, notifications only when action is needed.

### Common traps

- Two sessions editing the same working directory.
- An API key written into the workflow YAML file.
- A workflow with `write-all` permissions "so it works".
- An agent that merges its own PRs.
- One session dragged on for days with an ever larger, cluttered context.
- Every team adding its own skills and commands with no review and no owner.
- A scheduled task that sends a notification on every run, even when nothing happened.
