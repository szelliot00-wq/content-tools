# They're Lying to You About AI Agents (Here's What Claude ACTUALLY Said)

Video ID: `bE-s1DQzh1E`

## Summary
This video responds to a wave of misleading content claiming Anthropic told developers to stop building agents entirely. The creator argues that the actual Anthropic talk — "Don't Build Agents, Build Skills Instead" — advocates stopping the practice of rebuilding a new custom agent for every job, not abandoning agents altogether. The video clarifies the distinction between general agents, skills, and sub-agents, and provides a decision framework for when each approach is appropriate. It is most relevant to developers and product managers actively building with Claude Code or designing AI-powered workflows.

## Key insights
- The Anthropic talk being cited is approximately one year old, making most commentary on it outdated in the context of Claude Code's rapid development.
- The actual talk argues that Claude's underlying model is now "more universal than we thought" — it can handle more tasks without custom role context, so the fix is generalized agents with pluggable skills and MCP, not dedicated per-domain agents.
- The chip/OS/apps analogy: the model is the chip, the agent is the operating system, and skills are the apps that run on top.
- Claude Code ships with three built-in sub-agents already: **Explorer** (read-only, keeps search results out of main context), **Plan** (gathers context before execution without acting), and **General Purpose** (for complex multi-step tasks requiring both exploration and changes).
- Anthropic's `/research` feature is a live multi-agent system: a lead agent plans the job, then dispatches parallel sub-agents each searching different sources in their own context windows.
- In a test case (finding all board members of IT companies in the S&P 500), a single agent failed due to slow sequential searches, while the multi-agent version succeeded by splitting and parallelizing the work.
- Early versions of the research feature over-spun — reportedly launching 50 sub-agents for simple questions — highlighting that multi-agent systems need cost discipline.
- Token cost reality: agents use ~4x the tokens of a normal chat; multi-agent systems use ~15x. Only use a team of agents when the job justifies that cost.
- Sub-agents are distinct from skills: a skill teaches Claude *how* to do a job within the main session; a sub-agent is a *separate worker* with its own context window that returns only a summary to the main session.
- Skills and sub-agents are not mutually exclusive — you can load a skill into a sub-agent via the `skills` field, or use `context: fork` inside a skill to run it in its own clean context.
- The creator's framing from May: "skills are basically sub-agents without a role — both are just ways of managing context."
- For external-facing products (e.g., a customer support bot inside your own product), a dedicated standalone agent still makes sense — that's the use case Anthropic's Agent SDK is built for.

## Use cases
- **You're doing heavy parallel research** (e.g., scraping many sources simultaneously) → use sub-agents to parallelize and avoid context overflow.
- **A task would flood your main session** with logs, search results, large files, or reference material you won't need again → offload to a sub-agent.
- **A step needs different tool permissions or a cheaper model** (e.g., a read-only research worker on Haiku) → use a sub-agent with scoped tools and a cost-optimized model.
- **Steps are tightly interdependent** (plan → build → test), require back-and-forth with the user, or share lots of context → stay in the main session with a skill.
- **Quick one-off changes** → keep in the main agent, no sub-agent overhead needed.
- **Building a customer-facing product** (support bot, in-product assistant) → build a dedicated agent using Anthropic's Agent SDK.
- **Content generation pipelines** (e.g., Instagram carousel) → orchestrator skill handles content creation; sub-agent handles image generation (which loads heavy style references and runs scripts the main session doesn't need).

## Patterns & frameworks

**Chip / OS / Apps mental model**
The model = chip (raw capability), agent = operating system (the runtime layer), skills = apps (domain-specific expertise loaded on demand). Separates concerns cleanly and explains why you don't need a new "OS" per domain.

**General agent vs. sub-agent distinction**
- *General agent*: one agent that handles almost any job, with skills and MCP plugged in. The architecture the Anthropic talk advocates.
- *Sub-agent*: a worker dispatched by the general agent to complete one piece of a job in isolation, returning only its result. Used for parallelism, context hygiene, and cost/permission scoping.

**Three-question sub-agent decision framework**
Ask these in order; if any answer is yes, use a sub-agent:
1. Will it flood my main session with output I won't reference again (logs, search results, large files)?
2. Does it need different tools, different permissions, or a cheaper model?
3. Can the work be split into pieces that run in parallel?
If all three are no → keep it in the main session (and consider a skill for added context).

**Orchestrator + sub-agent pattern**
An orchestrator skill acts as a general agent with task-specific context. It handles the core job and delegates computationally heavy or context-polluting steps to a sub-agent. The main session only receives the sub-agent's output summary, not the intermediate noise. Implementable two ways in Claude Code: load a skill into the sub-agent via its `skills` field, or set `context: fork` inside the skill itself.