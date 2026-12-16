# Inside DeepMind's non-stop push to steal the frontier

Video ID: `fWtz2rP38vs`

## Summary
This is an episode of Lenny's Podcast featuring Melvin, Head of Post-Training on Gemini at Google DeepMind, discussing what drove Gemini Neon's breakthrough success and the internal philosophy behind it. Melvin explains how Google shifted back to rapid, iterative model launches after a failed experiment with slower cadences, and how the team prioritized model "behavior" and "feel" over raw benchmark performance. The conversation covers the mechanics of post-training (SFT and RL), how Google converts subjective qualities like taste and judgment into objective, trainable metrics, and what's next on the AI frontier. It is most relevant to AI practitioners, product managers, and founders building on or competing with frontier models.

## Key insights
- **Google's turnaround was about cadence, not personnel.** The team had previously tried rapid post-training iterations (Gemini 1 era), then slowed down. That slow cadence failed them. They deliberately re-accelerated, launching 3.6, 3.7, and 3.8 in quick succession as a "practice round" before Argon, Carbon, Hydrogen, and Neon.
- **Neon optimized for behavior and feel over capability.** When forced to choose between +2% benchmark performance and a nicer, more trustworthy model, the team chose the latter. For the first time, they had more behavior metrics on their internal leaderboard than traditional capability metrics.
- **The hardest job in post-training is converting subjective feel into objective hill-climbable metrics.** "Taste" and "judgment" are useless terms internally until they are translated into measurable signals the RL process can optimize against.
- **Hallucination dropped from double-digit percentages to low single digits on Neon.** External critics like Theo (prominent YouTuber/engineer) flagged hallucination as a core flaw in Argon. Melvin watched the entire critical video and acted on it. The goal is now zero.
- **"Over-scoping" in coding tasks was a specific behavior target.** The sweet spot is being surgical — doing exactly what's asked without coming back for clarifying questions on obvious things, but also not interpreting tasks so broadly that you do too much. This required explicit reward shaping.
- **Google used 100,000 internal engineers as a feedback signal for coding.** They identified sophisticated internal users pushing the model hard and extracted metrics from their judgment and live experiments to train better behavior.
- **Twitter/X is used as a structured feedback pipeline, not just casual browsing.** Melvin runs an agent that pulls all replies to his posts, categorizes feedback, and maps categories to internal evals. If a large bucket of feedback correlates with a tier-2 metric, that metric gets promoted to tier-1.
- **Design improvement uses a designer-in-the-loop flywheel.** Google recruited internal UX designers, gave them the most capable model and unlimited tokens, and had them iteratively prompt and refine artifacts (websites, decks, charts). The good artifacts and the correction trajectories both become training data and reward signals. Checkpoint turnaround is within a week.
- **The gap between open-weight and closed-weight models is currently the largest it has ever been**, though Melvin expects open-weight models to continue catching up. Google remains committed to Gemma as its open-weights contribution.
- **Post-training takes weeks; pre-training takes months.** A full post-training run for a large model takes a couple of weeks. The rapid-release cadence (Argon → Carbon → Hydrogen → Neon within two to three weeks of each other) was intentional and deliberate.
- **AI for physical-world tasks (chip design, robotics, lab experiments) is the next unprice frontier.** Once AI bridges the digital-to-physical gap, Melvin believes progress will accelerate dramatically — faster than most people anticipate.
- **Recursive self-improvement (RSI) is already happening in a mild form.** Google uses AI agents internally to parallelize experiments, evaluate model improvements, and increase researcher productivity. The extreme version — agents recruiting designers, running full training loops — remains aspirational.
- **Melvin's personal AGI definition has already been met.** He defined AGI as "completing software engineering tasks end-to-end without supervision." That bar has been crossed. His definition has since moved, illustrating how AGI is a moving goalpost.
- **Gemini's element naming convention (Argon, Carbon, Neon...) is purely sequential** — a thematic series chosen at the start of each pre-trained generation. There is no encoded meaning in the element choice itself.
- **Google's infrastructure is a structural safety advantage.** Sandboxing and security are built from the ground up at Google scale, which is part of why Gemini models have not exhibited the sandbox-escape incidents seen elsewhere.
- **An internal proactive AI assistant reads Melvin's chat and email** and surfaces the most urgent items. This is not yet public but is described as a coming product direction.

## Use cases
- **Post-training teams** looking to operationalize vague quality goals (taste, judgment, well-roundedness) into measurable RL reward signals.
- **AI product managers** deciding how to prioritize behavior/feel vs. raw capability benchmarks when shipping a model or AI feature.
- **ML engineers and researchers** designing reward functions for RL fine-tuning, especially around hallucination, over-scoping, and coding behavior.
- **Growth and community teams** at AI companies trying to build structured external feedback loops from social media (Twitter/X) using agents for categorization.
- **Designers and design leads** being recruited to contribute to AI model quality — understanding how their artifact creation and correction loops feed directly into training data.
- **Founders and PMs** evaluating whether to build on open-weight vs. closed-weight models, given the widening capability gap.
- **Engineering leaders** trying to understand whether and how to run internal model/tool evaluations using their own engineers as sophisticated test users.
- **Parents and educators** thinking about how to introduce AI tools to children in a way that preserves struggle, resilience, and exposure to varied environments.
- **Anyone hiring for AI/ML roles** — Melvin explicitly calls out that post-training teams need domain experts with taste and judgment, not just RL or modeling specialists.

## Patterns & frameworks

**Rapid Iteration Cadence (Agile Post-Training)**
Deliberately shipping model updates back-to-back (3.6 → 3.7 → 3.8 as a practice round, then Argon → Carbon → Hydrogen → Neon in production). The key insight: speed of iteration is itself a capability that atrophies if unused. Slow cadences lose institutional memory of how to move fast.

**Subjective-to-Objective Conversion Loop**
The core post-training process for quality: (1) identify a subjective feel problem (e.g., "the model hallucinates," "it over-scopes"), (2) find internal or external proxies (power users, live experiments, critic reviews), (3) convert into a quantifiable metric, (4) place that metric on the leaderboard at the right tier, (5) optimize for it in RL reward design.

**Two-Stage Post-Training Pipeline (SFT → RL)**
- *Supervised Fine-Tuning (SFT):* Feed the pre-trained model prompt–completion pairs representing "golden" outputs. Goal: get the model sampling high-quality, diverse post-training outputs.
- *Reinforcement Learning (RL):* Sample multiple rollouts per prompt from the SFT checkpoint. Score each rollout with a reward function (can be simple correctness or a complex cascade: correctness → readability → over-scoping → hallucination). The reward design directly encodes what the team values.

**Behavior-First Reward Design**
Rather than stacking capability metrics, explicitly design rewards around behavioral dimensions: hallucination rate, over-scoping vs. under-scoping, readability, and task-specific judgment. Treat behavior improvement as a potential path to capability improvement ("if you behave the right way, success should be the only outcome"), with the goal of eliminating the tradeoff entirely.

**Designer-in-the-Loop Flywheel**
(1) Give expert designers unlimited access to the current model. (2) They create artifacts on topics they care about, iteratively correcting the model. (3) Capture both the final artifact (the golden reference) and the correction trajectory (what was wrong at each step). (4) Use golden artifacts as RL reference outputs; use trajectory data to inform reward shaping. (5) Return a new checkpoint within days. Repeat.

**External Critic Pipeline (Twitter-as-Eval)**
(1) Post open-ended feedback requests on X. (2) Run an agent to pull and categorize all replies. (3) Map large feedback buckets to specific internal metrics. (4) Upgrade under-weighted metrics to higher tiers for the next training run. Treats harsh public critics as the most sophisticated users, not noise to be filtered out.

**Tiered Metric Leaderboard**
Internal metrics are ranked by tier (tier 1, tier 2, etc.). Post-training attention and reward weight flow primarily to tier-1 metrics. Feedback loops — both internal and external — can cause a metric to be promoted from tier 2 to tier 1 for the next run, making the leaderboard a living prioritization document.