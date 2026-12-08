# DevSecOps for AI Coding Agents: Why Scanning Isn’t Enough

Video ID: `ueLPr_YjAnY`

## Summary
The video argues that as AI coding agents evolve from simple code generators into autonomous actors that modify files, run commands, and manage dependencies, traditional code scanning is insufficient. The presenter frames DevSecOps — integrating security across the entire software lifecycle — as the right framework to govern AI-driven development pipelines. The core thesis is that security must precede action (not just analyze output), and humans must retain final authority over key decisions.

## Key insights
- **Scanning answers the wrong question.** Scanning asks "is the code secure?" but agentic AI demands a prior question: "should this change be allowed to happen at all?" Governance must come before action, not after output.
- **DevSecOps ≠ Shift Left.** Shift left is about *when* security happens (earlier). DevSecOps is about *how* changes are governed across the entire lifecycle — control, validation, traceability, review, and deployment.
- **The attack surface is now much larger.** Traditional security focused on source code. AI agents interact with files, docs, tools, commands, dependencies, tests, and CI/CD pipelines — both *what they create* and *what they're permitted to do* must be governed.
- **Context that scanning misses.** Many security issues depend on cross-file relationships, business logic, architectural decisions, and how multiple changes interact — none of which pattern-matching scanners can reliably catch alone.
- **More autonomy requires more human authority, not less.** AI can analyze, surface findings, prioritize risks, and recommend next steps, but humans must retain approval and merge authority. The goal is *trusted* software delivery at scale, not fully autonomous development.
- **DevSecOps for AI is a feedback loop, not a pipeline.** Findings feed back into development; code is updated, tests rerun, validation repeated — continuously — until all requirements are satisfied.
- **The real objective is trust, not speed.** Done right, DevSecOps keeps security pace with AI acceleration rather than becoming a bottleneck, enabling the "eager AI intern" to operate safely within defined boundaries.