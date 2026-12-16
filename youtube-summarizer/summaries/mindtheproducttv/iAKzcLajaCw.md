# Why you should stop gaming your metrics | Büşra Coşkuner (Product Leader, Coach & Trainer)

Video ID: `iAKzcLajaCw`

## Summary
This episode of The Product Experience features Büşra Coşkuner, a product coach and trainer specializing in metrics, discussing why metrics get gamed and how to use them productively. The core argument is that metrics are almost always eventually corrupted — by human nature, organizational incentives, and laziness — unless teams anchor them to clear intentions and desired outcomes first. Coşkuner presents a structured approach (Align → Identify → Measure) and the Goals-Signals-Metrics framework as antidotes to vanity metrics and gaming. The conversation is most relevant to product managers, product leaders, and anyone responsible for defining success metrics at the team, product, or company level.

---

## Key insights
- **Any metric can be gamed** — this is not a failure of individuals but a predictable outcome of three converging forces: Goodhart's Law, Campbell's Law, and the path of least resistance.
- **Goodhart's Law**: When a measure becomes a target, it ceases to be a good measure. Once you attach a goal to a number, people optimize the number, not the underlying reality.
- **Campbell's Law**: The more a quantified measure is used in social decision-making, the more likely it is to be manipulated.
- **Path of least resistance**: Teams default to metrics that are already tracked or easy to define, even when those metrics don't actually measure the intended outcome. This is the "bad foundation" that makes gaming inevitable.
- **The three phenomena compound**: Starting with bad metrics (path of least resistance) + Goodhart's Law + Campbell's Law = gaming is virtually guaranteed.
- **The car rental example**: A team tasked with reducing cancellations discovered that car swaps (a positive customer behavior) were counted as cancellations. A developer suggested simply redefining the calculation — which would hit the target while delivering zero customer or business value.
- **The marketplace screws example**: A merchants team with a goal of "number of items uploaded" gamed it by uploading every individual screw size as a separate product listing. They hit the target but damaged the marketplace's reputation.
- **The hospital example (most dangerous)**: A manager reduced "patient waiting time" on paper by instructing receptionists to press mute instead of hold — meaning staff would physically walk hallways to find doctors. The metric looked better; actual patient waiting time increased. The manager was promoted. This example illustrates how gaming metrics in high-stakes domains can cause real harm.
- **Intention matters more than the metric itself**: The metric should be a vehicle that measures the intention behind it — not the goal itself.
- **Outcome-first measurement**: Start by understanding what you're trying to achieve (the "why"), then identify the signals that indicate progress toward that outcome, then choose metrics that measure those signals.
- **Deming's insight**: "It's wrong to suppose that if you can't measure it, you can't manage it" — a reminder that not everything important is quantifiable, and over-reliance on metrics can be costly.
- **Auditing existing metrics**: When joining a mature product, find the people who set up the original metrics and understand their intention. If the intention can't be recovered, derive it yourself from the product's purpose and check whether current metrics actually measure it.
- **Experimentation backlogs as clues**: Old A/B test metrics that were never removed are a common source of metric clutter. Auditing them helps teams decide what to keep or delete.
- **Rule of thumb on quantity**: Use as few metrics as possible to tell the story you need. If you need more than five metrics for one story, you likely have a problem.
- **Performance + guardrail metrics**: A healthy metric suite includes both performance metrics (what you're trying to achieve) and guardrail/health metrics (what must not break — e.g., page load time, GMV, margins).
- **Quant vs. qual**: Quantitative data tells you *what* is happening; qualitative data tells you *why*. Both are equally valid forms of data.
- **Low data vs. high data environments**: The B2B/B2C distinction is less useful than asking whether you're in a low- or high-data-volume environment. Zero-to-one products require directional thinking (trends, not absolutes) and qualitative quantification.
- **Quantifying qualitative findings**: Use "X out of Y" thinking — e.g., if 6 out of 10 interviewees mention a pain point, that's a signal. If 10 out of 10 do, it's strong. Add volume or time thresholds for more precision.
- **When your boss wants a vanity metric**: If they're open to input, respectfully explain why the metric doesn't measure the right intention and suggest an alternative. If not, track the vanity metric to satisfy them and build your own parallel metric set that actually guides your work.
- **Bubble strategy**: If there's no good metric mandated from above, create your own internal metric set that genuinely informs your decisions — then find a creative way to connect it to whatever you're required to report.
- **Working backwards from existing metrics**: If you have metrics already, ask: what story is this metric telling me? Is that story a signal of progress toward my goal? This reverse-engineering is a quick diagnostic tool.

---

## Use cases
- A PM joining a team with an established dashboard who wants to audit whether the metrics are actually meaningful.
- A product team setting up success metrics for a new feature or initiative from scratch.
- A team in a zero-to-one (early-stage) product environment with little data who need to make directional decisions.
- A product leader trying to align team-level metrics with company-level strategy across a portfolio.
- A PM navigating a manager or executive who insists on tracking a vanity metric.
- Teams in regulated or high-stakes domains (healthcare, finance) where metric gaming carries real-world risk.
- Anyone running user interviews or qualitative research who wants to treat qualitative findings as measurable data.
- A team doing impact mapping sessions who want to validate whether their chosen metric actually reflects the intended outcome.
- A product organization transitioning from project-based to product-based ways of working.

---

## Patterns & frameworks

**Goodhart's Law**
When a measure becomes a target, it ceases to be a good measure. Use it as a warning signal: any time a metric is attached to an incentive or a performance goal, start asking whether people will optimize the metric rather than the underlying behavior.

**Campbell's Law**
The more socially important a quantified measure, the more likely it is to be manipulated. Applies especially to company-wide OKRs, executive dashboards, and metrics tied to promotions or bonuses.

**Path of Least Resistance**
Teams gravitate toward metrics that are already available or easy to define, even when those metrics don't actually reflect the intended outcome. This is the foundational failure that makes the other two laws worse.

**Outcome-First Measurement**
Start with the "why" (the goal or intention), then identify the signals that indicate progress toward it, then define the metrics that measure those signals. The metric is the vehicle, not the destination.

**AIM Framework: Align → Identify → Measure**
1. *Align*: Agree on the goal — who is the target user, what value does the product create for them and for the business?
2. *Identify*: Identify the behavioral signals that indicate you are progressing toward the goal.
3. *Measure*: Choose metrics that measure those signals.

**Goals-Signals-Metrics (GSM) — Google Framework**
Originally published alongside Google's HEART metrics framework:
1. *Goal*: Express the goal in plain language (can be aspirational).
2. *Signals*: Identify observable behaviors or outcomes that indicate progress toward the goal.
3. *Metrics*: Define specific, measurable values that capture those signals.
Useful both forward (starting from scratch) and backward (auditing existing metrics to see if they map to a meaningful signal and goal).

**X out of Y (Qualitative Quantification)**
A lean-startup-inspired method for making qualitative research measurable. Define a threshold before conducting research (e.g., "if 7 out of 10 users mention this pain point, it's worth addressing"). Optionally add time or volume dimensions to increase specificity.

**Performance + Guardrail/Health Metrics**
Every metric suite should contain two types: performance metrics (what you are actively trying to improve) and guardrail or health metrics (constraints that must not be violated while you pursue improvement — e.g., page load time, margins, GMV). Without guardrails, optimizing one metric can silently break something else.