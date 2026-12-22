# The 3 Levels of AI Fluency for Product Managers

Video ID: `CTvQ0h7RIPk`

## Summary
Ryan Glasgow, CEO of Sprig, discusses how product managers and SaaS founders must evolve their AI fluency across three levels: casual AI use, building individual agents, and orchestrating multi-agent workflows. He frames Sprig's own mid-2025 transformation as a case study in going "all in" on AI-native company design — rethinking pricing, branding, headcount, and product strategy simultaneously. The interview also covers survey research best practices, how to defend a SaaS business from being "Clauded," and what top-decile EPD teams actually do with AI today. Most relevant to PMs, UX researchers, SaaS founders, and anyone assessing their own AI readiness.

---

## Key insights

- **The bifurcation moment (mid-2025):** Glasgow identifies mid-2025 as when it became clear that companies were either fully AI-native or stuck in "SaaS 1.0." Sprig made the choice to redesign every aspect of the company — brand, pricing, product, team structure, office policy — to match how AI-native startups operate.
- **The 3 levels of AI fluency:**
  1. **Experimentation** — using ChatGPT/Claude to ask questions, draft specs, generate outputs. Most PMs are here.
  2. **Agent building** — setting up an agent to write specs, build prototypes, automate recurring tasks.
  3. **Multi-agent orchestration** — agents work together on complex workflows end-to-end, only surfacing decisions to the human when stuck. This is where the top decile operates.
- **The "doing vs. managing the work" test:** If you're writing emails, taking meeting notes, or writing specs yourself, you're behind. The bar is: are you *doing* the work or *managing agents* that do the work? Glasgow says if he finds himself writing an email, he's doing it wrong.
- **10x PM is real now:** 10 years ago nobody talked about a 10x PM. Today, AI creates a massive divergence between a 1x and 10x PM — based almost entirely on how deeply they use AI and whether they run agents.
- **The "Claudable" SaaS threat:** Companies that try to fight Claude on the intelligence layer will lose. The winning move is to shift to the *infrastructure layer* — become the data store, SDK, or distribution layer that Claude sits on top of. Salesforce's "headless Salesforce" / monetizing Claude API access is the model.
- **Sprig's defense:** Sprig shifted focus to survey infrastructure — panel distribution, product SDK, advanced collection types (pricing research, trade-off analysis) that are genuinely hard for LLMs to replicate. They moved away from defending the intelligence/analysis layer.
- **The "build vs. buy" test for SaaS:** Several companies tried to build Sprig themselves using Claude. Three months later, the best engineer had nothing usable. Token costs alone exceeded Sprig's annual subscription price — before maintenance or engineering time. They all came back.
- **Sprig's agent architecture (4 agents):**
  1. **Design agent** — creates the full study from a single prompt or question list
  2. **Field agent** — deploys the survey with AI follow-up questions and adaptive personalization
  3. **Analyze agent** — runs appropriate analysis on collected data
  4. **Synthesize agent** — produces a 2–3 page research report
- **In-app vs. email surveys:** In-app surveys are most powerful at the moment of flow completion or abandonment. Email is the only option when users have already exited the product. Best practice: use both together across the customer journey.
- **Survey use case sweet spot:** Surveys work best when you already have hypotheses and options to validate at scale (quantitative). They are the wrong tool when you don't yet know what problem you're solving — use qualitative interviews first.
- **Recruiting for qualitative research via surveys:** Launch an in-app survey in a pain-point area offering a $25 gift card for a 30-minute interview, with a Calendly link. You can fill a calendar with 10 interviews in a couple of days with highly relevant, motivated participants.
- **Sprig's internal PM workflow:** An agent reads across Gong, Slack, and other sources every Monday and generates a Slack message with a Claude app link showing the top 5 (and top 50) customer requests. They've also largely skipped the spec process, going directly to design prototypes with AI.
- **Organizational transformation signals:** Sprig went from 2 days/week in-office to 4 days. Moved to a consumption/credit-based pricing model (away from seats). Rebranded to look like Harvey, Clay, Claude — dark colors, clean aesthetic. All signals of aligning with AI-native company identity.
- **The orchestrator imperative:** Every person in the company should be building agents that replicate their own recurring actions and running them 24/7. Top engineers at Anthropic/OpenAI run 5–6 agents simultaneously, spinning up new ones as soon as one stops. The goal is to become multi-threaded.
- **Six consecutive record-breaking quarters:** Sprig has not raised in 4+ years but is at its fastest growth rate ever after the AI transformation. They attribute growth to studying what top customers (Figma, Ramp, Coinbase) were manually building with Claude, then productizing those workflows for the remaining 90%.
- **Too late?** Depends on the industry. Legal (Harvey, Lagora) and marketing/sales are already very progressed. Many industries still have no clear AI-native winner. Companies "most adjacent to Claude" — where Claude can basically do what they do — face the hardest path.
- **What Glasgow wishes he'd done:** Started the AI transformation in 2023 or early 2024, not mid-2025. The growth impact has been so significant that earlier timing would have compounded further.

---

## Use cases

- **PMs self-assessing AI fluency:** Use the three-level framework to identify where you are (experimentation → agent-building → orchestration) and what the next step looks like concretely.
- **PMs conducting user research:** Deciding between qualitative interviews and surveys based on how much you already know about the problem; using in-app surveys to recruit interviewees.
- **Growth PMs instrumenting a SaaS product:** Setting up continuous in-app surveys at key moments — signup, onboarding completion, activation, purchase, abandonment, cancellation — to measure user health across the full journey.
- **SaaS founders evaluating AI strategy:** Deciding whether to fight Claude on the intelligence layer or pivot to infrastructure; using the Salesforce/headless model as a reference point.
- **Founders/CPOs hiring PMs:** Using the "what are you most proud of building" question to filter for business-impact orientation and AI fluency above peer baseline.
- **Company leaders considering AI transformation:** Using Sprig's checklist (pricing model, brand, office policy, internal workflows, product strategy) as a template for a full AI-native redesign.
- **PMs managing email and recurring communication:** Delegating email drafting to an AI agent trained on your writing, then reviewing and approving before sending.
- **Researchers structuring a customer workflow:** Using a jobs-to-be-done framework to break a workflow into discrete steps, then assigning an agent to each step with human review gates between them.

---

## Patterns & frameworks

**The 3 Levels of AI Fluency**
A progression model for PMs (and knowledge workers broadly):
1. *Experimentation* — ad hoc prompting, using AI as a tool on demand
2. *Agent building* — creating agents that automate a specific recurring task (write specs, draft emails, build prototypes)
3. *Multi-agent orchestration* — connecting agents into workflows that run end-to-end with minimal human involvement, surfacing only decision points

**Doing the Work vs. Managing the Work**
A binary self-test: if you are personally executing a task (writing an email, taking notes, drafting a spec), you are "doing the work." The AI-native standard is to have an agent do it while you review and manage. Applied as a hiring filter and a personal audit tool.

**Jobs-to-be-Done Agent Mapping**
Break a customer workflow into discrete job steps via workshop. Assign one agent per step. Build a human review gate between each step (trust and control). Chain agents sequentially. Used by Sprig to build their 4-agent research workflow.

**Infrastructure vs. Intelligence Layer Defense**
A strategic framework for SaaS companies facing LLM disruption: competing on the intelligence/analysis layer against frontier models is a losing bet long-term. The winning position is shifting to infrastructure (data store, SDK, distribution, panel, advanced collection primitives) that LLMs depend on and access via API — monetizing usage rather than seats.

**The Customer Journey Survey Map**
A longitudinal instrumentation pattern for SaaS:
- Discovery/homepage → signup flow → activation → free-to-paid conversion → product area health (by feature/job) → cancellation
- Instrument each stage with in-app surveys (1–5% sample) and triggered email surveys for abandonment moments
- Combine in-app (immediate context) with email (post-exit reach) rather than choosing one

**The Top Decile Reverse-Engineering Pattern**
Identify the top 10% of customers (by sophistication/usage), study what they're manually building with Claude on top of your product, then productize those workflows and ship them to the remaining 90%. Used by Sprig to identify and build their agent suite.

**The Multi-Threaded Individual Model**
Individuals used to be single-threaded with AI (one prompt, one response). The new model is to run 5–10 agents concurrently on separate tasks, monitoring and unblocking them. The best engineers at Anthropic/OpenAI are cited as the benchmark — spinning up a new agent as soon as one completes. The goal for every employee is to become an "orchestrator of parallelized agents running 24/7."