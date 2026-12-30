# Best of 2026: Fundamentals, unbuilding and the new way teams build

Video ID: `lnY2BE-ECtI`

## Summary
This "Best of 2026" episode of *The Product Experience* (hosted by Randy Silver) compiles highlights from four guests across the year, united by a common thread: the fundamentals of product thinking still matter, even as AI is radically reshaping how teams build. The episode covers financial framing for roadmap prioritization (Rich Mironov), iterative delivery under public scrutiny (Ayushi Roy), the psychology of developer productivity (Dr. Cat Hicks), and AI-native team structure (Rags Vadali). It is most relevant to product managers, engineering leaders, and anyone navigating the intersection of AI tooling and team organization.

## Key insights
- **Money language beats product language in executive rooms.** Rich Mironov argues that roadmap decisions should be framed in revenue terms (e.g., "this swim lane is worth $10–20M in reduced churn") rather than technical details. Executives think and decide in order-of-magnitude dollar ranges, not sprint tickets.
- **Order-of-magnitude estimation is good enough.** Mironov's "counting the digits" approach: a $50K idea and a $50M idea look different at a glance. Precision is a distraction — rough sizing (4-digit vs. 6-digit vs. 8-digit opportunity) is sufficient to make strategic cuts.
- **The "or principle" vs. the "and principle."** Executives default to wanting everything ("and company"). Product leaders must hold the line: doing one thing means not doing another. Mironov recounts a CEO explicitly calling his team an "or company" as a criticism — but that clarity was actually useful.
- **Turning roadmap defense into a business negotiation.** When a sales rep wants to blow up the roadmap for a single deal, the response should be: "This swim lane is worth $2.5–5M per quarter. If you want to delay it, who is committing to that revenue instead?" This reframes product decisions as business trade-offs with accountability.
- **Thin-slicing in the public sector requires political cover, not just technical cleverness.** Ayushi Roy's work on the IRS Direct File program shows that iterative delivery in a public, congressional-scrutiny context requires building *internal sponsorship* and *safe failure environments*, not just scoping the MVP correctly.
- **The IRS Direct File rollout started internally.** Rolling out first to IRS employees built internal buy-in across a massive, politically complex agency — a move that is often taken for granted in the private sector but is a genuine strategic choice in government.
- **Slicing by tax scenario complexity (not income bracket) was a key design decision.** This allowed Americans across all income levels to use the tool early, generating broad public support and media coverage, rather than appearing to serve only one demographic group.
- **"Unbuilding" is a legitimate and underrated product strategy.** When Ayushi Roy's team at 18F discovered 14 overlapping systems at the Children's Health Insurance Program (CHIP), they proposed eliminating 10 systems instead of building an 15th. This reduced vendor costs, reduced reporting burden on states, and better served the actual mission.
- **A good PM interview question:** "What's something you built that you wish you never had?" — surfaces candidates who understand that building is not always the answer.
- **The "brains in jars" mental model is a costly illusion.** Dr. Cat Hicks describes the dominant (and wrong) model of software development: developers as interchangeable, isolated cognitive units producing output. This model ignores collaboration, mentorship, error correction, and social dynamics that are essential to real software work.
- **Developer productivity is highly variable — within individuals, not just between them.** Hicks's study across 216 companies and 11,000+ developers found that the same developer looks fast some weeks and slow others. The "10x developer" framing is not stable over time. Most productivity variation lives in the *environment*, not the individual.
- **Organizations waste resources trying to sort "fast" vs. "slow" developers.** Because individual speed is not stable, this classification is misleading. Leaders should instead focus on reducing environmental friction: are people working on the wrong thing? Is the work itself slow by nature (e.g., on the edge of known territory)?
- **We need social work in tech but don't reward it.** Hicks identifies a contradiction: orgs rely on collaboration and mentoring but don't promote people for it. This destroys trust and reinforces the "cold = smart" stereotype that burns people out.
- **Rags Vadali's team has inverted the traditional PM → Design → Engineering flow.** At Floto.ai, they start with the problem, hand it directly to engineers who build a prototype on the actual codebase, and then the PM and designer shape the experience *around* what the engineers show is possible — reversing the traditional order.
- **AI coding tools have made PMs and designers the bottleneck.** Vadali found that engineers using tools like Claude Code were building so fast that the PM/design process couldn't keep pace with weekly sprints. Inverting the process removed that bottleneck.
- **A single engineer can now own and build an entire product.** With AI coding assistants, Floto runs three parallel product workstreams with three engineers. Engineers rarely collaborate with each other — each runs their own parallel AI agents.
- **50–60% of what Floto builds gets thrown away.** Vadali says this is deliberate and low-ego. Rapid experimentation with high discard rates replaces the traditional cost of speccing and building something "right" upfront. This would have been culturally impossible in most traditional engineering orgs.
- **The product layer is now the experience layer on top of an agent.** For agentic products, Vadali argues the real design challenge is not UI — it is defining what experience users should have of a system whose underlying capabilities are determined by an AI agent. You have to know what the agent can do before you can design that experience.
- **This pace of building creates risks at scale.** Vadali acknowledges the model doesn't easily scale beyond a small team, and observes that large orgs (Google, Meta, Roblox) are adapting (e.g., designers expected to ship code at Roblox) but risk degrading end-user experience by pushing too fast with too many contributors.

## Use cases
- **Product managers making roadmap arguments to executives or sales** who keep inserting last-minute requests that displace planned work.
- **Product leaders trying to build a shared prioritization language** across engineering, sales, finance, and marketing.
- **Civic technologists or government PMs** delivering iterative products under public scrutiny, congressional oversight, or with legacy-system complexity.
- **Product teams evaluating whether to build a new system** when legacy or duplicative systems may already exist.
- **Engineering leaders or HR partners assessing developer performance** who want to move away from "fast vs. slow developer" categorizations.
- **Team leads or managers** trying to understand why high-performing developers burn out or stop learning out loud.
- **Founders or small-team product leads** at AI-native startups figuring out how to structure a build process when AI coding tools have changed the speed and nature of engineering work.
- **PMs interviewing candidates** who want to test for judgment about when *not* to build.
- **Organizations adopting AI coding tools** who need to rethink the PM/design/engineering workflow rather than just layering new tools onto old processes.

## Patterns & frameworks

**Counting the Digits (Rich Mironov)**
A rough order-of-magnitude revenue sizing method. Classify every roadmap initiative as a 3-digit (~$1K), 4-digit (~$10K), 5-digit (~$100K), 6-digit (~$1M), 7-digit (~$10M), or 8-digit (~$100M) annual opportunity. Use this as a gross sort to eliminate the bottom tiers from executive discussion entirely, then focus debate on the remaining top-tier items. Precision within a tier is not the goal — separating tiers is.

**Money Stories on the Roadmap (Rich Mironov)**
Attach revenue stories (not just feature descriptions) to roadmap swim lanes. Each lane gets an estimated dollar range tied to a specific business outcome (e.g., "reduces churn by 5–10% = $10–20M/year"). When someone wants to disrupt that lane, the conversation becomes: "Who will commit to the equivalent revenue?" Turns product defense into a business negotiation with shared accountability.

**The Or Principle (Rich Mironov)**
A discipline for resource-constrained environments: doing X means not doing Y. Explicitly naming the trade-off ("we can do this *or* that") forces decision-makers to confront real constraints rather than treating the roadmap as infinitely expandable.

**Thin-Slicing with Political Architecture (Ayushi Roy)**
In high-scrutiny environments, MVP scoping is not just a technical decision — it must be designed to (1) build internal sponsorship, (2) create safe conditions for public failure, and (3) preserve political support for future iterations. The IRS rollout model: internal → complexity-scoped → broader public, with executive cover maintained at each stage.

**Unbuilding as a Product Strategy (Ayushi Roy)**
Before proposing a new system, map existing systems serving the same need. If duplication exists, propose elimination rather than addition. Measure success by what was removed (vendor contracts, reporting burden, system count) not just what was built.

**Brains in Jars (Dr. Cat Hicks)**
A named anti-pattern: treating software development as isolated individual cognition, ignoring the collaborative, social, and environmental factors that actually drive output. Used as a diagnostic: when a team or leader is stuck in this model, they misattribute slow delivery to individual performance rather than environmental friction.

**Inverted Build Process (Rags Vadali)**
Instead of PM → Design → Engineering, the flow is: Problem statement → Engineering prototype (on real codebase) → PM/Design shapes experience → Engineering polishes. The engineer's prototype defines the possibility space; the PM works within it rather than specifying ahead of it. Suited to AI-native or agentic product development where capabilities change faster than traditional spec cycles can track.

**Parallel Product Workstreams with AI Coding Tools**
Small teams (3 engineers) each own and build entire product workstreams independently using AI coding assistants (Claude Code, Cursor, etc.). Engineers are not collaborating on shared code — each runs parallel AI agents. PMs hold context across multiple parallel streams. Requires high discard tolerance (50–60% thrown away) and low organizational ego around wasted builds.