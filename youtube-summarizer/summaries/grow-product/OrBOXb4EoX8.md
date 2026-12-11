# Microsoft Shipped a Copilot Excel Agent That Was Worse Than Humans

Video ID: `OrBOXb4EoX8`

## Summary
This episode of the AI by Akash podcast features Sumit Chauhan, the Microsoft executive who oversees Excel, Word, PowerPoint, and Outlook. She discusses how Microsoft built and shipped Copilot AI agents into its Office products, candidly admitting the initial Excel Copilot launched below human performance (54% vs humans at 71%). The conversation covers Microsoft's layered eval system, how they made the ship decision, how they think about being both a platform and a competitor to AI labs, and what's next for AI in communication tools like Outlook. It is most relevant to product managers, AI builders, and anyone shipping AI features into existing products.

## Key insights
- **Early models weren't ready for Excel's complexity.** Sumit's vision for AI-native Office existed since 2023, but reasoning models capable of deep financial tasks only became viable ~1.5 years before the interview (roughly late 2023/early 2024). The strategy was to be product-ready so the team could move fast the moment models caught up.
- **Microsoft shipped Excel Copilot knowing it underperformed humans.** At launch, SpreadsheetBench showed Copilot at ~54% correctness vs humans at ~71%. The ship decision was driven by usefulness and productivity gains to users, not parity with humans.
- **Layered eval system (L1/L2/L3) is the core quality framework.** L1 = atomic tasks (e.g., "is this pivot table correct?"), L2 = composed medium tasks, L3 = complex end-to-end tasks like a full reconciliation. Failure compounds, so each layer must hit high correctness before the next layer is reliable.
- **Evals are anchored in real customer workflows, not imagined scenarios.** Microsoft sends teams into customer accounts (BlackRock, Goldman Sachs, small businesses) to study actual workflows, then brings those back in-house as automated, repeatable validation suites — a continuous loop.
- **The ship decision uses three real-world output metrics:** (1) Usage growth, (2) Retention rate, (3) Thumbs Down Rate (TDR). Excel Copilot achieved >60% retention at launch — unusually high for a new product. TDR dropped from ~30% to single digits over time.
- **A single internal power user served as a qualitative ship gate.** Sumit gave Excel agent to the person managing GPU allocation for all of Microsoft. When that person said "you can't take this away from me," that was a meaningful signal the product was ready.
- **PowerPoint was harder than Excel because quality is subjective.** Excel outputs are mathematically verifiable; PowerPoint slides are matters of taste. The team closed the gap by: sitting in tight loops with specific customers for a month, learning what brand consistency meant to them, then generalizing that into a "brand kit" feature. PowerPoint engagement is now comparable to Excel.
- **PowerPoint uses a fusion of model types:** image generation models + reasoning models combined to compose slides — not a single model.
- **Copilot dominates competitor plugins in Office.** Anthropic and OpenAI can build plugins for Excel/Word, but Sumit says their usage "doesn't even compare" to Copilot — Copilot "dwarfs" third-party add-ins.
- **Microsoft chose to keep Office an open platform despite competitive tension.** The rationale: Office's third-party ecosystem has always been core to its success (COM add-ins → web add-ins → AI plugins). They welcome competitors while continuing to build the best horizontal product themselves.
- **The next frontier is ambient, low-friction AI in communication tools.** Sumit's thesis: most people won't write complex prompts. The model should proactively surface tasks from email and Teams messages, draft responses, prepare approvals, and move work forward — requiring only point-and-click from the user. Microsoft is launching a feature called "Today" in Outlook that does exactly this.
- **PM discipline is shifting toward eval ownership.** With AI, the lines between PM and engineering are blurring. PMs now own the eval strategy — translating customer workflows into measurable, repeatable test cases that engineers can hill climb against.

## Use cases
- **Product managers deciding when to ship an AI feature** — specifically how to set a "good enough" threshold that isn't human parity but still delivers value.
- **AI teams building agents on top of complex, high-stakes tools** (finance, legal, healthcare) where accuracy at the decimal level matters.
- **Teams designing eval systems** for AI products — how to structure L1/L2/L3 task hierarchies and tie them to real customer workflows.
- **Platform teams deciding whether to allow competitor integrations** — how to think about openness vs. competitive advantage.
- **PMs and designers working on AI for subjective domains** (design, writing, presentation) where quality is harder to measure than math.
- **Executives or product leads monitoring AI feature health** — what metrics to track weekly (usage, retention, TDR).
- **Anyone building AI into enterprise productivity tools** already embedded in mission-critical workflows (Office, ERP, etc.).
- **Teams thinking about the "majority user" interaction model** — how to bring AI value to users who will never write a prompt.

## Patterns & frameworks

**L1/L2/L3 Layered Eval Pyramid**
Break complex AI tasks into atomic sub-tasks (L1), composed mid-level tasks (L2), and full end-to-end complex tasks (L3). Validate each layer independently before composing. The key insight: failure compounds upward, so a weak L1 makes L3 reliability impossible. Used by Microsoft to benchmark Excel Copilot against SpreadsheetBench.

**Customer Workflow → Eval Pipeline**
Send PMs and engineers into real customer environments, observe their actual workflows, extract the repeatable task patterns, then convert those into automated in-house evals. This keeps evals grounded in reality rather than internal assumptions. It is an ongoing loop, not a one-time exercise.

**Three-Metric Product Health Dashboard**
Track these three signals weekly to gauge AI feature success: (1) **Usage growth** (is adoption climbing?), (2) **Retention rate** (are users coming back?), (3) **Thumbs Down Rate / TDR** (are users satisfied per interaction?). The combination of all three rising/falling together gives high-confidence signal about whether customers are genuinely finding value.

**Ship Early, Hill Climb Continuously**
Launch below human benchmark if users find meaningful productivity value. Use evals as the hill-climbing mechanism to improve post-launch. The strategic rationale: being product-ready before models are ready means you can move fast when models catch up. Waiting for perfection means a much slower time-to-market.

**Tight Customer Loop for Subjective Domains**
When quality is a matter of taste (e.g., presentation design), sit with specific customers in a closed feedback loop for a defined period (Sumit used ~1 month), iterate rapidly on their signals, then generalize the learned patterns into scalable features (e.g., brand kit). This replaces benchmarks with direct qualitative signal.

**Platform + Product Coexistence**
Maintain an open ecosystem that allows competitors to build on your platform, while simultaneously building the best first-party product. The bet: openness drives platform stickiness and ecosystem loyalty, while product quality drives usage dominance — both reinforce each other rather than conflict.