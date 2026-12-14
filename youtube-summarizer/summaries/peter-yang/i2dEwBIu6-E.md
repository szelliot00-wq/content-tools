# Linear CEO on Why Software Factories Miss the Point | Karri Saarinen

Video ID: `i2dEwBIu6-E`

## Summary
Karri Saarinen, co-founder and CEO of Linear, argues against the "software factory" hype and the idea of fully autonomous AI-driven product development. Speaking at Linear's first conference (Orbit), he frames the better model as a "foundry" — a mix of automated pipelines and human craft — where AI handles repetitive, well-defined tasks while humans retain editorial direction over the product. The conversation covers Linear's new Workbench product, the death of heavy issue-tracking processes, and why human attention (not code) is now the scarce resource. It is most relevant to product managers, engineering leaders, and founders navigating how to actually integrate AI into software development without losing coherence.

## Key insights
- **"Software factory" is a misleading metaphor.** Factories imply conveyor belts producing identical outputs; software almost never builds the same thing twice, which is why the term misrepresents how development works.
- **Automation works best on well-defined, recurring tasks.** Linear runs a bug-fixing automation and a feature-flag cleanup automation (scans codebase, checks Datadog to confirm disuse, opens a PR, notifies the owner). These are the right targets — not new feature development.
- **New features should not ship without a human in the loop.** Products are more than collections of features; they require editorial direction, curation, and coherent design. AI left unchecked will just keep adding features, which bloats products over time.
- **Additive changes feel low-risk; that's the trap.** It's easy and fun to add features because the responsibility (complexity debt, confused users) arrives later. Changing or removing existing features carries immediate, visible risk — impacting up to 100% of users if it's core navigation.
- **Human attention is now the scarce resource, not code.** Code is cheap; keeping track of what agents are doing is cognitively expensive. People run many agents, then feel confused at the end of the day about what was actually accomplished.
- **Organizations are being "DDoSed internally."** At the pace AI enables, leadership can no longer steer work reactively after the fact — by the time they respond, work is already done or going in the wrong direction. Leaders must shift emphasis to setting values, direction, and guidance upfront.
- **The "foundry" model: machinery + human craftsmanship.** Like glassblowing foundries that use both industrial equipment and hand-blowing for complex designs, software companies should have automated pipelines for some work while humans directly shape other work — not automate everything.
- **Issue tracking in its traditional form is dead.** Heavy processes (e.g., 40-field forms, 40-state bug workflows) made sense when work moved slowly. Now a bug can be fixed in 5 minutes — running it through weeks of process states is absurd.
- **Tracking and doing the work should be unified, not separate.** Linear's Workbench combines context, work, and tracking in one place. Issues and project updates auto-generate from actual work rather than requiring separate manual entry upstream.
- **Context must be delivered at the right moment, not stored in a vague database.** "Context layer" as a concept is too generic. Linear's approach: surface contextually relevant information automatically based on what you're currently doing (planning, coding, reviewing).
- **Linear's code review agent goes beyond the code.** It can flag that a colleague already worked on the same area and reverted it, or that a change will derail another team's project — giving humans the awareness to decide whether to proceed or coordinate.
- **Agents can pollute shared tools if not given structure.** Without instructions, agents create nonsensical issues in Linear. Karri's fix: instruct agents to write short, human-readable descriptions and append verbose agent-specific notes in a hidden collapsible section.
- **Linear is intentionally opinionated to create shared language.** Flexible tools start fun but accumulate mess as teams invent their own structures. Linear's defined entity types (projects, issues) give everyone in a company a common vocabulary.
- **The mental cost of building your own tooling is underestimated.** Every custom tool you build now competes for your mental energy with the thing you're actually supposed to be building. For most businesses, buying and forgetting a tool is better than owning the maintenance burden.
- **Sprints in Silicon Valley were often about team protection, not planning rigor.** They gave teams a defensible answer when leadership asked "why isn't this done?" — a coordination tool, not a productivity one.

## Use cases
- **Engineering leaders at fast-growing companies** who are losing visibility into what teams are actually shipping and need a framework for staying informed without micromanaging.
- **Product managers** evaluating whether to automate new feature development with AI agents (the answer here: don't, without a human in the loop).
- **Founders deciding what to build vs. buy** — especially relevant to teams tempted to rebuild internal tooling because AI makes it cheap.
- **Platform/DevOps teams** looking for the right starting point for AI automation: target repetitive maintenance (dead feature flags, recurring bug types) before creative work.
- **CTOs or VPs of Engineering** rethinking sprint planning and issue-tracking overhead in an era where tasks complete in minutes, not weeks.
- **Anyone using project management tools with AI agents** who needs a strategy for keeping issues human-readable while still letting agents do verbose work.
- **Product teams managing long-lived products** worried about complexity creep and feature bloat as AI makes additions trivially easy.

## Patterns & frameworks

**The Foundry Model**
A replacement mental model for "software factory." A foundry combines industrial machinery (automated pipelines for repeatable work) with skilled human craftspeople (for complex, unique, or high-judgment work). Applied to software: automate defined, recurring tasks; keep humans in the loop for product direction, feature design, and anything requiring taste or editorial judgment.

**Automation Trigger Pattern**
Karri's definition of what automation should look like: a trigger → work comes in → something happens to it. Linear's bug-fixing factory and feature-flag cleanup bot both follow this model. The pattern: identify a frequent, painful, well-scoped recurring task → build a trigger → automate the routine steps → surface a human decision point only when needed (e.g., "I'm about to remove your feature flag, OK?").

**Risk-Weighted Change Assessment**
Before making a product change, estimate the percentage of users affected. A change to core navigation affects ~100% of users (high risk, high scrutiny needed). A change to an obscure submenu affects ~1% (low risk, proceed more freely). Use this ratio to calibrate how much review, discussion, and caution to apply.

**Context-at-the-Right-Moment (vs. Context Database)**
Rather than dumping all historical context into a retrieval system and prompting to find it, structure the tool so context surfaces automatically based on what the user is currently doing. Linear's workbench does this by tying context to activity type (planning a project, writing code, reviewing a PR) rather than requiring a search query.

**Human-Readable / Agent-Verbose Separation**
When agents write to shared human tools, enforce a two-section format: (1) a short, human-readable description of what the work is; (2) an optional hidden/collapsible section for verbose agent notes. This keeps the shared workspace legible for humans while preserving full detail for downstream agents.

**Unified Work + Tracking (Anti-Ticket-Queue Pattern)**
The traditional model: PM creates ticket → engineering picks it up → tracking lives outside the work. Linear's model: tracking is a byproduct of doing the work. Issues, updates, and project status auto-update from actual activity in the Workbench. Engineers often create their own issues as a thinking tool ("what do I want to accomplish?"), not as hand-offs.

**DDoS Leadership Problem**
At AI-enabled development speeds, leadership cannot steer reactively — work completes before feedback arrives. The response pattern: (1) invest heavily in upfront values, principles, and directional guidance; (2) set up automated monitoring agents that deliver structured daily summaries of project progress in a format the leader specifies, so they stay informed without interrupting teams.