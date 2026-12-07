# Moduł 5: Accelerators & IP Contribution

Lekcje: 5.1 Introduction · 5.2 Packaging for Reuse · 5.3 Contributing Back · 5.4 Requirements & Lifecycle · 5.5 Systems Lifecycle for Claude Applications · 5.6 Deployment & Versioning · 5.7 Comparing Platforms · 5.8 Trust Boundaries · 5.9 Cumulative Task

## 5.1 Introduction

Goal: package a working build so that it survives reuse, review and deployment beyond the engagement that created it — turning one-off project work into accelerators (reusable assets).

## 5.2 Packaging for Reuse

- Separate the reusable core from client-specific configuration (prompts, tool configs, credentials, data sources as parameters/config files, not hardcoded).
- Package as: Skills (SKILL.md + scripts), Claude Code plugins (commands, subagents, hooks, MCP servers), MCP servers (reusable integrations), SDK libraries/templates, agent configs (version-controlled Managed Agents definitions synced with `ant apply`).
- Ship with documentation (README, setup, assumptions, limitations), an eval suite proving it works, example inputs, and clear configuration.
- Remove client data, secrets and confidential details before reuse.

## 5.3 Contributing Back

- Contribute generalized assets to the internal/partner library or open-source (e.g. MCP servers, skills) with clear ownership, licensing and IP clearance (confirm the client contract allows it).
- Include tests/evals, documentation and a maintenance owner; follow review processes; sanitize anything client-specific.

## 5.4 Requirements & Lifecycle

- Gather requirements as measurable success criteria (accuracy, latency, cost, safety), constraints (data residency, compliance, budgets), and users/stakeholders.
- Decide whether an LLM is the right tool, which tier (single call, workflow, agent), and what human oversight is needed.
- Lifecycle: discovery → prototype → eval-driven iteration → pilot → production → monitoring → iteration/deprecation.

## 5.5 Systems Lifecycle for Claude Applications

- Prompts, tool definitions, model IDs and eval sets are versioned artifacts, just like code.
- Monitor in production (quality sampling, drift, cost, latency, refusals, errors), feed real failures back into the eval set.
- Plan for model upgrades: models get deprecated and retired; migrating to a new model requires re-running evals, re-tuning effort and cleaning prompts written for older models.

## 5.6 Deployment & Versioning

- Pin exact model IDs in config; change models deliberately behind evals.
- Version prompts and agent configurations (git, Managed Agents agent versions; sessions pin to a version).
- Deploy with staged rollout (canary, A/B, shadow traffic), feature flags and fast rollback.
- Separate environments (dev/staging/prod) with separate API keys/workspaces and spend limits.
- Track API version (`anthropic-version`) and SDK upgrades; read migration notes for breaking changes.

## 5.7 Comparing Platforms

- **Claude API (Anthropic direct):** newest features first (betas, Managed Agents, Files API, server tools).
- **Amazon Bedrock / Google Vertex AI / Microsoft Foundry:** run inside existing cloud contracts, IAM, billing, data residency and compliance; feature availability and model ID formats differ; dedicated SDK clients.
- **Claude Code / Agent SDK / Managed Agents:** Claude Code for developer workflows; Agent SDK to embed the Claude Code harness in your app (you host); Managed Agents where Anthropic hosts the loop and sandbox.
- Choose by: required features, compliance/data residency, existing cloud relationship, latency/region, cost, operational burden.

## 5.8 Trust Boundaries

- Identify where data crosses trust boundaries: user ↔ app, app ↔ Claude API, app/agent ↔ tools/MCP servers, agent ↔ external content (web, email, documents).
- Everything crossing into the model from untrusted sources is data, not instructions (prompt injection risk); everything the model outputs is untrusted until validated before it reaches systems with side effects.
- Enforce least privilege per boundary (scoped tokens, tool-level permissions, sandboxes, network allowlists), authenticate MCP servers, and require human approval for irreversible actions.

## 5.9 Cumulative Task

Take a delivered client build → strip client-specific data and secrets → parameterize configuration → package as skill/plugin/MCP server → add docs and eval suite → define versioning and deployment process → document trust boundaries and security assumptions → submit for review/contribution with IP clearance.
