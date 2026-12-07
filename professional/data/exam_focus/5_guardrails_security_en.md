## 🎯 Module 5 — key exam topics

**Exam domain:** Runtime Guardrails and Production Security. The official weight is not known. The course is long (79 min), so expect a fair number of questions. Probabilities are an estimate.

### Very high probability

1. **Hook vs instruction.** If a rule *must* be enforced (no writes to `.env`, no `git push` to `main`), the right answer is a `PreToolUse` hook (exit code 2 or `permissionDecision: deny`) or a deny rule. An entry in CLAUDE.md isn't enough.
2. **Choosing the hook event:**
   - formatting after an edit → `PostToolUse`,
   - blocking or approving before an action → `PreToolUse`,
   - validating a prompt → `UserPromptSubmit`,
   - "don't finish until tests pass" → `Stop`.
3. **Permission modes and rules.** `plan` = read-only, `acceptEdits` = edits without asking, `bypassPermissions` = only in isolation. Deny > ask > allow. Managed settings take precedence and can disable bypass.
4. **Prompt injection via MCP, connectors and shared channels.** Tool results and connector content are untrusted data. Defense: least privilege, `ask` for writes, a server allowlist, hooks.
5. **Unsupervised runs.** Sandbox or container, restricted tools, limits, short-lived credentials, verification through tests and PR review, an audit trail.

### High probability

6. **Connectors:** they inherit the user's permissions, the admin controls availability, read-only scopes, confirmation for writes.
7. **Multiplayer and Claude Tag:** shared visibility of replies, many senders of instructions, the agent's own least-privilege identity, channel scope, auditing.
8. **Security of the hooks and plugins themselves:** they run with the user's permissions, so they must be reviewed. An admin can allow only managed hooks.

### Common traps

- "Add to CLAUDE.md that it must never delete files" as the only control.
- `bypassPermissions` on a laptop with production access.
- An MCP token with full admin permissions "for convenience".
- An agent in a Slack channel running with the CTO's credentials.
- Treating the agent's summary as proof that the tests passed.
- An allow rule overriding a deny (in reality, deny always wins).
