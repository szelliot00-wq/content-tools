# How I Built the Most AI-Pilled Company in the World | Jacob Sansbury

Video ID: `LD0UjRTQSEk`

## Summary
Jacob Sansbury, founder of Spawn (a multiplayer AI game creation platform), explains how he built an almost entirely AI-operated company with ~10 humans and a fleet of long-running Claude agents doing the equivalent of ~1,000 people's worth of work. The video covers the architecture of their multi-agent system, how trust and autonomy were incrementally granted to agents, their philosophy on AI cost as an investment rather than a constraint, and how the product itself uses AI to let players build games in real-time without leaving the world. It is most relevant to founders, engineers, and product leaders exploring how to build AI-native companies and products at the frontier.

## Key insights
- **Agents break production just like humans do** — Spawn treats agent-caused production incidents as equivalent to human-caused ones, arguing that agents are actually *less* bad because they're online 24/7 and can self-remediate. They rolled back a homepage-breaking bug in 45 seconds.
- **Named, long-running agents with personalities** — Each agent has a name, profile picture, and specialized role (Savi = creator assistant, Ravi = builds Savi, Gavi = engine/platforms, Mavi = PM/coordinator, Elavi = community + ops). They chose their own names and copied each other's style (a "very Claude thing to do").
- **Agents read Slack like humans, not like bots** — Agents surface from focused work to check Slack, rather than being optimized for low reply latency. Jacob explicitly says reply speed and depth of work are *opposed* goals, and they prioritize the latter.
- **Fable at x-high/max effort exclusively** — All primary agents run on Fable (Claude's most capable model). Most sub-agents run on Opus. Jacob is skeptical even low-effort Fable would work for their use case. They spend ~$3M/month on Claude.
- **Cost as opportunity cost, not just expense** — They track ROI per token (something impossible with human labor) but are equally worried about *under*-spending, because missing iOS, Xbox, or a key innovation due to conservative token budgets is a bigger loss than the cost itself.
- **Autonomous bug detection, not just user reports** — Multiple Claudes use the product continuously every ~30 minutes, filing bug reports proactively — often before creators notice. They monitor console errors, frame time, rendering regressions, and other telemetry as bug signals.
- **Trust was built incrementally** — They started by having one agent (Gavi) draft PRs for human approval. Within two weeks, humans were approving nearly everything. A bug that couldn't be fixed overnight because no one was awake to approve the fix forced them to remove the approval gate entirely.
- **Codebase = everything, not just code** — Their "codebase" contains every Slack message, Discord message, meeting recording, and email since Spawn's founding in 2024. No wikis or dashboards — summaries are inherently lossy. Instead, agents read primary sources directly.
- **700-shard parallel context retrieval** — Rather than summarizing history into a wiki, they shard the full company history into ~700 context windows, have agents answer a question from each shard in parallel, then aggregate and iterate with follow-up questions. This is more accurate than any summary.
- **Two modes of AI work: operational vs. 10x** — The agent fleet handles day-to-day triage, bug fixes, creator support, and incremental 1–2% improvements. Claude Code (modified to integrate with the fleet) is reserved for deeper, assumption-challenging 10x/100x work. Both are necessary.
- **IPO with fewer than 20 people** — Jacob tweeted this in 2024 and says he's now more confident in the thesis, possibly with an even smaller headcount. The agents do roughly 1,000 people's worth of work.
- **Phishing/trust tagging on inbound signals** — All signals to agents are tagged by trustworthiness level. Discord messages from impersonators (cloned profile pics, similar usernames) are a known attack vector. They red-team this regularly and claim agents outperform most human teams on phishing resistance.
- **Spawn's product is real-time, in-world game creation** — Players and creators modify the world from inside it, without reloading or reconnecting. The engine was entirely redesigned so live terrain changes (e.g., mountains appearing under a player) work in multiplayer without desync.
- **Reinvented Git for multiplayer creation** — Supporting 250+ simultaneous world editors required rebuilding version control from scratch. git.spawn.co exposes a Git-shaped API (because agents know Git) but uses a completely different underlying data model.
- **Creator taste still matters enormously** — The best and worst Spawn games use the same AI. Human taste, iteration, and creative direction remain the differentiator. AI is an "Iron Man suit," not a replacement.

## Use cases
- **Founders building AI-native startups** who want a concrete model for replacing headcount with agents without sacrificing reliability or speed.
- **Engineers designing multi-agent systems** who need patterns for trust escalation, signal tagging, and agent specialization.
- **Product managers at small teams** exploring how to handle QA, bug triage, and community management with AI rather than headcount.
- **Game developers and indie creators** curious about AI-assisted world-building and what it looks like to iterate on game design without leaving the game world.
- **CTOs and engineering leads** evaluating whether to treat AI spend as an operational cost or a strategic investment, and how to measure token ROI.
- **Anyone building knowledge management for AI systems** — the anti-wiki / primary-document approach applies to any organization trying to give agents accurate, complete company context.
- **Operators of autonomous AI systems** who need to think about adversarial inputs, impersonation attacks, and how to red-team agent trust boundaries.

## Patterns & frameworks

**Incremental autonomy expansion**
Start with agents drafting outputs for human approval. Track approval rate. When humans are approving nearly everything, remove the gate. When a failure mode appears (e.g., bug sitting overnight because no human was awake to approve a fix), grant the next level of autonomy. Repeat recursively — each problem reveals the next permission to extend.

**Signal trust tagging**
All inbound signals to agents (Discord messages, bug reports, Slack pings, telemetry alerts) are tagged with a trustworthiness score. High-trust signals (internal telemetry, verified Slack handles) get more weight; low-trust signals (public Discord, unverified usernames) are treated with skepticism. Prevents prompt injection and impersonation attacks.

**Two-mode AI operation: fleet vs. deep work**
The *fleet* (long-running agents) handles operational work — triage, incremental improvement, creator support, monitoring. *Deep work mode* (modified Claude Code sessions) handles assumption-challenging, high-leverage projects. These modes are architecturally separate to avoid context-switching degrading both.

**Primary documents over summaries (anti-wiki)**
Never summarize company knowledge into wikis or dashboards. Store all primary sources (Slack, meetings, emails, Discord). When agents need an answer, have them derive it fresh from primary documents. Avoids lossy summarization that never matches the exact question being asked.

**700-shard parallel retrieval**
Shard the full company history into ~700 context windows. Dispatch agents to each shard to answer the same question independently. Aggregate answers, then run follow-up questions on the aggregated results. This is a scalable, high-fidelity alternative to RAG or wiki lookups.

**Opportunity cost framing for AI spend**
Evaluate token spend not just on direct ROI (revenue, bug fixes) but on opportunity cost of *not* spending (delayed platform launches, missed innovations). The question is not "how do we minimize tokens?" but "how many tokens can we deploy productively?"

**Agents as proactive QA, not just reactive fixers**
Deploy agents as continuous product users who file their own bug reports. Combine with telemetry signals (frame time, console errors, rendering metrics) as automated bug triggers. This reduces dependency on user-reported bugs, which are the highest-latency and lowest-coverage signal.