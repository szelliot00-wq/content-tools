# AI News roundup: Google Unbundles AI Training, AWS Launches Agent Docs, Atlassian Starts Billing

Video ID: `9itCsf4gLI0`

## Summary
This is a weekly AI news roundup for product managers, hosted by Mike Belsito for Mind the Product's "Now Shipping" show. It covers three stories from the week: Google unbundling AI training consent from search history, AWS launching a collaborative agent workspace suite, and Atlassian beginning to charge for its AI features. Each story is examined not just as news but as a product design or pricing lesson. The audience is product people building AI-powered products.

## Key insights
- **Google's training opt-out change**: Google now lets users keep their search/maps/shopping history active while opting out of AI model training — previously, opting out meant losing history entirely, which Gizmodo called "holding your search history hostage."
- **Defaults are the real policy**: Google still hasn't announced whether the new opt-out setting will be on or off by default. A Surfshark study found 8 of the 10 most popular social platforms enable AI training by default.
- **Google's original design was a dark pattern**: Bundling a data grab with a feature people value (saved history) makes opting out feel like a punishment — a pattern worth scrutinizing in your own products.
- **AWS Quick Docs/Sheets/Slides**: Amazon launched an AI-native office suite where agents work alongside humans in the same file — with tracked edits, cursor visibility, comments, and source-linked suggestions. Quick Docs previews this month; Sheets and Slides follow in January.
- **Agent provenance as a trust signal**: AWS's design frames agents as colleagues — their changes are visible, traceable, and rejectable in one click. The core design insight is that trustworthy agents show their work.
- **Amazon's troubled history in office tools**: AWS previously launched Work Docs, which failed and was shut down. Microsoft Copilot and Google Gemini are already embedded in incumbent tools.
- **Atlassian's AI billing starts December 3rd**: Most Jira and Confluence AI features now consume "Rovo credits" — each plan gets a monthly per-user allowance, overages cost $0.01/credit, and unused credits don't roll over.
- **Outcome-based pricing in customer service**: Atlassian charges $1 per AI-resolved customer support ticket (no free allowance), but only when the agent handles the request end-to-end with no human handoff.
- **Outcome pricing is rare**: Bain research found only ~1 in 10 software companies adding AI charge for outcomes; the rest charge for effort (credits/tokens) or output (a drafted reply).
- **Outcome pricing shifts risk to the vendor**: Charging per credit puts risk on the customer; charging per resolution puts risk on the vendor — a meaningful distinction for trust and alignment.
- **The "resolved" definition problem**: When the vendor counts resolutions, they have an incentive to count generously. A frustrated customer who gives up and disengages can look identical to a successfully helped one if you're not measuring the difference.

## Use cases
- **Product managers deciding on AI feature pricing models** — effort vs. output vs. outcome, and understanding the trust and risk implications of each.
- **Teams designing AI agents that work on user-owned content** — deciding how to make agent actions visible, reversible, and auditable.
- **Product teams using AI training data from user activity** — evaluating whether their consent mechanisms are genuine or dark patterns.
- **B2B SaaS companies considering usage-based billing for AI** — understanding how to define, measure, and defend what counts as a successful outcome.
- **Customer support product teams** — evaluating outcome-based pricing for AI resolution and how to protect against gaming or misclassification.
- **Privacy/policy-aware product designers** — auditing defaults on data collection and AI training opt-ins.

## Patterns & frameworks

**The Dark Pattern Data Grab**
Bundling a data collection mechanism with a feature users want (e.g., saved history) so that opting out requires giving up the feature. The fix is unbundling consent from functionality — but that only works if the resulting default is honest.

**Agent-as-Colleague Design Pattern**
AWS's approach to surfacing agent activity: tracked changes, visible cursors, inline comments, and source-linked suggestions. The principle is that agents should behave like a reviewable collaborator, not a black box. Trust is earned through transparency and one-click rejectability, not raw capability.

**The Bain Pricing Typology (Effort / Output / Outcome)**
Three tiers of AI pricing:
- *Effort*: charge per token/credit — customer bears the risk if results are bad.
- *Output*: charge per generated artifact (a reply, a draft) — vendor delivers something, quality is not guaranteed.
- *Outcome*: charge per verified result (a resolved ticket) — vendor carries the risk if the work fails.
Outcome pricing is the most trust-aligned but requires a clear, auditable definition of success.

**The "Who Counts the Outcome?" Risk**
When a vendor both delivers and measures outcomes, they have a structural incentive to count generously. Good outcome-based pricing requires the customer to have visibility into — and ideally control over — what qualifies as success.