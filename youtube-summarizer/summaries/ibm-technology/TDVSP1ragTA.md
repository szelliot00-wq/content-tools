# What Drives AI Costs? From Model Size to AI Agents

Video ID: `TDVSP1ragTA`

## Summary
This video breaks down the true drivers of AI system costs beyond the common assumption that model size alone is the determining factor. It categorizes costs into "build" (training) and "run" (inference, latency, traffic) phases, then shows how the workload type — real-time chat, batch processing, or agentic systems — dramatically shifts which cost drivers dominate. It concludes by advocating for "cost per task" as the right unit of measurement rather than cost per token.

## Key insights
- **Model size is just one factor.** Two teams running the same model can end up with very different costs depending on workload, infrastructure, and system design.
- **Build vs. run costs are distinct.** Build costs center on model training/fine-tuning; run costs are ongoing and grow with usage, driven by inference, latency, and traffic.
- **Latency has a hidden cost.** Faster response requirements mean capacity must be held in a ready state — and that capacity costs money whether it's being used or not.
- **Agents multiply inference costs dramatically.** A single agent task may require 5+ model calls; one provider reported agents use ~4x the tokens of a chat interaction, and multi-agent systems ~15x.
- **Workload type determines which drivers matter most.** Batch jobs can tolerate latency and use cheaper infrastructure; real-time chat prioritizes speed; agents are dominated by repeated inference and data access costs.
- **Cost per token is misleading.** A cheaper-per-token model (e.g. a reasoning model) can generate far more tokens per task and end up costing more overall — cost per task is the more meaningful metric.
- **Significant costs live outside the model.** People (engineers, evaluators, governance), external tools, vector databases, and monitoring all contribute to total AI spend.
- **"AI unit economics" unifies the picture.** Tracing a single task back to all resources it consumed — inference, data, infrastructure — allows chat, batch, and agent workloads to be compared on the same basis.