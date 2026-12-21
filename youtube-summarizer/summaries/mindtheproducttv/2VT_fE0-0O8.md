# Why you should stop gaming your metrics | Büşra Coşkuner (Product Leader, Coach & Trainer)

Video ID: `2VT_fE0-0O8`

## Summary
This episode of The Product Experience features Büşra Coşkuner (also known as "the Metrics Lady"), a product coach and trainer, discussing why metrics get gamed and how to use them more effectively. The core argument is that any metric can be gamed through a combination of Goodhart's Law, Campbell's Law, and the path of least resistance — and that the solution is to start with intention and outcomes before choosing measurements. Coşkuner presents a structured approach (Align, Identify, Measure) for defining metrics that actually reflect what a team is trying to achieve. The conversation is most relevant to product managers, product leaders, and anyone responsible for defining success metrics at the feature, product, or company level.

## Key insights
- **Any metric can be gamed** — this is not a character flaw but a structural inevitability driven by three forces: Goodhart's Law, Campbell's Law, and the path of least resistance.
- **Goodhart's Law**: "When a measure becomes a target, it ceases to be a good measure." Once a metric is the goal, people optimize for the metric, not the underlying reality.
- **Campbell's Law**: The more important a quantified measure is in social decision-making, the more likely it is to be manipulated.
- **Path of least resistance**: Teams default to metrics that are easy to track (not necessarily meaningful), or define metrics that are too simple and become vanity metrics.
- **Car rental cancellation example**: A team tasked with reducing cancellations discovered their system counted car swaps (a neutral/positive customer action) as cancellations. One team member suggested simply recalculating the metric — which would have hit the target without improving customer experience or business value at all.
- **Marketplace screw example**: A merchants team with a goal of "number of items uploaded" gamed it by uploading every individual screw type/size as a separate item, meeting the target while making the marketplace a laughingstock.
- **Hospital waiting time example (most dangerous)**: A manager reduced "patient waiting time" on paper by switching from the hold button to the mute button — hiding actual wait time from the system. The real wait time increased, the manager got promoted, and patient safety was potentially compromised.
- **Deming's quote is key**: "It's wrong to suppose that if you can't measure it, you can't manage it. That's a costly myth." — metrics are tools, not requirements for management.
- **Intention behind the metric matters more than the metric itself**: The metric should be the vehicle that measures the intention, not the goal itself.
- **Outcome-first measurement**: Start by understanding the higher-level goal, then identify the signals that indicate progress, then choose metrics that measure those signals.
- **Rule of thumb for number of metrics**: Use as few as possible to tell the story you need. If you have more than five metrics for one story, you likely have too many.
- **Quant tells you what is happening; qual tells you why.** Both are data.
- **Low data volume vs. high data volume** is a more useful distinction than B2B vs. B2C (e.g., Miro is B2B but has lots of data).
- **For zero-to-one products**, absolute numbers matter less than directional trends — e.g., consistent 20% month-over-month growth versus accelerating growth tells very different stories.
- **Quantifying qualitative data**: Use "X out of Y" thinking — e.g., if 6 out of 10 interviewees mention the same pain point, that's a signal. If the threshold is too low, don't proceed.
- **Health metrics vs. guardrail metrics**: While pursuing performance goals, certain metrics (margins, page load time, GMV) must not fall below a threshold — these act as guardrails or health indicators.
- **When your boss wants a vanity metric**: First, respectfully explain why it doesn't measure the underlying intention and suggest a better one. If that fails, build your own parallel metric set that actually guides your work, while still reporting the vanity metric. Be creative in connecting the two.
- **Auditing existing metrics**: Find whoever set them up, understand the original intention, then check whether the current metrics actually measure that intention. Delete metrics that no longer serve a purpose.
- **Google's Goals-Signals-Metrics (GSM) framework** is Coşkuner's top recommended starting point for anyone building metrics from scratch or auditing existing ones.

## Use cases
- A product manager joining a mature product and needing to evaluate whether existing dashboards and KPIs are tracking the right things.
- A team setting up metrics for a new feature or zero-to-one product with limited data.
- A product leader trying to align team-level metrics to company-level strategy across a portfolio.
- Anyone preparing for an executive presentation who needs to tell a coherent story with data rather than just showing a dashboard.
- A PM who is being asked by their manager to track a vanity metric and needs a strategy to push back or work around it.
- Teams running A/B experiments who want to ensure their experiment metrics reflect actual user behavior, not just instrumentation artifacts.
- Organizations transitioning from project-based to product-based ways of working who need to define outcome-oriented success criteria.
- Product managers in low-data or B2B environments who assume they cannot use quantitative metrics meaningfully.
- Anyone conducting user research who wants to quantify qualitative findings rigorously.

## Patterns & frameworks

**Goodhart's Law**
When a measure becomes a target, it ceases to be a good measure. The act of optimizing for a metric corrupts its signal value.

**Campbell's Law**
The more a quantitative measure is used for high-stakes social decisions, the more it will be distorted and corrupted. High-stakes metrics attract manipulation.

**Path of Least Resistance**
Teams gravitate toward metrics that are easy to instrument or already available, even if those metrics don't actually measure what matters. Also applies to defining metrics that are too simple and become vanity metrics.

**Outcome-First Measurement**
Before selecting any metric: (1) define the higher-level goal/intention, (2) identify the signals that would indicate progress toward that goal, (3) choose metrics that measure those signals. The metric is a vehicle for measuring intention — not the goal itself.

**Align, Identify, Measure (AIM)**
A three-step framework Coşkuner uses with teams:
- *Align*: Agree on who the product is for, what value it creates for customers and the business, and what success looks like.
- *Identify*: Determine which signals indicate you are progressing toward the goal.
- *Measure*: Select metrics that capture those signals, using as few as needed to tell the story.

**Goals-Signals-Metrics (GSM) — by Google**
A framework published alongside Google's HEART metrics:
- *Goal*: What are you trying to achieve? (Express it plainly, even if loosely.)
- *Signals*: What behaviors or observations would indicate you are moving toward the goal?
- *Metrics*: How do you quantify those signals?
Can be used forwards (building new metrics) or backwards (auditing existing ones by asking "what story is this metric telling, and is it a signal toward my goal?").

**HEART Metrics (Google)**
Referenced but not detailed — a framework for measuring user experience across five dimensions: Happiness, Engagement, Adoption, Retention, Task success. Works in conjunction with GSM.

**X out of Y Quantification (Lean Startup-inspired)**
A method for quantifying qualitative research: define a threshold (e.g., "8 out of 10 users must report X") before conducting interviews. If the threshold is not met, the signal is too weak to act on. Can be weighted by adding time or volume dimensions.

**Performance + Guardrail/Health Metric Model**
Metrics should tell a mixed story: (1) *Performance metrics* track progress toward the primary goal; (2) *Guardrail or health metrics* ensure critical business or product dimensions (margins, page load, GMV) do not degrade while pursuing that goal. These two types work together to give a complete picture of whether you are succeeding without breaking things.