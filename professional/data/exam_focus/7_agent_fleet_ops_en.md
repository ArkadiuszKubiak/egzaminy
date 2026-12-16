## 🎯 Module 7 — key exam topics

**Exam domain:** Agent Fleet Operations for Software Delivery. The official weight is not known. Probabilities are an estimate.

Each topic follows the same layout: a typical **scenario**, the **correct answer** with reasoning, **why the wrong answers are wrong**, and **how to recognise it**.

---

### Very high probability

#### 1. The feedback loop

**Scenario:** Claude often hands back code that compiles but fails at runtime.

**Correct answer:** give the agent a way to **check its own work**:
- test, type, lint and build commands **written into CLAUDE.md** ("before finishing, run `npm test` and `npm run typecheck`"),
- those commands **allowed in permissions** (so it doesn't ask every time),
- **TDD**: first a test describing the expected behaviour,
- **screenshots** via browser automation (e.g. a Playwright MCP) for UI,
- **a `Stop` hook** that runs the tests and blocks finishing (exit 2) until they pass (with an iteration limit).

**Check the check itself:** the agent mustn't "pass" by weakening tests (deleting them, skipping them, loosening assertions). Test diffs are reviewed separately, and CI can block removed tests and new skips.

**Why the wrong answers are wrong:**
- **"Ask it to check the code mentally"**: without running it, it's still guessing.
- **"The priciest model and max `effort`"**: more expensive, and still unverified.
- **"A human reviews every line before saving"**: doesn't scale.

**How to recognise it:** "the code doesn't work", "the agent guesses", "quality" → a feedback loop. It's the most common correct answer in this domain.

---

#### 2. Parallelism: worktrees and subagents

**Scenario:** three Claude Code sessions fix three bugs in the same repository and overwrite each other's changes.

**Correct answer:**
- **a separate git worktree / branch per session**: an isolated working directory, merged via PRs,

```bash
git worktree add ../bug-123 -b fix/bug-123
```

- **subagents** for side tasks **inside** one session (research, review), since they have their own context and return a summary,
- **the bottleneck is human review**: run as many sessions as you can review, and pick well-specified, verifiable tasks.

**Why the wrong answers are wrong:**
- **"Tell the sessions in the prompt which files to avoid"**: a request doesn't isolate state.
- **"One session with all the bugs"**: loses parallelism and clutters the context.
- **"12 sessions at once = 4× more PRs"**: review gets clogged.

**How to recognise it:** "sessions interfere" → worktrees. "A side task mid-work" → a subagent. "More sessions, less output" → review is the limit.

---

#### 3. Headless and scheduling

**Scenario:** a CI script is to run Claude every night to find outdated documentation and open a PR with fixes.

**Correct answer:**

```bash
claude -p "Find outdated docs vs code and open a PR with fixes" \
  --output-format json \
  --allowedTools "Read,Grep,Glob,Edit,Bash(git:*),Bash(gh pr create:*)" \
  --max-turns 30
```

- **`-p`**: non-interactive mode,
- **`--output-format json`** (or `stream-json`): output a script can parse,
- **`--allowedTools`**: only the tools needed,
- **`--max-turns`**: a turn and cost limit,
- **`--permission-mode`**: an explicit mode, because there's nobody to ask.

Plus: **a sandbox**, **short-lived credentials**, **the result as a PR or report** (never a push to `main`), **an owner** and **monitoring** of runs. When you build your own service, the **Agent SDK** gives the same harness as a library (hooks, permission callbacks, an event stream).

**Why the wrong answers are wrong:**
- **"`--dangerously-skip-permissions` + a long prompt of prohibitions"**: no control.
- **"Grepping the coloured terminal output"**: brittle.
- **"A cron on one developer's laptop"**: depends on one machine.

**How to recognise it:** "script", "CI", "nightly" → `-p` + JSON + `--allowedTools` + `--max-turns` + PR.

---

#### 4. GitHub Actions

**Scenario:** the team wants an `@claude` mention in an issue or PR to trigger Claude, which implements the change.

**Correct answer:**

```yaml
on:
  issue_comment:
    types: [created]
permissions:
  contents: write
  pull-requests: write
  issues: write
jobs:
  claude:
    if: contains(github.event.comment.body, '@claude')
    runs-on: ubuntu-latest
    steps:
      - uses: anthropics/claude-code-action@v1
        with:
          anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
```

- **the key in `secrets`**, never in the YAML file (even in a private repo),
- **minimal token `permissions`**: only what the workflow needs,
- **triggering on relevant events** (mention, label, paths), not every push,
- **a turn limit**, with model and `effort` matched to the workflow,
- **trusted authors**: in a public repo, comments from outsiders are a prompt-injection risk.

**Why the wrong answers are wrong:**
- **"`permissions: write-all` to avoid errors"**: excessive permissions.
- **"Run on every push to every branch"**: pointless cost.
- **"A self-hosted runner makes the model free"**: the runner doesn't change token cost.

**How to recognise it:** "key", "YAML" → secrets. "Permissions" → minimal. "Actions cost" → triggers + limits.

---

#### 5. Governing customizations

**Scenario:** a monorepo has 70 commands and 40 skills, many overlapping. The company also wants everyone to use only approved MCP servers.

**Correct answer:**
- **settings layers**: managed (company policy) > … > user / project / local. Managed can't be overridden, and **deny wins**,
- **project customizations in the repo** (`.claude/skills`, `.claude/agents`, `.claude/commands`, hooks), reviewed through PRs, with owners (e.g. **CODEOWNERS on `.claude/`**),
- **managed settings**: an allowlist of MCP servers and approved plugin marketplaces,
- **avoiding sprawl**: consolidating overlapping skills, owners, removing unused ones, precise descriptions.

**Why the wrong answers are wrong:**
- **"A wiki page listing approved servers"**: no enforcement.
- **"Block `.claude/` entirely"**: you lose the value.
- **"Add 30 new commands for the missing cases"**: deepens the chaos.

**How to recognise it:** "the whole company", "approved only" → managed settings. "Skill mess" → consolidation + owners.

---

### High probability

#### 6. AI in PR review

**Scenario:** Claude's reviews have 30 comments each, mostly about style, and developers ignore them.

**Correct answer:** review guidelines: skip style the linter enforces, report **few but important, ranked findings with file and line**. An independent session (fresh context) reviews better than the author. Agent PRs pass the same gates (CI, required review), and **an agent never approves its own PR**. Automated Code Review is an extra reviewer, not a replacement for human approval.

**Trap:** an agent merging its own PRs "when CI is green".

#### 7. Steering long sessions

**Scenario:** a session open for three days is slow, costly and refers to outdated decisions.

**Correct answer:**
- **Esc** early when the direction is wrong,
- **`/rewind`** (or double Esc) to the checkpoint before the bad edits,
- **`plan` mode** before big changes,
- **`/clear`** between unrelated tasks,
- **`/compact`** with an instruction on what to keep, in a long task,
- durable knowledge in **CLAUDE.md**, not in chat history.

**Trap:** `git reset --hard` when `/rewind` would do (it wipes other uncommitted changes).

#### 8. Choosing recurring tasks

**Scenario:** a nightly agent posts a Slack message every night, even when nothing changed. The channel is muted.

**Correct answer:** a good recurring task is **idempotent** (a rerun updates the existing PR on a fixed branch instead of creating a duplicate), has **a clear output** (PR, issue, report) and **bounded scope**, **notifies only when action is needed**, and has an owner and monitoring. Schedule it in the cloud (CI cron, cloud tasks, Managed Agents), not on a laptop.

**Trap:** a notification on every run, duplicate PRs after a retry.

---

### Common traps

- Two sessions editing the same working directory.
- An agent that "passes" tests by weakening them.
- An API key written into the workflow YAML file.
- A workflow with `write-all` permissions "so it works".
- An agent that merges its own PRs.
- One session dragged on for days with an ever larger, cluttered context.
- Every team adding its own skills and commands with no review and no owner.
- A scheduled task that sends a notification on every run, even when nothing happened.
