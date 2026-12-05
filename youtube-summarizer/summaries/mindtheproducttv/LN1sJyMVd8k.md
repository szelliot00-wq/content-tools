# Why Atlassian, Google, AWS and Zendesk Can’t Agree on AI Pricing

Video ID: `LN1sJyMVd8k`

## Summary
This episode of *Now Shipping* (Mind the Product) examines how four major B2B software companies — Atlassian, Google, AWS, and Zendesk — are each taking a different approach to pricing AI agents in roughly the same week of late 2024. The host uses Atlassian's launch of its new usage-based pricing layer as the central case study, dissecting three new meters (Rovo credits, automation steps, and AI agent resolutions) in detail. The core tension explored is whether outcome-based pricing (pay per result) is the most honest model for AI value, or whether it introduces unacceptable unpredictability and trust problems. The video is most relevant to product managers, pricing strategists, and product leaders at companies building or buying AI-powered SaaS products.

---

## Key insights

- **Four companies, four different pricing models released in roughly one week:**
  - **Atlassian**: Keeps seat-based subscriptions, adds usage meters on top
  - **Google**: Meters agent access to Workspace (Gmail, Drive, Docs, etc.) via MCP servers; free standard tier, paid scaled tier from April 1st; fewer than 1% of developers expected to exceed the free tier
  - **AWS (Amazon Q)**: Bundles AI document editing (Quick Docs, Sheets, Slides) at no extra cost — no new meter
  - **Zendesk**: Removes seat limits entirely, charges only for verified resolutions via an "outcome budget"

- **Atlassian's CEO Mike Cannon-Brookes previously criticized AI credits as "casino chips"** — opaque, hard to compare, and not feeling real while you spend them. Atlassian now sells credits itself, which the host frames as either a change of heart or a sign that the company found a way to make credits feel more transparent (published rate card + spending caps).

- **Atlassian's three new AI meters:**
  1. **Rovo credits**: Pooled per org, reset monthly, no rollover. Standard = 25 credits/user/month; Premium = 70; Enterprise = 150. A basic Rovo chat question costs ~10 credits (so Standard covers ~2.5 questions/user/month). "Think deeper" mode costs 65–86 credits. Overage = $0.01/credit ($10/1,000). Extra usage is **on by default**.
  2. **Automation steps**: Included with an allowance.
  3. **AI agent resolutions** (Customer Service Management): **Zero included**. $1 per resolution from the very first one. Default pay-as-you-go cap = 25,000 resolutions/month = **$25,000/month exposure** if no one changes the default.

- **Credits are also used when third-party AI tools (Claude, ChatGPT) query Atlassian via its MCP server.** Simple lookups are free; heavier cross-product queries cost 1–10 credits per call. The MCP server is becoming a "toll booth."

- **What counts as a resolution at Atlassian**: A conversation with the AI agent that ends without a human handoff and without creating a work item, judged as resolved by an **LLM judge** after 24 hours of silence. The verdict is permanent. No customer dispute mechanism was found in the documentation reviewed.

- **Intercom/Finn charges 99 cents per resolution** (vs. Atlassian's $1). Finn's pricing head noted outcome pricing builds trust because if the agent doesn't perform, the vendor earns less. Human resolutions cost roughly $10–$15 (per research firm Sakura), making $1 look favorable by comparison.

- **Bain research finding**: ~4 in 5 vendors introducing AI pricing chose capacity models (buckets with overages), not true usage-based pricing. Only ~10% of hybrid AI meters price on outcomes. Outcome pricing has found a home in customer support because a "resolved conversation" is observable and contractable — almost everywhere else it's hard to define.

- **Future Forum survey of 833 IT decision makers**: 42% prefer per-user pricing for built-in generative AI, 37% consumption-based, 21% outcome-based.

- **Resolution rate uncertainty is a real budgeting problem.** One community member reported 15–25% resolution rates; Finn claims 76% (as of June). That's a massive spread, and Finn even changed how it calculates resolution rates in the summer of 2024.

- **Bain categorizes Atlassian's Rovo credits as a "capacity model,"** not true usage-based pricing — the allowance scales per user and incentivizes seat upgrades (the Teamwork Collection gives up to 10x the credits of standalone Jira/Confluence). Credits are both a meter *and* an upsell mechanism.

- **The resolution meter is structurally different from Rovo credits**: credits come with a free allowance to learn from; resolutions start billing immediately with no cushion, and the judge is vendor-run with no appeals process.

- **If AI works well, seat-based pricing is self-defeating for vendors.** Jason Lemkin's example: if 10 agents do the work of 100 sales reps, you need 10 seats, not 100 — your best feature shrinks your revenue.

---

## Use cases

- **Product managers designing pricing for AI features** who need to decide what unit of value to charge for (seats, consumption, outcomes)
- **PMs at B2B SaaS companies considering adding AI agents** who need to understand the customer-facing cost implications before launch
- **Procurement and IT decision makers evaluating Atlassian, Zendesk, Google Workspace, or Amazon Q** who want a plain-language breakdown of what they'll actually be billed for
- **Customer support leaders evaluating AI resolution tools** who need to compare Atlassian CSM vs. Zendesk Unlimited vs. Finn/Intercom
- **Product leaders at companies building outcome-priced products** who need to think through dispute resolution, measurement, and trust
- **Finance and pricing teams** that need to understand why product needs a seat at the pricing table
- **Admins and operators rolling out Atlassian's AI features** who need to understand default settings, spending caps, and what happens when budgets run out

---

## Patterns & frameworks

**1. The Four Pricing Archetypes for AI Agents**
A comparative framework contrasting how vendors are answering "what is an agent worth?":
- *Meter the access* (Google) — charge for the agent's ability to reach data
- *Bundle it* (AWS) — no new charge, absorb the cost into existing plans
- *Remove seats, charge for results* (Zendesk) — unlimited seats + outcome budget
- *Keep seats, add meters on top* (Atlassian) — existing subscription plus usage layers

**2. The Seat Question Framework**
Three ways to answer "does an agent take a seat?":
- No — agents are meters, humans keep seats (Atlassian's current model)
- Yes — agents get their own license like a digital employee (flat but requires built-in limits)
- It depends — charge for the result (outcome pricing; most honest but hardest to execute)

**3. Capacity Model vs. True Usage-Based vs. Outcome Pricing (Bain's taxonomy)**
- *Capacity model*: a bucket of usage included with the subscription, overages billed after — preserves seat economics while adding a meter (Atlassian Rovo credits)
- *Consumption/usage-based*: pay per unit of compute or action
- *Outcome-based*: pay only when a defined result is verified — highest trust signal, hardest to operationalize outside of customer support

**4. The "Resolution Definition Audit" process (host's recommendation)**
A practical exercise for PMs:
1. Write one sentence defining what success looks like for your AI feature as if you were charging for it
2. Pull 10 recent runs your system counted as successes
3. Have a customer-facing person (e.g., support lead) review each — would the customer agree it was resolved?
4. The gap = your potential billing dispute rate before you send a single bill

**5. The Empty Wallet State design pattern**
A product design consideration: what happens when an AI budget runs out mid-interaction?
- Atlassian's choice: agent tells the customer it's raising a request, creates a work item
- Key questions: Does the customer lose their conversation context? Does the human who picks it up see what the AI already tried? What does your product do when nobody changes the default?

**6. The Shadow Bill concept**
Show customers a simulated bill based on their actual usage *before* charging goes live. Addresses the adoption barrier of cost unpredictability — some customers won't try a product they can't forecast, so a "pretend bill" can unlock trial without financial risk.

**7. The Vendor-as-Referee trust problem**
A skeptical lens for evaluating outcome pricing: when the vendor's own AI judges whether outcomes were achieved, with no customer dispute mechanism and no free allowance to learn from, the customer is asked to extend three layers of trust simultaneously — to the agent's performance, the judge's accuracy, and the vendor's fairness. Useful checklist for evaluating any outcome-priced product.