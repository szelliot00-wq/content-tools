# I Met Hims and Hers CPO to Master AI PM | Dheerja Kaur (Hims & Hers CPO)

Video ID: `OSnO198v4HA`

## Summary
This episode features Dheerja Kaur, CPO at Hims & Hers, discussing how the company built an AI-native healthcare product and what it takes to succeed as a PM in regulated industries. Kaur walks through Hims & Hers' three-pillar healthcare model (diagnostics, treatments, care experience) and their new agentic consumer app that combines AI companions with real doctors in a single conversation thread. The conversation covers eval-driven development, the AI PM role, team workflows, and PM hiring fundamentals. It is most relevant to product managers, aspiring AI PMs, and anyone building AI products in regulated industries like healthcare or finance.

## Key insights
- **Healthcare AI is uniquely urgent** because the system is siloed, archaic, and broken — no single entity looks at a patient holistically. AI/LLMs are the first technology capable of connecting that fragmented system, which is why health is reportedly the #1 use case at OpenAI and Anthropic.
- **Hims & Hers' three-pillar model**: (1) Diagnostics — verticalized at-home blood testing and biomarker tracking; (2) Treatments — fully verticalized pharmacy and personalized medication dosing; (3) Care experience — AI companion + 1,000+ real providers in one seamless conversation.
- **Early product metrics**: 3x customer engagement and 80% of conversations resolved by the AI companion without human involvement, just months after launch of the new app.
- **The app is a two-tab experience**: a home screen "group chat" between the user, their AI companion, and their doctor — no context-switching, no copy-pasting from ChatGPT into a separate doctor portal.
- **Wearable integration as a data loop**: Hers weight loss members receive a free Bluetooth scale; it auto-syncs to the AI companion, which proactively messages patients if it detects plateauing or hit milestones.
- **Clinical protocols treated as code**: the CTO's philosophy — clinical guidelines are checked into a git repo just like code, and clinical team members are trained to write them in a format engineers and AI can consume.
- **LLM judge in production**: before any response is sent to a customer, a live LLM judge scores it, adding a real-time quality gate on top of offline eval-driven development.
- **Personalization rubric**: a PM-authored document codifying nine dimensions of companion interaction quality — contextual awareness (does it know your treatment plan, goals, journey?), clinical accuracy, and brand voice/warmth — used to move the companion from "clinical and cold" to genuinely personal.
- **Conversational guides pitfall**: early versions became overly deterministic ("if customer says X, respond with Y"), defeating the purpose of an LLM. The team learned to write guidelines, not scripts, to preserve the model's flexibility.
- **Wild West workflow philosophy**: no prescriptive tool mandates. Teams get access (Claude, etc.), a starting scaffold (PM OS and Team OS templates in GitHub), and are encouraged to discover and share their own workflows organically.
- **Specs in GitHub**: product specs are committed to git repos; on some teams these auto-generate PRs, compressing spec-to-code time to hours or minutes.
- **CPO-level shift**: Kaur's role has shifted from AI-pilling her own job to enabling teams to get leverage from AI — that's where the highest business impact is.
- **Prototypes before PRDs**: the team exchanges Claude-generated prototypes in Slack channels (including the founder) to rapidly iterate on direction, treating them as illustrative, not prescriptive.
- **AI PM vs. PM who uses AI**: an AI PM is someone actually building AI products (evals, protocols, conversational guides, model integration) — not just a PM who uses Claude to write docs. Anyone can become an AI PM, but the execution muscle looks fundamentally different.
- **PM hiring fundamentals (unchanged)**: (1) Product intuition, judgment, and taste; (2) High slope / high horsepower — fast pattern matching and intellectual sponge quality; (3) Ownership, agency, and drive. Tactics are being automated; these fundamentals are becoming more valuable, not less.
- **Regulated industry PM mindset**: legal and clinical partners are co-builders, not sign-offs. The best regulated-industry PMs read the law themselves, partner creatively with compliance, and treat those functions as embedded team members.
- **On AI PM title specialization**: Kaur is skeptical of over-specializing too early (AI Evals PM, AI Model PM, etc.) except at foundational model companies like Sarvam AI where the need is clearer. For application-layer companies, it's still too early.
- **Path to becoming an AI PM**: work at a company where AI is core to the product thesis; take internal bets; build hands-on side projects that go multiple layers deep (RAG, fine-tuning) rather than just consuming content.

## Use cases
- **Healthcare or fintech PMs** who want to understand how to build AI products within regulatory constraints without slowing velocity.
- **Consumer PMs** transitioning into AI PM roles who need to understand what actually changes (evals, conversational guides, protocols) versus what stays the same (judgment, taste, ownership).
- **CPOs and product leaders** figuring out how to roll out AI tooling across teams without prescriptive change management overhead.
- **Early-career PMs** who want to understand what hiring managers actually test for in 2025 and how to develop the right fundamentals.
- **Aspiring AI PMs** in non-AI companies who want a concrete upskilling path without leaving their job.
- **AI product teams** (PM + engineer + designer + domain expert) learning how to structure collaboration when building agentic products.
- **Anyone building an AI companion or agent** in a regulated domain who needs to balance clinical accuracy, personalization, and appropriate human oversight.
- **Teams designing eval pipelines** who want to understand the difference between offline eval-driven development and live production LLM judges.

## Patterns & frameworks

**Eval-Driven Development (EDD)**
Test → release → evaluate loop applied to AI products. Write evals grounded in clinical protocols, layer on additional rubrics (e.g., personalization), run them offline during development, then continuously monitor in production. At Hims & Hers, this is paired with a live LLM judge that scores responses before they reach users.

**Clinical Protocols as Code**
Clinical guidelines are written in a structured, engineer-readable format and checked into a git repo — versioned and updated like source code. Clinical team members learn to write in this format; PMs and engineers translate it into prompts, evals, and agent behavior.

**Three-Pillar Longitudinal Health Model**
(1) Diagnostics (blood testing, wearables, medical history) → (2) Personalized treatments (verticalized pharmacy, precision dosing) → (3) AI-powered care experience (companion + embedded doctors). Each pillar is verticalized end-to-end to close the data loop and enable true personalization.

**Personalization Rubric**
A PM-authored document across ~9 dimensions used to move an AI companion from clinical/cold to contextually warm: contextual awareness of user data, clinical synthesis accuracy, and brand voice/tone. Functions as a structured prompt engineering guide rather than a deterministic script.

**Conversational Guides (and their anti-pattern)**
Structured guidelines (not scripts) for how the AI companion should navigate specific conversation types (e.g., side-effect check-ins, plateau detection). The anti-pattern is over-specifying these into deterministic decision trees, which defeats the LLM's adaptive capability.

**Three-Ingredient AI Adoption Strategy**
(1) Give teams access to best-in-class tools; (2) Provide optional scaffolding (PM OS, Team OS templates in GitHub) to remove the cold start problem; (3) Stay non-prescriptive — let top performers discover what works and share it organically.

**PM Fundamentals Triangle (Hiring)**
Three durable hiring signals: (1) Product judgment and taste; (2) High slope / learning velocity; (3) Ownership and agency. Tactics are deprioritized because they are being automated. Used to distinguish PMs who will compound in value from those who plateau.

**Group Chat UX Pattern for Agentic Healthcare**
Single-threaded conversation UI where the AI companion and real doctors coexist in one chat. The agent handles most interactions autonomously; doctors are surfaced contextually with an AI-generated patient summary pre-loaded, then the agent resumes after the doctor responds. Eliminates the copy-paste-to-doctor workflow common today.