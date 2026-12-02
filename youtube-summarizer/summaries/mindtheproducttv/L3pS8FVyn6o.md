# Your next user won't be human - Katja Forbes (Agent AI Advisor)

Video ID: `L3pS8FVyn6o`

## Summary
This episode of The Product Experience features Katja Forbes, Head of Client Experience Insights and Development at Standard Chartered (corporate/investment banking), discussing the emerging paradigm of "machine customers" — AI agents and other non-human entities that transact with businesses on behalf of humans. The core argument is that businesses must begin redesigning their products, services, and digital infrastructure not just for human users but for AI agents acting as customers. The conversation covers the five pillars of Agent Experience (AX), organizational and hiring implications, ethical risks, and practical first steps. It is most relevant to product managers, CX practitioners, designers, and business leaders in retail, e-commerce, and any customer-facing industry.

## Key insights
- **The machine customer is already here.** Visa's "Intelligent Commerce" bot and Mastercard's "Agent Pay" are already in market. Walmart closes ~70% of its contracts with 2,000+ vendors using AI procurement, with no human intervention — and three-quarters of those vendors *prefer* negotiating with the AI.
- **This is not just an API problem.** APIs are the critical plumbing, but the shift to machine customers requires rethinking trust, liability, values alignment, compliance signaling, and loyalty — none of which is solved by plugging in pipes.
- **Trust works differently for machines.** Human trust is neurochemical; machines can't "trust" per se. Instead, businesses must produce *quantifiable reliability signals* — uptime stats, ESG compliance data, supply-chain transparency — that an agent can evaluate against its human's stated values.
- **The smallest businesses are not exempt.** A yoga studio needs to be ready for Tyler (the fictional AI agent) to book a Pilates class. The practical minimum viable step: dump your website content into an LLM and generate a machine-readable JSON or TXT file at the root of your site describing your value proposition.
- **Website builders and hosts will be gatekeepers.** Any platform that helps businesses build websites must offer "help me become open to agentic commerce" as a core feature within ~2 years or risk irrelevance.
- **Five-year runway.** Katja estimates ~5 years before agents are genuinely capable of doing most of what we imagine, but businesses need to start now.
- **Swarm risk is real.** A million AI agents hitting a small jeans manufacturer's site simultaneously after a Kim Kardashian Instagram post is not hypothetical — engagement architectures need rate-limiting and machine-traffic handling baked in.
- **Intent translation is a critical failure point.** Humans are poor at precisely communicating intent; LLMs are skilled at *appearing* to understand but frequently misinterpret. The gap between what a human means, what they say, and what the agent interprets will drive a new category of UX failures.
- **Privacy tension is unresolved.** When Tyler is instructed "book a cheap hotel for the kids," the instruction reveals family structure and financial constraints. Whether businesses have the right to interrogate agent instructions for better service delivery is an open and deeply gray ethical question.
- **Static screen design and determined user journeys are on their way out.** Generative UIs — interfaces that assemble themselves dynamically based on what the user wants to do — are the near-future replacement, making exhaustive screen-flow prototyping largely obsolete.
- **Klarna is the cautionary tale.** The company dismissed 700 customer service agents, concluded AI could replace them, then rehired them. Big bets on AI replacing humans wholesale are going wrong in real time.
- **A mysterious fifth machine-customer type:** an AI broker/intermediary that serves neither a specific human nor a specific business, but facilitates transactions between them — like a re-invented travel agent operating purely at machine speed.
- **Algorithmic-trading-style scale failures are a risk.** Without regulation, agent-driven commerce could produce the equivalent of flash crashes — cascading errors at massive scale and speed. Currently, no regulatory framework governs this space.

## Use cases
- **E-commerce and retail teams** preparing their product catalog and checkout flows for AI agent traffic
- **Small business owners** who need a low-cost, immediate first step toward machine readability (the JSON/TXT file tactic)
- **Website platform and CMS product teams** deciding what features to build for the next generation of business customers
- **CX and UX practitioners** rethinking journey maps, personas, and research methods when the "user" may be non-human
- **Procurement and B2B sales teams** dealing with AI-driven procurement on the buyer side
- **Luxury brands** balancing rich human experiences with the need to handle agent-driven demand surges and resale bot traffic
- **Hiring managers in product/CX** identifying which new roles to create (trust analyst, human-machine hybrid coordinator)
- **Regulated industries** (finance, healthcare) thinking through how to adopt agentic commerce cautiously and compliantly
- **Product leaders** doing ethical review of new AI-adjacent features before shipping
- **Individual contributors** looking to future-proof their careers by developing ambiguity tolerance, values literacy, and ethical navigation skills

## Patterns & frameworks

**Machine Customer Taxonomy**
Katja identifies at least five distinct types of non-human customers:
1. *AI Agent* — acts on behalf of a human within set permissions (e.g., "Tyler")
2. *Autonomous Buyer* — a machine that buys for itself (e.g., a Tesla purchasing its own tires)
3. *Co-Buyer* — works alongside a human (e.g., AI fact-checking a car salesperson)
4. *Platform-Level Machine* — AI procurement at organizational scale (e.g., Walmart's vendor negotiation AI)
5. *Broker/Intermediary Agent* — facilitates transactions between parties without primarily serving either (the unformed fifth type, analogous to a digital travel agent)

**Five Pillars of Agent Experience (AX)**
1. *Signal Clarity* — making your business machine-readable: clean product data, semantic markup, industry-standard schemas, fresh data, and a plain-language machine-readable file at the site root
2. *Reputation via Reliability* — producing quantifiable trust signals machines can evaluate: uptime figures, ESG compliance data, supply-chain transparency, certifications
3. *Intent Translation* — designing for the gap between human intent, human language, and agent interpretation; acknowledging LLMs hallucinate and anthropomorphizing them is dangerous
4. *Agent Experience Engagement Architecture* — the technical and structural layer that handles machine-customer traffic: APIs, rate limiting, authentication, verification of agent permissions and liability
5. *The Broker Layer (unnamed/unformed)* — intermediary agents that facilitate transactions without serving a single principal; how to design trust and engagement models for entities with ambiguous loyalty

**Consequence Scanning**
A technique for ethical product review: take a feature or idea and ask "what is the worst possible outcome if this succeeds?" — deliberately surfacing unintended negative consequences before shipping. Related framing from a previous episode: the **Black Mirror Test** — ask your team what Black Mirror episode could be written about this feature.

**Human vs. Machine Experience Split**
A strategic decision framework for businesses: explicitly map which parts of your customer experience should remain richly human (relationship-building, luxury curation, high-stakes negotiations) versus which should be made frictionless for machine customers — and design both intentionally rather than by default.