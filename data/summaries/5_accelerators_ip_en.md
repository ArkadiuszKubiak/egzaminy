## Module 5: Accelerators & IP Contribution — summary with explanations

Goal of the module: package a working build so that it survives reuse, review and deployment beyond the engagement that created it — turning one-off work into **accelerators** (reusable assets).

### 5.2 Packaging for Reuse

- **Separate the core from client configuration:** prompts, tool configuration, credentials and data sources as parameters/config files, not hardcoded.
  *Why:* only then can the same asset be deployed for the next client without a rewrite.
- **Packaging forms:** Skills (SKILL.md + scripts), Claude Code plugins (commands, subagents, hooks, MCP servers), MCP servers (reusable integrations), SDK libraries/templates, agent configs in the repo (e.g. Managed Agents definitions synced via `ant apply`).
- **Include:** documentation (README, setup, assumptions, limitations), an **eval suite** proving it works, example inputs, clear configuration.
- **Remove** client data, secrets and confidential information before reuse.

### 5.3 Contributing Back

- Generalised assets go to the internal/partner library or open source (e.g. MCP servers, skills) — with clear **ownership, licensing and IP clearance** (does the client contract allow it?).
- Required: tests/evals, documentation, a **maintenance owner**, a review process, and removal of client-specific elements.

### 5.4 Requirements & Lifecycle

- Requirements as **measurable success criteria** (accuracy, latency, cost, safety), **constraints** (data residency, compliance, budget) and stakeholders.
- Decide whether an LLM is the right tool, which tier (call, workflow, agent) and what human oversight is needed.
- Lifecycle: discovery → prototype → eval-driven iteration → pilot → production → monitoring → iteration/retirement.

### 5.5 Systems Lifecycle for Claude Applications

- **Prompts, tool definitions, model IDs and eval sets are versioned artefacts** — like code.
- Production monitoring: quality sampling, drift, cost, latency, refusals, errors; real failures feed back into the eval set.
- **Plan for model upgrades:** models are deprecated and retired; migrating requires re-running evals, re-tuning `effort` and cleaning prompts written for older models.

### 5.6 Deployment & Versioning

- **Pin exact model IDs** in config; change them deliberately, after evals.
- Version prompts and agent configurations (git; agent versions in Managed Agents — sessions pin to a version).
- Roll out in stages: canary, A/B, shadow traffic, feature flags, **fast rollback**.
- Separate environments (dev/staging/prod) with separate keys/workspaces and spend limits.
- Track the API version (`anthropic-version`) and SDK upgrades; read migration notes.

### 5.7 Comparing Platforms

- **Claude API (direct):** newest features first (betas, Managed Agents, Files API, server tools).
- **Amazon Bedrock / Google Vertex AI / Microsoft Foundry:** within existing cloud agreements, IAM, billing, data residency and compliance; feature availability and model ID formats differ; dedicated SDK clients.
- **Claude Code / Agent SDK / Managed Agents:** Claude Code for developer work; the Agent SDK embeds the Claude Code harness in your app (you host it); Managed Agents — Anthropic hosts the loop and sandbox.
- **Selection criteria:** required features, compliance/residency, existing cloud relationship, latency/region, cost, operational burden.

### 5.8 Trust Boundaries

- Identify where data crosses boundaries: user ↔ app, app ↔ Claude API, agent ↔ tools/MCP servers, agent ↔ external content (web, email, documents).
- **Anything entering the model from untrusted sources is data, not instructions** (prompt-injection risk); **anything the model outputs is untrusted until validated** before it reaches systems with side effects.
- Least privilege at every boundary: narrowly scoped tokens, per-tool permissions, sandboxes, network allowlists; authenticate MCP servers; human approval for irreversible actions.

### 5.9 Cumulative Task

Delivered build → strip client data and secrets → parameterise configuration → package as skill/plugin/MCP server → documentation and eval suite → versioning and deployment process → document trust boundaries and security assumptions → submit for review/contribution with IP clearance.

### Key takeaways

1. Reusable core separated from client configuration.
2. Accelerator = code + docs + evals + examples, with no client data or secrets.
3. Contribution requires IP clearance, a licence and a maintenance owner.
4. Version prompts, tools, model IDs and evals like code.
5. Pin model IDs; a model migration means re-running evals.
6. Staged rollouts with fast rollback; separate environments.
7. Platform choice: features vs compliance/cloud agreements vs operational burden.
8. Trust boundaries: external input = data; model output = untrusted until validated.
