## 🎯 Module 2 — key exam topics

**Related domains:** Agents and Workflows (14.7%) · Prompt and Context Engineering (11.0%) · Tool Implementation (4.4%) · Claude API Mechanics (6.8%: tools, streaming, vision, batch).

Module 2 covers roughly **30% of the exam** in total.

### Very high probability

1. **Workflow or agent.** An agent makes sense when the task is open-ended and valuable, Claude can do it, and errors are recoverable. Otherwise a single call or a workflow is better (chaining, routing, parallelisation, orchestrator-workers, evaluator-optimizer).
2. **Subagents and hierarchies.** A manager/supervisor delegates work, and a subagent has a clean context (context isolation) and returns a summary. Delegation needs a clear objective, boundaries and an output format.
3. **The tool loop.** `tool_use`, then a `tool_result` with the matching `tool_use_id`. All results go in one `user` message, with results first in the content. Report failures with `is_error: true`.
4. **Writing tool descriptions.** What the tool does, when to use it, when not to, what the parameters mean. Few, well-scoped, namespaced tools. Concise results with pagination.
5. **Context management.** Prevent context drift and bloat: tool-output pruning (context editing), compaction, isolation via subagents, just-in-time retrieval.
6. **Prompt engineering.** Instruction clarity, few-shot examples (consistent with instructions), what goes in the system prompt vs the user turn, output constraints, iterative refinement, **input sanitisation** (XML tags around data).

### High probability

7. **Client vs server tools.** Web search, web fetch and code execution run at Anthropic. `pause_turn`. Web fetch only fetches URLs already in the conversation.
8. **Approval patterns.** A human approves irreversible actions, and the approval is enforced in code.
9. **Agent memory.** An external store plus progress notes. Memory content is data, not instructions. Memory is isolated per tenant.
10. **Thinking blocks in the loop** are passed back unchanged.
11. **Output handling.** Structured outputs, validation, defensive parsing, rejecting `max_tokens` truncation.
12. **Multimodal and batch.** Labels for multiple images, PDF limits, the Files API (`file_id`), batch results joined on `custom_id`.

### Common traps

- Splitting parallel tool results across several messages.
- Forced `tool_choice` (`any`/`tool`) is rejected on the newest models. Use `auto` with a good description, or structured outputs, instead.
- With compaction, append the full `response.content`, not just the text.
- An over-rigid prompt with hundreds of rules. Principles plus a few canonical examples work better.
- Agentic frameworks (Strands, LangGraph, PydanticAI) are in the blueprint. Know that they are abstraction layers for building agents and workflows.
