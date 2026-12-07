## 🎯 Module 5 — key exam topics

**Related domains:** Applications and Integration (33.1%: Understanding Requirements 3.4%, Systems Life Cycle 2.8%, Configuration Management 4.1%, Software Engineering Foundations 7.4%, Claude Application Design 8.6%) · Agent Construction (5.3%: deployment models) · Guardrails and Safe Deployment (2.3%).

Module 5 covers roughly **15–20% of the exam** in total, because it maps most closely to the largest domain.

### Very high probability

1. **Requirements.** Functional and infrastructure requirements are derived from business requirements and architecture. They must be measurable (accuracy, p90, cost). Constraints include data residency, compliance and budget. You also need to judge whether an LLM is the right tool at all.
2. **Systems life cycle and SDLC.** Discovery, prototype, eval-driven iteration, pilot, production, monitoring, retirement. Version control, code review, refactoring.
3. **Configuration management.** **Model version pinning** (changes only after evals), **prompt versioning**, plugin dependencies, layered config with validation.
4. **Breaking changes across model releases.** Migration means evals, re-tuning `effort`, cleaning prompts, a staged rollout and rollback.
5. **Agent deployment models.** Self-hosted (Agent SDK, Tool Runner, your own loop) or Anthropic-hosted (Managed Agents). The choice depends on requirements such as ZDR and operational burden.

### High probability

6. **Third-party platforms.** Bedrock, Vertex AI and Foundry work within existing cloud agreements. Feature availability, clients and model IDs differ.
7. **Deployment.** Canary, A/B, shadow traffic, feature flags, fast rollback, separate environments and keys.
8. **Trust boundaries.** External input is data. Model output is untrusted until it is validated. Least privilege applies at every boundary.
9. **Packaging and reuse.** Skill, plugin, MCP server. Semantic versioning (an output-schema change is a major version). Evals in CI.
10. **IP and licensing.** Contract clearance, dependency licences, secrets in git history (rotate the key, publish clean history).

### Common traps

- Releasing an output-schema field change as a "patch".
- Removing a secret only from the latest commit.
- "Internal content" doesn't mean "trusted" if many users can edit it.
- Regulated decisions (e.g. credit) are made by a human, with the model assisting.
