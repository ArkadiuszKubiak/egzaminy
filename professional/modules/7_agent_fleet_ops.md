# Moduł 7: Agent Fleet Operations for Software Delivery

Lekcje: 7.1 Parallel sessions and subagents · 7.2 Give Claude a feedback loop · 7.3 AI in the PR review loop · 7.4 GitHub Actions and Code Review · 7.5 Scheduled tasks and headless · 7.6 Steering long sessions · 7.7 Governing customizations · 7.8 Put recurring work on a schedule

Goal of the domain: choose the patterns and controls for operating fleets of coding agents.

## 7.1 Parallel sessions and subagents

- **Parallel sessions.** Run several Claude Code sessions at once on independent tasks, each in its **own git worktree / branch** (e.g. `git worktree add ../feature-x` or Claude Code's worktree support) so they don't overwrite each other's files. Cloud/web sessions and background tasks let work continue without your terminal.
- **Subagents vs parallel sessions.** Subagents live inside one session (isolated context, results summarised to the parent) — good for research and review side-tasks. Parallel sessions are independent workstreams you manage — good for separate features/bugs.
- **Human bottleneck.** The limit is your ability to review: pick tasks that are well-specified and verifiable; batch reviews; don't run more sessions than you can check.

## 7.2 Give Claude a feedback loop

- **Verification makes agents reliable.** Give Claude a way to check its own work: tests, type checker, linter, build, running the app, screenshots (browser automation), logs. With a feedback loop it iterates until the check passes instead of guessing.
- **How.** Document the commands in CLAUDE.md ("run `npm test` and `npm run typecheck` before finishing"); allow those commands in permission rules; write tests first (TDD) for clear targets; use a `Stop` hook to run checks and block completion while they fail.
- **Check the check.** Make sure the agent cannot "pass" by weakening the check (deleting tests, adding skips, loosening types); review test diffs.

## 7.3 AI in the PR review loop

- **Roles.** Claude can review PRs (correctness, security, edge cases, consistency with conventions), respond to review comments, and fix issues; humans stay accountable for merge decisions.
- **Signal over noise.** Configure review guidance (what matters, what to ignore — e.g. style already enforced by linters), ask for ranked, high-confidence findings with file/line references, avoid flooding PRs with nits.
- **Independent review.** A review by a separate session/agent (fresh context) is more useful than the authoring agent re-reading its own work.
- **Agent-authored PRs** go through the same (or stricter) review and CI gates as human PRs; never let an agent approve or merge its own PR.

## 7.4 GitHub Actions and Code Review

- **Claude Code GitHub Actions.** Install the GitHub app (e.g. `/install-github-app`) and the workflow (`anthropics/claude-code-action`); mention `@claude` in an issue or PR comment to have it implement, answer or fix; it runs on GitHub's runners.
- **Configuration.** API key (or cloud credentials) in **repository/organization secrets**, never in the workflow file; minimal `permissions` for the workflow token; allowed tools and max turns set in the workflow; CLAUDE.md in the repo gives project conventions.
- **Automated Code Review.** Anthropic's Code Review can review PRs automatically and post findings; teams tune it with repository guidance and treat it as an additional reviewer, not a replacement for required human approval and CI.
- **Cost control.** Trigger on relevant events only (labels, mentions, paths), cap turns, choose the model/effort per workflow, and monitor spend per repo.

## 7.5 Scheduled tasks and headless

- **Headless mode.** `claude -p "<prompt>"` runs non-interactively; `--output-format json` / `stream-json` for machine-readable results; `--allowedTools` / `--disallowedTools`, `--permission-mode`, `--max-turns` to bound behaviour; exit codes and JSON let scripts and CI act on the result. The Agent SDK offers the same harness as a library.
- **Unattended = controlled environment.** Container/sandbox, scoped short-lived credentials, network limits, outputs as PRs or reports (never direct pushes to protected branches), logs kept for audit.

## 7.6 Steering long sessions

- **Interrupt early.** Press Esc to stop and redirect as soon as the approach looks wrong; rewind (double-Esc / `/rewind`) to restore an earlier checkpoint of code and conversation.
- **Plan first.** Use plan mode for large changes, agree on the plan, then execute; keep a todo list/checklist for multi-step work.
- **Manage context.** `/clear` between unrelated tasks; `/compact` (optionally with instructions on what to keep) when context is large; `/context` to inspect usage; keep durable knowledge in CLAUDE.md or notes files rather than relying on chat history.
- **Be specific.** Concrete goals, constraints, file paths and acceptance criteria reduce drift in long sessions.

## 7.7 Governing customizations

- **Layers.** Managed (enterprise policy) settings and CLAUDE.md → user (`~/.claude/`) → project (`.claude/settings.json`, `CLAUDE.md`, `.claude/agents|skills|commands/`, `.mcp.json`) → local (`.claude/settings.local.json`, not committed). Managed settings take precedence and cannot be overridden; deny rules win.
- **Govern like code.** Project customizations live in the repo, reviewed via PRs (e.g. CODEOWNERS on `.claude/`); plugins come from approved marketplaces; MCP servers and hooks are allowlisted; versions pinned.
- **Avoid sprawl.** Too many overlapping skills/commands/agents confuse both people and the model; consolidate, document owners, retire unused ones, measure what is used.

## 7.8 Put recurring work on a schedule

- **Good candidates.** Dependency updates, flaky-test triage, nightly security scans, changelog/release notes drafts, stale-issue cleanup reports, documentation drift checks.
- **Mechanisms.** CI cron jobs running `claude -p`, GitHub Actions on `schedule`, cloud scheduled tasks (e.g. `/schedule`), Managed Agents scheduled deployments.
- **Design.** Idempotent tasks with clear outputs (PR, issue, report), bounded scope and budget, notifications only when action is needed, monitoring of each run (success, cost, output), and an owner who reviews results.
