# Inside Snowflake's 2,500-Engineer AI Software Factory | Vivek Raghunathan

Video ID: `dx9WXeDSg7I`

## Summary
Vivek Raghunathan, SVP of Engineering at Snowflake, shares how the company's 2,500-person engineering organization has restructured around AI coding agents, moving from individual productivity tools to organization-wide "AI factories." The core argument is that AI adoption must follow a crawl-walk-run progression across four phases: inner loop velocity, release velocity, product restructuring, and org transformation. Vivek details how Snowflake's best engineers have shifted from writing code to supervising automated pipelines, and how PM and design roles are blurring as prototyping becomes near-instant. The video is most relevant to engineering leaders, PMs, and CTOs at mid-to-large technology companies navigating AI-driven transformation.

## Key insights
- **Four-phase AI adoption journey**: inner loop (developer workspace to main), outer loop (release velocity), product restructuring (how you ship differently), and org transformation (how you reorganize). Vivek warns against jumping straight to org transformation without earning it through the earlier phases.
- **Code volume is up 100%+** at Snowflake, which creates second-order bottlenecks: CI systems are "keeling over and dying," code review and verification become the new constraints, and layered test suites matter more than ever.
- **Best engineers are building factories**: a single engineer spending $10,000 in tokens can now solve performance or compiler translation problems that would have been impossible before. The job is supervising the factory, not writing the code.
- **AI superheroes / czars**: Vivek identifies the top ~1% of engineers discovering new agent usage patterns organically, documents what they're doing, and translates it into "paved paths" the other 99% can follow without having to discover patterns themselves.
- **Focus weeks every quarter** are used to "raise the floor" across the org. Six months ago: get your coding agent set up properly. Three months ago: build your own eval harness. Now: how to build AI factories where you supervise rather than author.
- **Team sizes shrinking dramatically**: Cortex Code (a top Snowflake product) was initially built by 4 engineers and runs on ~10–12. A 4-person team is rethinking Snowflake's core interactive compiler. What used to require 15 months (PRD → spec → eng doc → code → one customer) now happens in weeks.
- **Finance team built a live-data Google Docs equivalent in one week** using Snowflake App Runtime — people who had never written code before. Vivek uses this as a signal that high-agency non-engineers are now capable builders.
- **Specs are increasingly written for agents, not humans**: Vivek explicitly says the answer to "who am I writing this for?" is the agent. Document quality and precision matter more, not less.
- **Design function shift**: designers moving from high-fidelity Figma mocks to direct prototyping with coding agents. A designer+PM+engineer pod can go straight to prototype, compressing the feedback loop dramatically.
- **PM function shift**: competitive analysis is now "a deep research skill away." The scarce skill becomes taste — knowing which customer needs are painkillers vs. vitamins and what to build at all.
- **Age of polymaths**: Snowflake's CEO gave the CRO marching orders to write code and told Vivek to go sell to customers. Vivek predicts "broad generalization" (polymaths who know lots) will become more valuable alongside deep specialists.
- **Domain expertise still matters for supervision**: Vivek can effectively supervise an agent building a search engine (his domain) but not a Spark compiler (not his domain). You need depth to know what questions to ask and when the agent is wrong.
- **Dogfooding is a core principle**: nothing ships to external customers that Snowflake hasn't used extensively internally first. Snowflake's internal Snowflake account ("Snowhouse") would be their largest external customer by gross margin if they paid themselves.
- **Coco (Snowflake's internal coding agent)** integrates with email, Slack, GitHub, and structured Snowflake data. It's used for morning briefings, querying engineering metrics, generating weekly product metric reports (Product Staples), and running deep research skills.
- **Cortex Code vs. Claude Code on structured data**: Claude Code achieves ~40% accuracy on Snowflake's hard structured-data evals; Cortex Code achieves 85–87% by automatically extracting context (which columns to join, aggregate, etc.).
- **~50% of commits at Snowflake are now agent-authored** (based on Vivek's internal analysis, though trending data showed some fluctuation requiring further investigation).
- **Enterprise MCP governance is a real problem**: Snowflake acquired Natoma to solve the "shadow AI" issue — employees spinning up unauthorized MCP servers with credentials to Jira, Salesforce, Confluence, creating data exfiltration risks CISOs can't see or control. Connecting Coco to Natoma increased usage 50% because suddenly more enterprise tools were accessible safely.
- **Build vs. buy framing**: Vivek rejects simple build/buy and instead asks what is durable and core to the company's mission. For Snowflake: "AI that makes data go faster, data that makes AI go faster." Everything outside that flywheel is not worth building.
- **Skills catalog as internal infrastructure**: all Snowflake skills are checked into GitHub and mirrored locally, making them discoverable and composable. Vivek's CEO's deep research skill has decompose → research → synthesize → deliver → critic loop phases with sub-agents.
- **Data engineering teams haven't written raw code in 6 months** — they use Cortex Code exclusively, freeing them for higher-order questions like cohort stickiness analysis and sales pod effectiveness mining from Gong transcripts.

## Use cases
- **Engineering leaders at 500+ person orgs** trying to structure a coherent, phased AI adoption rollout without chaos permanently.
- **CTOs deciding build vs. buy on internal coding agents** — use Vivek's mission-alignment lens to decide what's worth building.
- **PMs rethinking their role** as prototyping becomes faster than spec-writing and competitive analysis becomes automated.
- **Designers considering whether to stay in Figma** or move to direct prototype generation with coding agents.
- **Data engineering teams** looking to shift from SQL/pipeline work to higher-order analysis questions.
- **CIOs and CISOs** worried about shadow AI and ungoverned MCP server proliferation in the enterprise.
- **Engineering managers** trying to find and amplify AI "superheroes" in their org and convert their patterns into paved paths for everyone else.
- **Non-technical knowledge workers** (finance, ops, sales) who want to build internal tools without engineering support.
- **Product leaders** trying to compress the PRD → spec → eng design → code → customer feedback loop from months to weeks.
- **Leaders managing CI/CD infrastructure** that is buckling under 2x+ code volume increases.

## Patterns & frameworks

**The Four-Phase AI Adoption Journey**
A sequential maturity model: (1) Inner loop — make individual code writing faster; (2) Outer loop — accelerate release velocity so the whole cart moves faster; (3) Product restructuring — rethink how you ship product, not just how fast; (4) Org transformation — restructure teams and reporting. The key rule is you must earn each phase; jumping to org transformation without the earlier phases produces incoherence.

**Chaos Reign → Reign in the Chaos (Andy Grove framework)**
Borrowed from Andy Grove: in a platform shift, first let chaos reign (give engineers every tool, don't mandate one path, let superheroes emerge), then reign in the chaos (synthesize patterns, create paved paths, run focus weeks to raise the floor). Snowflake is currently in the "reigning in" phase after ~1 year of chaos.

**AI Superhero / Czar Pattern**
Identify the top ~1% of engineers who self-discover advanced agent usage patterns. Observe what they're doing, translate it into language and documentation ("design patterns" in the Gang of Four sense), then distribute those paved paths to the remaining 99% who don't want to discover patterns from scratch.

**Raise the Floor via Quarterly Focus Weeks**
Every quarter, Snowflake runs focus weeks with explicit "floor-raising" goals — a minimum baseline all engineers must reach. The floor moves each quarter as the state of the art advances (setup → evals → AI factory supervision). This creates org-wide ratcheting rather than relying on individual initiative.

**The AI Factory Model**
Teams are structured so engineers supervise automated pipelines rather than author code themselves. At the unit of 5–10 people, persistent AI teammates take tasks, learn via memory persisted into Git, and compound knowledge over time. The human role is planning, reviewing, and directing — not writing.

**Headless / Skills-First Product Development**
Before building full UIs, teams ship units of functionality as skills and sub-agents accessible via API. This forces iterative, design-partner-first development, enables faster federation across the org, and mirrors the microservices philosophy applied to AI-era product architecture.

**Mission Flywheel as Build/Buy Filter**
Instead of a generic build-vs-buy decision, identify your company's durable mission flywheel (for Snowflake: AI makes data faster ↔ data makes AI faster). Anything inside the flywheel: build with conviction and concentrate resources. Anything outside: don't build it, regardless of how easy it is to build.

**Dogfood-First Shipping**
No product ships to external customers until Snowflake has used it extensively internally. Internal usage surfaces real friction, builds credibility, and ensures the team understands the customer experience before go-to-market. Snowflake's internal account ("Snowhouse") is treated as their most demanding customer.

**Domain Expertise as Supervision Leverage**
The value of specialization shifts from authoring to supervising. Deep domain knowledge lets you catch agent mistakes, ask the right questions, and provide precise constraints. Without domain depth, you cannot effectively supervise — you don't know when the agent is wrong. This is why polymaths with depth in at least one area remain highly valuable.