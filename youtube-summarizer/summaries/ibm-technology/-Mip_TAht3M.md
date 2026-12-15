# BMAD vs. GSD: Which Is Better for Agentic Coding?

Video ID: `-Mip_TAht3M`

## Summary
The video compares two agentic coding methodologies — BMAD (Breakthrough Method for Agile AI-Driven Development) and GSD (Get Ship Done) — examining how each addresses the core challenges of large-scale AI-driven development: context loss, plan drift, and execution reliability. BMAD emphasizes upfront planning through specialized role-based agents that produce detailed specs before any code is written, while GSD focuses on controlling context during execution by delegating bounded tasks to fresh sub-agents. The video concludes that neither is universally better — the right choice depends on the complexity and ambiguity of the work.

## Key insights
- **Context degradation is the central problem**: As a coding session grows, requirements and decisions compete with accumulated noise in the context window, causing models to silently drift from the original intent.
- **Spec-driven development is the shared foundation**: Both BMAD and GSD use structured specs as a "single source of truth" to externalize context rather than relying on a model to remember everything.
- **BMAD front-loads coordination**: It uses specialized role-based agents (PM, architect, engineer, etc.) to make all major decisions before execution begins, reducing what agents need to rediscover mid-build.
- **GSD manages execution-time context**: Rather than one growing conversation, it breaks work into bounded tasks and spawns fresh-context sub-agents, so each agent only reasons over what it immediately needs.
- **Framework overhead is a real cost**: For small, well-understood tasks, neither framework is appropriate — the structure adds overhead that isn't justified when a simple in-context edit will do.
- **Choosing the right tool**: Use BMAD when the problem is ambiguous and demands upfront coordination; use GSD when the direction is clear and the challenge is staying focused through a long execution.
- **A broader signal**: The emergence of these methodologies reflects that agentic coding is shifting from one-shot generation to sustained, multi-step work — making *how* you structure that work an engineering decision in itself.