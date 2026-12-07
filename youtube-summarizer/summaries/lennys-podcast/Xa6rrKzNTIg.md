# We’re entering the era of generalists | Inside tech’s next wave

Video ID: `Xa6rrKzNTIg`

## Summary
This episode of Lenny's Podcast features Jack, the founding Forward Deployed Engineer (FDE) at Cerval, a fast-growing AI enterprise service management startup valued at ~$3B that competes with ServiceNow. The conversation is a deep dive into the emerging role of Forward Deployed Engineering — the fastest-growing role in tech, up 400% in one year to ~1,500 open roles globally. Jack explains how Cerval has replaced traditional PMs entirely with a deployment org of engineers and "Deployment Strategists" who sit directly with customers, shortcutting the broken telephone game between customers, AEs, PMs, and engineers. The video is most relevant to software engineers, PMs, and CS students trying to understand where the job market is heading and how to position themselves in an AI-accelerated world.

## Key Insights
- **FDE growth is explosive**: The role grew 400% in one year, from ~40–50 open roles (almost all at Palantir) to ~1,500 globally. It's the single fastest-growing role in software tech.
- **The core problem FDEs solve**: Traditional feedback chains (customer → AE → SE → PM → EM → engineer → sprint → customer) introduce two critical failure modes: (1) good features get dropped before reaching engineers because someone along the chain assumes "product won't build it," and (2) telephone-game drift means what gets built diverges from what was actually needed.
- **Cerval has zero traditional PMs**: The entire company (~200 people) operates without a product org. Deployment (DS + DSWEs) and Core Eng (pod-based engineers + designers) own the full product loop together.
- **The deployment org has three buckets**: Deployment Strategist (DS) — owns customer relationships and product discovery; Deployed Software Engineer (DSWE) — builds features in the field; Deployment Success Engineer — handles post-sales onboarding and stable-state support.
- **FDEs must master a triangle of skills**: Communication ability, product sense, and engineering capability. The hardest to hire for is product sense — it's the rarest and hardest to evaluate quickly.
- **Speed of development is the catalyst**: Because AI coding tools (Claude Code, Codex, Cursor agents) have so dramatically compressed build time, the bottleneck has shifted from "can we build it?" to "should we build it, and what exactly?" This makes customer proximity far more valuable than it ever was.
- **The tech-to-market gap is historically wide**: There's currently a larger gap between available technology and what enterprises actually use than perhaps ever before — analogous to the cloud migration era that ServiceNow exploited against legacy incumbents. Cerval is trying to exploit the same pattern against ServiceNow.
- **FDEs prototype on the spot**: Jack described spinning up a coding agent mid-customer call, then showing a working prototype in a dev environment before the call ends. Features requested on Monday can be live by Wednesday's check-in call.
- **DSs work 5–30 customers at a time**: Scale varies by deal size. At the strategic/enterprise tier, one DSWE may be dedicated to a single company for months. At mid-market, two DSs can manage 30 active pilots simultaneously, enabled by Cerval's own AI automation agent.
- **Pilots as proof**: Cerval runs 4-week pilot programs (sometimes 1-week on-site hackathons) where customers connect sandbox systems and actually build automations. This is their primary sales motion — showing, not telling.
- **"We won't build this" replaces "we can't build this"**: With AI coding tools, almost anything can be built. The harder, more important decision is what not to build. FDEs must say no frequently, backed by strong customer relationships and product conviction.
- **PM openings are actually at a 4-year high**: Despite fears that FDEs replace PMs, PM roles are growing. The DS role is effectively a highly customer-facing PM — the shift is in proximity and cadence with customers, not elimination.
- **Hardware engineering is the fastest-growing non-software role**: Outside software, hardware engineering is growing faster than even security engineering — an important signal for students choosing majors.
- **Cerval's unique onboarding perk**: New engineering hires get their first week off paid plus $10K to travel anywhere before starting — a deliberate reset before beginning high-impact work.
- **The referral bonus is $30K** split between referrer and referee for engineering hires, signaling how competitively Cerval is recruiting.

## Use Cases
- **Software engineers** wondering whether to specialize deeper technically or move toward a more customer-facing, product-hybrid role
- **Product managers** evaluating whether to transition into a DS or "agent PM" role at a deployment-model company
- **CS students and early-career engineers** deciding what skills to build and what roles to target in an AI-accelerated job market
- **Startup founders and CPOs** deciding whether to hire traditional PMs or build a deployment org instead
- **B2B SaaS companies** with high-ACV enterprise customers where deep integration, workflow complexity, and customer trust matter more than self-serve adoption
- **Enterprise AI companies** trying to close the gap between AI capability and enterprise adoption — the FDE model is specifically designed to accelerate that
- **Solutions engineers and implementation consultants** looking to rebrand/upskill into a higher-leverage role with real product ownership
- **Anyone hiring for a team** that needs to move fast in a market where technology outpaces adoption

## Patterns & Frameworks

**1. The Telephone Game Problem (and how FDEs fix it)**
The traditional 5-node pipeline (customer → AE → SE → PM → engineer) loses signal at every handoff. FDEs short-circuit this by owning the full loop: discovery, research, prototyping, building, and deploying — all in one person or tight two-person DS+DSWE pair.

**2. The Three-Axis Triangle (Communication × Product Sense × Engineering)**
FDEs are evaluated along three axes. The ideal candidate occupies the center of this 3D space — not necessarily maxed on any one axis, but with meaningful competence across all three. The key insight: magnitude of the vector matters more than its direction, so spiking in one area can compensate for a gap in another. Product sense is the hardest to find and hire for.

**3. Counter-Excavation (Tunnel from Both Sides)**
Like boring a tunnel from both ends of a mountain, FDEs know both what the customer needs AND what the product's underlying data models can support. This lets them guide customer conversations toward solutions that are elegant and achievable, rather than letting customers anchor on feature descriptions from legacy systems that map poorly to Cerval's architecture.

**4. Match the Rigor to the Work**
A triage framework for deciding how much process to apply to a feature request:
- **Low complexity / "oh duh" features** (UI tweaks, missing filters, toggles): FDE builds it same day, often on the call
- **Medium complexity** (generalizable solution affecting multiple customers): DS loops in a DSWE to co-decide and build
- **High complexity** (touches core data models, auth, workflow execution): escalate to the relevant Core Eng pod lead, potentially bring them onto a customer call

**5. Pilots as Proof**
Rather than relying on demos or promises, Cerval runs structured 4-week pilots (or 1-week on-site hackathons) where customers connect real sandbox systems and build real automations. This creates buy-in, surfaces feature gaps the FDE can close in real time, and turns customers into co-designers rather than passive evaluators.

**6. The Gossip Protocol for Internal Alignment**
Borrowed from distributed systems, the idea is that internal communication across a distributed team must converge on shared state continuously — not via centralized PM documents, but via high-frequency in-person and Slack communication so that all FDEs, DSWEs, and pod leads share the same product direction without needing a central PM to coordinate.

**7. The Software Factory / Prototype-on-Call Pattern**
During a customer call, an FDE spins off a coding agent to build a prototype in the background. By the end of the call — or by the next check-in two days later — a working feature is running in a dev environment. The customer sees their request turned into reality in near-real-time, creating emotional buy-in and validating product direction immediately.