# Public Investing App Review (2026) - Building an AI Trading Agent and Testing Its MCP with Claude

Video ID: `5jUXajQePzE`

## Summary
This is a sponsored product review of Public's AI-powered investing tools, presented by Daniel. The video demonstrates three ways to integrate AI into an investing workflow on the Public platform: a no-code AI agent builder, a developer-facing REST API, and an MCP (Model Context Protocol) connection to external AI assistants like Claude. Daniel walks through live demos of each, then closes with a practical risk and oversight discussion. It is most relevant to retail investors and developers who want to automate portfolio tasks without fully surrendering control.

## Key insights
- **Three distinct integration tiers exist:** built-in AI agents (no-code), a free API (code required), and MCP connectors (natural language via third-party AI tools like Claude, ChatGPT, Perplexity, Grok, and Muse).
- **The no-code agent builder uses plain English:** you describe a task, the platform proposes a workflow with discrete reviewable steps, and you activate it only after approval — no programming knowledge needed.
- **A concrete agent example is shown:** move cash from a high-yield account to a bond account every Monday at 9:30 AM ET, but only if the balance exceeds $1,500. The agent calculates the surplus, executes the transfer, and sends a notification.
- **A marketplace of pre-built agent templates exists** covering trading strategies, risk management, market monitoring, and fund management — users can adopt and customize them rather than building from scratch.
- **The Public API is free for all members** — no separate approval or fee required. Access is enabled by generating an API key in settings.
- **API capabilities include:** reading account balances, buying power, portfolio value, current positions, income history, and placing trades (stocks, options, crypto) with real-time execution.
- **The demo code shown only calculates order values without placing a real order**, emphasizing that API integrations can be scoped to different permission levels depending on design.
- **MCP setup involves connecting via Claude's connector settings** using details from Public's official documentation, then signing in and reviewing granted permissions.
- **A live MCP demo with Claude shows:** largest holdings by value, share counts, cash allocation percentage, and a side-by-side comparison of VOO and two other S&P 500 ETFs including prices, daily changes, and position values.
- **The ETF comparison surfaced a meaningful observation:** holding multiple S&P 500-tracking ETFs creates overlapping index exposure — but the video stresses this is an observation from the AI, not investment advice.
- **Key accuracy caveat:** Claude may only surface data from one linked account, while the Public dashboard can aggregate several (brokerage, high-yield cash, bond accounts), so totals can appear to differ.
- **AI-added context must be distinguished from raw account data:** the assistant layers in general financial knowledge, which may not reflect your specific situation.
- **Automated agents do not self-correct for changed circumstances** — they keep running on the original rules even if your financial situation or goals shift, making periodic review essential.
- **The video is sponsored by Public**, and includes a referral link (public.com/daniel) offering an uncapped 1% portfolio transfer match.

## Use cases
- **Retail investors** who want to automate simple, rule-based portfolio tasks (e.g., cash sweeps, rebalancing triggers) without writing code.
- **Developers and quant-leaning investors** who want to build custom dashboards, backtesting tools, or trading bots using real account data via API.
- **AI power users** who already work in Claude, ChatGPT, or Perplexity and want to query their portfolio in natural language without switching to a separate app.
- **Passive investors** who want recurring maintenance tasks (like moving idle cash) handled automatically on a fixed schedule.
- **Anyone evaluating Public** as a brokerage and wanting to understand its automation and AI differentiation before transferring a portfolio.
- **Teams or developers building fintech tools** who need a brokerage API with minimal onboarding friction and no additional approval gatekeeping.

## Patterns & frameworks

**Three-tier AI integration model**
Public organizes AI access along a build-vs-buy spectrum: (1) no-code agents for non-technical users, (2) a free API for developers who want full control, and (3) MCP connectors for users who prefer to work inside existing AI assistants. Each tier trades off flexibility against setup complexity.

**Review-before-activate workflow (AI agent builder)**
Before any agent goes live, the platform renders each discrete step in the proposed workflow for human review. The user approves the logic explicitly rather than trusting a black box — a pattern that preserves human oversight while still enabling automation.

**Read-before-act principle (MCP demo)**
Daniel starts the MCP demo with a read-only query rather than immediately testing order-placement. This staged approach — verify data accuracy first, escalate permissions only once trust is established — is presented as a best practice for any new AI integration.

**Permissions-and-verification checklist**
The video closes with a repeatable oversight checklist applicable to all three tiers: (1) verify figures directly in the source app, (2) distinguish raw data from AI-generated commentary, (3) account for stale or misscoped data, (4) review agent schedules and conditions periodically, and (5) audit granted API/MCP permissions regularly.