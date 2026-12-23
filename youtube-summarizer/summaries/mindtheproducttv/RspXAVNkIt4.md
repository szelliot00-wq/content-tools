# AI Product Building at Scale: The New Hybrid | ProductTank Vienna

Video ID: `RspXAVNkIt4`

## Summary
This ProductTank Vienna panel features Lisa (Head of Product at Refurbed) and Marcus Hafelner (Senior Manager for Product Building at Camunda) discussing how their organizations restructured product teams around AI-native "product builder" roles. The core argument is that AI has made the prototype phase so fast that the bottleneck has shifted to discovery quality and production guardrails, not delivery speed. Both companies introduced hybrid roles merging PM, design, and engineering skills to reduce handoffs and increase per-person impact. The talk is most relevant to product leaders, PMs, and designers in mid-to-large organizations considering how to restructure teams and processes around AI tooling.

## Key insights
- **Only 11% of agentic AI use cases reach production**, and only 10% of tested ideas move their target metric — meaning 90% of experiments fail to show impact, making discovery quality the most leveraged investment.
- **Refurbed introduced two new roles**: the Hybrid PM (combining PM + UX design, with tech skills next) and the Principal Product Designer (owning consistency across a larger journey via an AI-ready design system, replacing per-squad designers).
- **Camunda restructured ~650 people** into a "product builder" org of ~50 people, merging engineers, PMs, and designers who lean toward customer proximity. Only 3 "outcome PMs" remain in a separate product strategy function.
- **The prototype phase is the biggest time-saver**: Refurbed reduced idea-to-prototype time to 15 minutes; Camunda saw the fastest acceleration there too, but the speedup created a downstream bottleneck in code review by technical builders.
- **Refurbed's live experiment pilot** (PM creates a GitLab ticket → AI builds it in Cursor/Claude → automated tests → engineer review → deploy as A/B test) reduced lead time for small experiments from 5 days to under 1 hour. Full rollout planned for early 2027.
- **Discovery risks being deprioritized**: when prototyping becomes easy, teams naturally do more of it and let discovery slip. Refurbed's hybrid PMs initially stopped doing discovery because prototyping consumed all their time — they had to re-invest in automating discovery setup and summaries.
- **Refurbed runs continuous discovery at scale**: 5 unmoderated tests/week on a key category + 5 on a new category (automated via Listener), 1–2 unmoderated tests per PM per week, 7–10 live A/B experiments per squad per week, and a target of 1 moderated interview per PM per week.
- **Camunda is moving toward risk-tiered automated code review** (inspired by Anthropic's model of 0/1/2 reviewers based on risk). They start with the lowest-risk "experience" subdomain, pilot there, and expand. Core engineering remains fully human-reviewed given regulated-industry customers (9 of top 10 US banks).
- **Context is the most durable investment**: tools change rapidly (Claude Design emerged as dominant "three months ago"), but a well-structured knowledge base (Refurbed uses Notion; Camunda uses GitHub repos) can be plugged into any future tool.
- **Camunda is replacing Figma with Claude Design entirely** and planning to eliminate Productboard, consolidating all product intelligence into a GitHub repository fed by agents that triage Salesforce, Gainsight, Clue, sales calls, and customer success conversations.
- **SaaS tools are not dying but changing access patterns**: systems of record (Salesforce, etc.) persist, but UI access is replaced by MCP connections and agent queries. Sensitive customer data should not be fed to agents — it stays in the system of record.
- **The attention problem**: as everyone can build more, the new scarcity is knowing where to direct attention — what to review, what is worth building, what to prioritize.
- **Camunda's "dark factory" concept**: rather than individual teams building individual features, the goal is building the system that builds software — investing in production line engineering, repository invariants, and automated guardrails so more people can safely contribute.
- **Human collaboration still matters**: just because an agent can discuss a problem doesn't mean you should only talk to agents. PM+designer pairing, rubber-ducking, and design critiques were explicitly re-introduced as new forums (product swarms, design critique sessions) after they disappeared when hybrid roles launched.
- **Agent hours vs. human hours**: Hafelner frames the future as agents doing a multiplying factor of human work hours (20 → 40 → 80 → 160 hours per human), meaning organizations can grow output dramatically without proportional headcount increases.
- **Hiring for builders**: Camunda explicitly avoids the "solopreneur" type — collaboration and coordination remain essential. Key criteria: willingness to work in brownfield systems, ability to review AI-generated PRs at a system level (not line-by-line), and demonstrated habits of talking to customers.

## Use cases
- **Product teams restructuring around AI**: organizations deciding whether and how to merge PM, design, and engineering roles into "product builder" hybrid roles.
- **Discovery process design**: teams wanting to run more experiments without increasing headcount, especially using automated unmoderated testing and AI-powered summaries.
- **Regulated-industry product development**: teams at banks, healthcare, or finance companies navigating how to accelerate AI-assisted shipping while maintaining compliance (ISO 27001, infosec reviews, QA gates).
- **Prototyping workflow setup**: PMs or designers wanting to go from hypothesis to coded prototype in minutes using tools like Lovable, Claude Code, or Claude Design with a connected design system.
- **Code review and guardrail design**: engineering leads figuring out how to triage AI-generated PRs by risk level rather than reviewing every line.
- **Product intelligence consolidation**: product orgs that want to unify insights from CRM, customer success, sales calls, and user research into a single searchable repository.
- **PM career development**: individual PMs deciding which adjacent skills (UX, engineering) to build and how to frame AI practice in job applications.
- **Hiring for AI-native product roles**: recruiters and hiring managers defining what a hybrid PM or product builder looks like in practice.

## Patterns & frameworks

**The Hybrid PM Role**
A combined PM + UX designer role (expandable to include tech skills) where one person owns the full discovery-to-prototype loop. Eliminates the handoff between PM and designer, reduces spec-writing overhead, and enables rapid iteration on prototypes. Requires new forums (product swarms, design critiques) to replace the lost second brain.

**The Principal Product Designer**
One senior designer owning a broader journey rather than one designer per squad. Maintains consistency and a high-quality, AI-ready design system that feeds into AI prototyping tools — preventing the "AI-generated look" by ensuring prompts pull from real components.

**Plan → Prototype → Productize → Validate (Camunda's product development loop)**
A simplified 4-step process replacing the classical PM document → Figma → PRD → engineer build loop. Speed gain is concentrated in the Prototype step; the bottleneck shifts to Productize (review and production hardening).

**Continuous Discovery + AI Summaries (Refurbed)**
Automated weekly unmoderated tests on the live website via Listener, summarized by a UX-researcher-authored AI skill, delivered pre-processed to PMs so they consume insights rather than raw data. Keeps discovery running in the background without consuming PM time for setup.

**The RICE Framework (Refurbed's prioritization)**
Reach, Impact, Confidence, Effort — scored per initiative. Confidence is the discovery-driven variable (own idea = low; market research + user testing = higher). Initiatives are ranked by score and re-scored as discovery progresses.

**Risk-Tiered Code Review (Camunda, inspired by Anthropic)**
PRs are classified by risk level; low-risk changes in the "experience" subdomain can be auto-merged or need minimal review, while core engineering changes require full human review. The evaluation metric is revert rate — how often auto-approved changes are later undone.

**Shifting Guardrails Left**
Rather than catching bad AI-generated code at the merge gate, detect cross-team dependencies and system-level issues earlier in the build process (before the PR is even created). Agents review changes in the context of other teams' components and surface conflicts proactively.

**The Dark Factory**
A mental model for the builder org's goal: rather than building individual features, build the system that builds software — invest in production line engineering, repository invariants, and automated guardrails so the system improves continuously regardless of individual contributions.

**Context as Infrastructure**
Treat your knowledge base (Notion, GitHub repos, etc.) as the most durable investment, not the AI tools themselves. Tools change every few months; well-structured, AI-readable context can be plugged into any future tool. Sensitive data stays in systems of record and is accessed via MCP connections rather than bulk-fed to agents.

**Two-Level Discovery (Camunda)**
"Product-moving discovery" (6–12 month horizon, owned by builders): specific feature validation for the current product area. "Market-moving discovery" (2–3 year horizon, owned by outcome PMs): where the industry is going, platform bets, adoption patterns. Both levels are needed and feed each other.