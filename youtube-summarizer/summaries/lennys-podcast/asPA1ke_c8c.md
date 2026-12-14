# A grounding conversation on what AI is not changing | Jeff Patton

Video ID: `asPA1ke_c8c`

## Summary
Jeff Patton, author of *User Story Mapping*, joins Lenny's podcast to discuss what is *not* changing in product development despite the AI wave. His central argument is that the foundations of good product thinking — understanding users, solving real problems, and measuring outcomes — are being neglected faster than ever because AI enables teams to build wrong things at unprecedented speed. The conversation covers product culture dysfunction, the output/outcome/impact distinction, story mapping, agile's misunderstood origins, and the persistent failure of organizations to do the basics. It is most relevant to product managers, product leaders, and founders who want a grounding perspective amid AI hype.

---

## Key insights

- **AI accelerates bad habits.** AI lets teams build the wrong thing faster. It doesn't validate whether something solves a real user problem or whether anyone actually uses what gets shipped.
- **The dancing bearware problem.** Vibe coders are excited that something was built at all — like a circus bear that dances — not because the software is actually good. The novelty of AI-generated code masks its lack of real value.
- **A real case study: 2.65 million users, product they hated.** A company axed internal staff, hired a consultancy to build with AI, shipped on time — and users hated the product. The teams had warned leadership for months they couldn't do it right; leadership overruled them, and AI made the bad decision faster.
- **Output vs. outcome vs. impact.** Output = what you built. Outcome = the benefit users get. Impact = the business benefit that follows *as a consequence* of helping users. Many teams track impact metrics (revenue, market share) while skipping the outcome layer entirely.
- **Most product managers are feature factory workers.** A large share of PMs have no real agency — they're told what to build, and not building it is a career-limiting move. This is a "third world product culture" that rarely gets discussed on high-profile podcasts featuring teams from Anthropic or OpenAI.
- **Two hallmarks of a good product team:** (1) They regularly spend time with the people who use their product and understand their problems deeply. (2) They actually measure whether what they ship makes a difference — not just business metrics, but whether the specific thing they built helped anyone.
- **The "enough" heuristic for customer research:** You're doing enough when you can predict problems before they appear in support tickets, and when customer insights meaningfully influence strategy. If you have to check your calendar to remember the last time you talked to a user, that's a problem. Weekly conversations are the floor.
- **Jeff himself violated his own principles.** He built his Claude story-mapping plugin without first talking to intended users — proving even 20+ years of teaching this doesn't make you immune to the hubris of thinking you already understand the problem.
- **The doctor vs. waiter metaphor.** A waiter's job is to bring you what you asked for. A doctor is obligated to focus on the actual medical outcome, not the prescription you requested. PMs need to operate more like doctors — accountable for outcomes, not just order fulfillment.
- **AI research tools don't replace direct observation.** One client used a "voice of the customer" AI agent to screen ideas against user reviews. But Claude doesn't feel what you feel watching a customer struggle with your product. The SOAP note framework (subjective + objective data combined) is the right model — relying on only one is effectively malpractice.
- **Agile's actual origin.** The Agile Manifesto was written at a Utah ski resort in 2001, primarily by consultants (15 of 17 signatories), which means it was designed around making clients happy and building fast — not building *valuable* things. The Maker's Manifesto is an attempt to correct this by centering value.
- **Waterfall was never what people think.** Winston Royce's original paper — the one that produced the waterfall diagram — immediately stated the sequential approach "invites failure." Subsequent pages showed feedback cycles and iteration. The original author's son still spends time debunking the myth. Agile and waterfall are both just names for patterns smart people were already doing.
- **Well-written user stories are largely a waste of time.** The Connextra format ("As a [user], I want [X] so that [Y]") was created by a company that has since abandoned it. The value of stories is the conversation and shared understanding they enable, not the written artifact. The vacation photo effect: a photo doesn't communicate your full experience, but it triggers the memory of the conversation you had. Write the story well enough to trigger recall, not to communicate perfectly.
- **Story mapping in one sentence:** Tell the story of how someone uses a feature, left to right, then break each step down vertically. The map reveals the smallest viable release and forces you to think before you build — something that takes minutes, not months.
- **Agents have the same shared understanding problems as humans.** Multiple agents working on the same codebase can each define a shared concept differently, creating the same misalignment problems that plague human teams. Story mapping applies to agentic workflows for the same reason it applies to human ones.
- **What makes a strong PM:** Deep care about the product and users, ability to lead and inspire without direct authority, genuine investment in business success, and strong collaboration skills. Tech skills are secondary — motivated people figure out the tools.

---

## Use cases

- **PMs stuck in feature factory environments** who want language and frameworks to push back on pure order-taking and advocate for outcome-focused work.
- **Founders and product leads using AI/vibe coding** who want a reality check on whether what they're building actually solves a real problem.
- **Teams preparing to ship a large release** who haven't yet validated whether users actually want or will use what's being built.
- **Product leaders trying to change their organization's culture** toward outcome thinking — and needing to understand why leadership support is non-negotiable.
- **Anyone building an AI-powered product** who is tempted to skip user research because synthesis tools feel like a sufficient substitute.
- **Teams writing user stories** who are frustrated with the Connextra format and want permission to do it differently.
- **Teams building multi-agent systems** who are running into coordination and consistency problems between agents — story mapping applies here too.
- **New product managers** learning how to earn trust and influence without direct authority over engineers or designers.
- **Experienced practitioners** who want a grounding conversation when AI hype makes it feel like everything has changed.

---

## Patterns & frameworks

**Output → Outcome → Impact**
A three-layer model for understanding value. Output is what you ship. Outcome is the measurable benefit users receive from using it (the "user benefit"). Impact is the business result that follows as a *lagging consequence* of delivering that outcome. Most organizations optimize for impact while skipping outcome entirely, which breaks the causal chain.

**The Doctor vs. Waiter Model**
A mental model for PM accountability. Waiters succeed by delivering what customers order. Doctors succeed by achieving the correct medical outcome, regardless of what the patient requests. PMs should behave like doctors: start from "where does it hurt," not "here's what I'll build." Applied to AI tools: an AI agent that synthesizes research is a tool, not a doctor — your judgment must remain in the loop.

**The SOAP Note Framework (applied to product)**
A clinical process: Subjective data (qualitative observations, user interviews, direct experience), Objective data (analytics, test results, usage metrics), Assessment (combining both), Plan (treatment/action with a feedback cycle). Relying on only subjective or only objective data is "medical malpractice." AI-generated research is objective-only; it needs to be paired with direct human observation.

**Story Mapping**
A technique for decomposing a large feature into small, buildable pieces by telling the story of how a user moves through it. Left to right = the narrative flow of steps. Top to bottom = decomposition into finer-grained alternatives (good / better / best). The output is a backlog ordered by value, with a natural "smallest viable release" visible as a horizontal slice. Used by writers (Vince Gilligan, David Lynch), adapted for software. Best started with a simple personal example (mapping your morning routine) before applying to a product.

**The Dancing Bearware Pattern**
Named by Alan Cooper. Software that impresses people simply because it exists and works at all — not because it's good. The bear is not a good dancer; you're just shocked it dances. Applied to vibe coding: excitement about the fact of AI-generated software replaces evaluation of its quality or usefulness.

**The Vacation Photo Effect**
Written artifacts (stories, tickets, documents) don't communicate fully on their own — they trigger memory of the conversations in which understanding was built. This is why well-written stories are less important than the collaborative discussion that creates them. Write just well enough to trigger recall in the people who were part of the conversation.

**The Waiter–Doctor Continuum**
A visual teaching tool Jeff uses with teams. Left side = waiter (brings what you ask for). Right side = doctor (diagnoses before prescribing). Most PMs operate closer to the waiter end. The goal is to shift right: build bedside manner, ask "where does it hurt," be accountable for outcomes rather than delivery.

**The Slow Software Movement**
Jeff's framing (from an old article) for the idea that spending time understanding a problem before building — even just minutes, not months — produces better outcomes than immediately hitting the keyboard. Not waterfall; not six-month planning cycles. Just enough deliberate thinking to know what you're building and why before you build it.