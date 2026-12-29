# Give Me 30 Minutes and I'll Change How You Prototype With AI

Video ID: `QDdA4g4_cK8`

## Summary
This episode of Akash's Growth Podcast features Dan Kristich, Chief Product Officer at Product School and former Group Product Manager at Spotify, demonstrating a new approach to product management where PMs build live prototypes with stakeholders in real-time meetings rather than starting with PRDs or spec documents. The core argument is that AI tools — specifically Grok's agentic platform (Grokbot) — have eliminated the dependency on engineering and design capacity to test ideas, compressing the gap between hypothesis and something tangible users can react to. Dan walks through a live demo using a fictional YouTube live-streaming scenario to show how to translate stakeholder solutions into hypotheses and immediately build a working prototype. The video is most relevant to PMs, CPOs, and product leaders who want to modernize how they run stakeholder discovery sessions and accelerate the ideation-to-validation cycle.

---

## Key insights
- **The PRD is no longer the first artifact.** Dan argues the prototype should come first; PRDs now serve as an audit trail exported from what was built and learned, not a starting point.
- **Live prototyping in stakeholder meetings is the emerging PM superpower.** Instead of gathering requirements and later coming back with a mockup, PMs can build a rough prototype in the same meeting, keeping the conversation grounded in something real.
- **Stakeholders speak in solutions; PMs must translate to hypotheses.** The demo shows how Dan takes a stakeholder's specific feature idea ("don't let streamers multi-stream, pay them more, add a live creator page") and distills it into a testable hypothesis: "We believe that if we enable streamers to exclusively stream on YouTube, advertising revenue will go up."
- **GitHub repos are the new Google Docs for product work.** Dan contends that all discovery artifacts — problems, opportunities, hypotheses, validated learnings, and eventually the code — should live in one GitHub repo, giving everyone (engineers, designers, leadership, and the AI itself) full context and a complete audit trail.
- **Auditability has become a major practical benefit.** With everything in GitHub, teams can answer "why did we build this and not that?" a year later without hunting through Confluence, Notion, or decision logs.
- **A personal AI team can replace much of the coordination overhead.** Dan manages a roster of named Grokbots: Alfred (chief of staff), Ari Gold (social media), Arnold the Builder (code), Mr. Miyagi (instructor feedback), Gordon Gekko (CFO/token spend analysis), MacGyver (cross-tool integration — updates Linear, Jira, creates status artifacts), and Miranda (design/illustration). Each bot has its own routines, skill files, and working memory stored in a GitHub repo.
- **Grok auto-selects the model based on task type.** For operational tasks it routes to cheaper models; for creative/complex work it uses more expensive frontier models. This abstracts model selection away from less technical users.
- **Component and design libraries dramatically speed up AI prototyping.** Dan notes the demo took longer because he had no YouTube design system loaded; pre-loading fonts, components, and brand assets would let the bot pull from known sources instead of sourcing from scratch.
- **The "what got you here won't get you there" rule has changed.** Senior PMs and product leaders historically stepped away from building; Dan argues that if you can't build now, you can't evaluate what your team builds with AI or distinguish a real prototype from a polished demo.
- **Team topology thinking still applies.** Experts (designers, staff engineers) create the guardrails and component libraries; generalist builders then execute within those guardrails. The platform/enabling/stream-aligned team model maps directly onto this new AI-augmented structure.
- **PM skill obsolescence from the Spotify/SoundCloud era:** Spending long cycles on specs and documentation before testing is now the outdated approach. The old rationale ("talk is cheap, building the wrong thing is expensive") no longer holds because building a rough version now takes hours, not sprints.

---

## Use cases
- **Discovery meetings with internal stakeholders** — build a prototype live instead of taking notes and returning with a spec later
- **Customer interviews** — show something tangible immediately to get more specific, actionable feedback rather than abstract opinions
- **Hypothesis validation before sprint commitment** — PMs can test an idea independently without consuming engineering or design capacity
- **Scope reduction during discovery** — use the in-meeting prototype to collaboratively narrow from a broad idea (all streamers) to a focused MVP (gaming streamers first)
- **Audit and decision traceability** — teams that need to explain past product decisions to new hires, executives, or auditors without digging through scattered docs
- **Solo PMs or small teams** — replace coordination overhead with an AI team of specialized bots handling different functions (social, finance, design, code)
- **Product leaders evaluating AI output** — building prototypes yourself keeps the bar calibrated so you can tell real quality from a good-looking demo
- **PM upskilling programs** — Product School courses like Agentic Workflows, AI Evals, and Vibe Coding target exactly this skill set

---

## Patterns & frameworks

**Hypothesis translation from stakeholder solutions**
When a stakeholder pitches a specific solution, the PM's job is to strip it back to the underlying job-to-be-done and reframe it as a falsifiable hypothesis ("We believe that if [action], then [outcome]"). This keeps the prototype exploration open rather than locked to one stakeholder's preferred implementation.

**Live build → interview loop**
While the prototype is generating (which takes a few minutes), the PM uses that time to go deeper in the interview — asking about personas, competitive context, and scope constraints. The prototype becomes a forcing function for richer conversation, and the conversation narrows the prototype's next iteration.

**Personal AI team / named-agent orchestration**
Each bot in Dan's system has a distinct role, a routines file, skill files, and shared working memory in a GitHub repo. Bots have scheduled daily check-ins with each other. The PM acts as an orchestrator who reviews outputs, approves changes, and delegates by task type rather than doing the work directly.

**GitHub as the single product workspace**
Replacing the fragmented stack (Confluence for discovery, Figma for design, GitHub only for code), all product artifacts live in one repo from day one. This creates a linear, searchable audit trail from initial hypothesis through to shipped code, exportable at any point as a PRD, engineering handoff, or executive pitch.

**Platform-enables-builder topology (applied to AI)**
Domain experts (designers, staff engineers) define what "good" looks like and build the guardrails — design libraries, component systems, architectural patterns. AI-augmented builders then execute within those guardrails without needing deep domain expertise themselves. This maps to Skelton & Pais's platform team / stream-aligned team model.

**Token spend governance via a "CFO bot"**
Dan's Gordon Gekko bot monitors and analyzes AI token consumption across all his agents, flagging over-engineering and ensuring usage aligns with actual value delivered — treating AI spend as a managed cost center rather than an invisible background expense.