# Stop Scheduling Calls. Build a Loop That Books Them

Video ID: `k7bTg1mmwUA`

## Summary
Avinash Zelenko, a senior PM at Atlassian, demonstrates an end-to-end agentified customer feedback loop built entirely on existing Atlassian tools (Jira, Confluence, Loom, Automation, Slack). The core argument is that PMs can go from a handful of customer conversations per month to a continuous, calendar-filling stream by automating all the low-value, repeatable tasks — outreach, scheduling, note-taking, summarization, and distribution — while reserving their human presence for the actual conversation. The system uses deterministic automation rules as scaffolding and drops AI agents in only where fuzzy reasoning is needed. The video is most relevant to product managers, researchers, and cross-functional teams who want structured, scalable customer insight without the manual overhead.

---

## Key insights
- **The feedback abyss problem:** Most companies collect in-product feedback (e.g., via Jira feedback collectors) but never close the loop — customers expect nothing back, and the bar for delighting them is extremely low.
- **Two automation rules drive the entire loop:** Rule 1 sends a personalized follow-up email with a direct calendar link the moment feedback is submitted. Rule 2 fires after a customer call ends, runs an AI agent on the Loom transcript, and posts a structured summary to Slack.
- **Volume control is built in:** PM controls throughput by simply opening or closing calendar availability — no code changes needed. Can throttle to 2–3 hours/week or open it up during heavy discovery phases.
- **Human tone is non-negotiable in the outreach email:** The email should feel personal and casual, reference the product by name, use the PM's real name, and avoid anything that reads as automated. The goal is to honor the customer's time — they stopped their workday to leave feedback.
- **Loom auto-records all meetings** and auto-generates a Confluence page (private by default) with recap, action items, and a link to the recording. This creates permanent, searchable company knowledge rather than ephemeral Slack messages.
- **AI agent prompt engineering is iterative:** The transcript insights reporter prompt includes meeting metadata, desired structure, example output, and is refined continuously based on team feedback. Human-in-the-loop review before Slack distribution is encouraged.
- **Slack as the distribution layer:** Summaries are posted to an open channel of 218+ people across departments. The automation can use Atlassian's Teamwork Graph to @-mention the specific engineers or designers who own the relevant product area.
- **Periodic aggregation rule runs every 2 days at 9am:** A scheduled agent scans all feedback from a specified Jira project, generates a thematic summary (positive vs. negative percentages, hyperlinked Jira items), and distributes it to a broad Slack channel — no human intervention required.
- **The workflow scaled to 12+ departments:** What started as a PM solving a personal problem spread to design (customer research recruiting), customer research teams, project management, and even HR (candidate tracking pipelines).
- **"Frontloading content hygiene" is Avinash's most bullish concept:** Atlassian is building space-level instructions in Confluence (analogous to an agent's `.md` file) that are auto-generated from the Teamwork Graph. Any agent writing into a space must conform to those instructions — enforcing uniform labeling, structure, and policies without asking humans to maintain them.
- **Permissions and trust are the biggest blockers to enterprise AI adoption** — not capability, not willingness, not privacy. Until organizations can reliably control what agents access and share, adoption at scale will stall.
- **PM judgment is more critical now, not less:** Because you can build almost anything, the prioritization surface is effectively infinite. Deep customer understanding becomes the differentiator for making the right calls.
- **Atlassian introduced an "AI fluency interview"** as a pilot — focusing on judgment + curiosity + how candidates help teammates work better with AI, rather than live prompting exercises (which they found awkward and unhelpful).
- **Avinash recommends:** Akash G's podcast, Lenny's Podcast, and Ruben Hassid (for deep Claude/AI content) as top learning resources.

---

## Use cases
- **PMs with high feedback volume** who can't manually triage, follow up, or synthesize customer comments at scale.
- **Product teams running continuous discovery** who want a consistent stream of customer calls without the scheduling overhead.
- **Cross-functional teams** (design, engineering, customer success) who need shared visibility into real-time customer sentiment.
- **Organizations using Atlassian tools** (Jira, Confluence, Loom) who want to connect their existing stack into an agentic workflow without building custom infrastructure.
- **UX researchers** recruiting participants — the same loop works for sourcing research candidates from product feedback.
- **HR and recruiting teams** who want an automated candidate-tracking and outreach pipeline.
- **Program managers** coordinating multiple teams who need periodic, auto-generated customer sentiment reports to keep everyone aligned.
- **PMs preparing for Atlassian interviews** who need to demonstrate AI fluency through judgment and collaborative uplift, not just tool use.

---

## Patterns & frameworks

**The Agentified Customer Feedback Loop**
A two-rule automation system: Rule 1 auto-sends a human-feeling email with a calendar link on every new feedback submission. Rule 2 fires post-call, runs an AI agent on the transcript, and distributes a structured Slack summary. The pattern separates deterministic scaffolding (triggers, routing, delivery) from agentic reasoning (summarization, theme extraction, mention targeting).

**Deterministic + Agentic Hybrid**
Use automation/workflow rules for repeatable, predictable steps (triggers, conditions, routing). Insert AI agents only at the "fuzzy reasoning" points (synthesizing a transcript, extracting themes, identifying relevant stakeholders). This keeps the system reliable and auditable while still leveraging LLM flexibility where it matters.

**Calendar-as-Throttle**
Instead of building complex filtering logic to manage call volume, the PM controls throughput by adjusting calendar availability. Open calendar = high volume; restricted calendar = low volume. Simple, transparent, and immediately reversible.

**Frontloading Content Hygiene**
Rather than chasing teams to update stale Confluence pages after the fact, embed space-level instructions (auto-generated from the Teamwork Graph) that any agent writing into the space must conform to. Enforces uniform structure, labeling, and policy at creation time — not cleanup time.

**Boring Work as Leverage**
All the "boring," repeatable tasks (outreach, scheduling, note-taking, summarization, distribution) are the highest-ROI automation targets because they currently consume the most time and are most likely to cause PMs to skip customer discovery entirely. Automating them frees the human for the irreplaceable part: presence, empathy, and relationship-building.

**Open Company, No B.S. (Atlassian core value applied to customer work)**
Share calendar links directly instead of gating access behind forms. Post customer call summaries to open Slack channels. Invite customers into Slack Connect or Confluence spaces for ongoing collaboration. Treat the first call as the start of a relationship, not a one-time data extraction event.

**PM Judgment as the Scaling Constraint**
As AI lowers the cost of building, the bottleneck shifts entirely to deciding what to build. Deep, continuous customer understanding (enabled by this loop) is what sharpens that judgment. The framework inverts the usual assumption: more AI capability means more, not less, need for human product sense.