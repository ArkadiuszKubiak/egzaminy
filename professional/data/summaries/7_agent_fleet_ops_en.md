## Module 7: Agent Fleet Operations for Software Delivery — summary with explanations

Module goal: choose the patterns and controls for running a fleet of coding agents.

### 7.1 Parallel sessions and subagents

- **Parallel sessions:** several Claude Code sessions at once on independent tasks, each in a **separate git worktree or branch** so they don't overwrite each other's files. Cloud sessions and background tasks run without your terminal.
- **Subagent vs parallel session:**
  - a subagent works inside one session (isolated context, result summarised for the parent) and suits side tasks like research or review,
  - a parallel session is an independent workstream (a separate feature or bug).
- **The human is the bottleneck:** pick well-specified, verifiable tasks. Don't run more sessions than you can review.

### 7.2 A feedback loop for Claude

- **Verification makes the agent reliable:** tests, type checker, linter, build, running the app, screenshots (browser automation), logs. With a feedback loop, Claude iterates until the check passes instead of guessing.
- **How to do it:**
  - commands written into CLAUDE.md,
  - those commands allowed in permission rules,
  - TDD for a clear target,
  - a `Stop` hook that won't let it finish until checks pass.
- **Check the check itself:** the agent mustn't "pass" by weakening a test (deleting it, skipping it, loosening types). Review test diffs.

### 7.3 AI in the PR review loop

- **Roles:** Claude reviews PRs (correctness, security, edge cases, conventions), answers comments and makes fixes. The merge decision belongs to humans.
- **Signal over noise:** review guidelines (what matters, what to skip, e.g. style the linter already enforces), ranked high-confidence findings with a file and line reference, no flood of nits.
- **Independent review:** a separate session with fresh context is more valuable than the author re-reading its own code.
- **Agent-authored PRs** go through the same (or stricter) review and CI gates. An agent never approves or merges its own PR.

### 7.4 GitHub Actions and Code Review

- **Claude Code GitHub Actions:** the GitHub app (`/install-github-app`) and the `anthropics/claude-code-action` workflow. Mentioning `@claude` in an issue or PR asks for an implementation, an answer or a fix. Runs on GitHub runners.
- **Configuration:**
  - the API key in **repository or organization secrets**, never in the workflow file,
  - minimal token `permissions`,
  - allowed tools and a turn limit,
  - CLAUDE.md with the project's conventions.
- **Automated Code Review:** automatic PR reviews, tuned with repository guidelines. It's an extra reviewer, not a replacement for required human approval and CI.
- **Cost:** trigger only on relevant events (labels, mentions, paths), a turn limit, model and `effort` matched to the workflow, spend monitoring per repo.

### 7.5 Scheduled tasks and headless

- **Headless:** `claude -p "..."` runs non-interactively.
  - `--output-format json`/`stream-json` gives machine-readable output,
  - `--allowedTools`/`--disallowedTools`, `--permission-mode` and `--max-turns` bound the behaviour,
  - scripts and CI act on the exit code and JSON.
  The Agent SDK is the same harness as a library.
- **Unsupervised means a controlled environment:** sandbox, short-lived narrowly scoped credentials, limited network, the result as a PR or report (never a push to a protected branch), logs for audit.

### 7.6 Steering long sessions

- **Interrupt early:** Esc stops it and lets you correct course. A double Esc or `/rewind` restores an earlier checkpoint of code and conversation.
- **Plan first:** `plan` mode for big changes, agree on the plan, then execute. A task list for multi-step work.
- **Context:**
  - `/clear` between unrelated tasks,
  - `/compact` (with an instruction about what to keep) when the context grows,
  - `/context` shows usage,
  - durable knowledge in CLAUDE.md or notes.
- **Be concrete:** goals, constraints, paths, acceptance criteria. That limits drift in a long session.

### 7.7 Governing customizations

- **Layers:**
  1. managed (company policy),
  2. user (`~/.claude/`),
  3. project (`.claude/settings.json`, `CLAUDE.md`, `.claude/agents|skills|commands/`, `.mcp.json`),
  4. local (`.claude/settings.local.json`, outside the repo).
  Managed takes precedence, and deny wins.
- **Govern them like code:** project customizations in the repo, reviewed through PRs (e.g. CODEOWNERS on `.claude/`), plugins from approved marketplaces, an allowlist of MCP servers and hooks, pinned versions.
- **Avoid sprawl:** overlapping skills, commands and agents confuse people and the model. Consolidate, assign owners, remove unused ones.

### 7.8 Recurring work on a schedule

- **Good tasks:** dependency updates, triaging flaky tests, nightly security scans, release-note drafts, reports on stale issues, detecting outdated docs.
- **Mechanisms:** a CI cron with `claude -p`, GitHub Actions `schedule`, cloud scheduled tasks (`/schedule`), Managed Agents schedules.
- **Task design:**
  - an idempotent task with a clear output (PR, issue, report),
  - bounded scope and budget,
  - notifications only when action is needed,
  - monitoring of every run,
  - an owner who reviews the results.

### Key takeaways

1. Parallel sessions in separate worktrees. Subagents for side tasks within one session. Your review is the limit.
2. A feedback loop (tests, types, build, screenshots) is the strongest quality lever. Make sure the agent doesn't weaken tests.
3. AI in review: high-confidence findings with lines. Humans own the merge, and an agent doesn't approve its own PR.
4. GitHub Actions: secrets in secrets, minimal token permissions, turn limits, trigger only on relevant events.
5. Headless: `-p`, JSON, `--allowedTools`, `--max-turns`. The result as a PR or report.
6. Long sessions: Esc, `/rewind`, plan mode, `/clear`, `/compact`, CLAUDE.md.
7. Customizations: layers with managed on top, review like code, no sprawl. Recurring work: idempotent, bounded, monitored, with an owner.
