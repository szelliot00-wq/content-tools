# I Tried Oxylabs Using Its Web API in 2 MCP Clients, Claude and Cursor - Here’s What Happened...

Video ID: `PNLkX5vhStA`

## Summary
This is a sponsored tutorial/review video by Daniel demonstrating how to integrate Oxylabs' Web API into two AI development tools — Claude Desktop and Cursor — via the Model Context Protocol (MCP). The core argument is that developers can skip building custom web scrapers by connecting an AI assistant directly to a web data retrieval service, enabling real-time data extraction through simple natural language prompts. The video walks through setup, practical tests (real estate listings, job boards, wage calculators), error handling, and cost analysis. It is most relevant to developers, data analysts, and product builders who want to augment AI coding tools with live web data.

## Key insights
- **MCP (Model Context Protocol)** is the integration layer that connects AI applications like Claude and Cursor to external data sources like Oxylabs Web API — no custom scraper code required.
- **Oxylabs Web API exposes three core commands** via MCP: `search` (broad query), `scrape` (extract full page content), and `extract` (clean structured output).
- **Token efficiency is significant**: a raw webpage of 540 KB of HTML was reduced to 22 KB of clean markdown — a 24x compression — making it far cheaper to feed to an LLM.
- **Both Claude and Cursor produced identical data results** when given the same real estate prompt (five cheapest listings, prices matching to the cent), but differ in presentation: Cursor returns concise results while Claude added a secondary full-property table and a note about needing full URLs.
- **Cost was extremely low**: 36 total requests (34 scrapes + 2 searches) across all tests consumed only $0.06 of the $5 free trial credit.
- **A common macOS-specific failure mode**: apps launched from the Dock may not inherit the global `$PATH`, causing MCP tools (Node-based) to fail silently. The fix is adding the full absolute path to the Node binary in the config file rather than relying on a shell alias.
- **Credential errors surface immediately** as a disconnected server status and a tool-not-found error — the failure mode is visible and debuggable rather than silent.
- **Claude's interface favors analysis**; Cursor's favors in-editor coding workflows — same underlying data, different UX strengths.
- **Oxylabs offers a $5 free trial with no credit card and no time limit**, plus a 20% discount with code `DAN` via `oxylabs.io/daniel`.

## Use cases
- **Developers** who want to add live web data to AI-assisted coding without writing and maintaining scrapers.
- **Data analysts** who need structured, up-to-date information (e.g., job listings, real estate prices) extracted and formatted on demand.
- **Product managers or researchers** who want to quickly pull and compare data from multiple web sources using natural language.
- **Teams evaluating MCP integrations** who want a concrete, low-risk test case to validate the protocol in their toolchain.
- **Cursor users** building full projects who want real-time external data accessible inline with their code.
- **Claude Desktop users** who need quick, readable data tables for analysis without switching to a separate scraping tool.
- **Anyone troubleshooting MCP/Node PATH issues on macOS** — the video's error reproduction and fix is directly applicable.

## Patterns & frameworks

**Model Context Protocol (MCP)**
A protocol that links AI assistant applications to external tools and data sources. In this context, it allows Claude and Cursor to call Oxylabs API commands (`search`, `scrape`, `extract`) directly in response to natural language prompts, without the user writing any API client code.

**Scrape → Clean → Analyze pipeline**
The repeatable pattern shown in every test: (1) point the AI at a URL, (2) MCP triggers a scrape via Oxylabs, (3) raw HTML is reduced to clean markdown, (4) the AI reasons over the structured text and returns a formatted answer. This three-step pipeline replaces the traditional scraper-build → parse → query workflow.

**Intentional failure testing**
Daniel deliberately injects a bad credential to demonstrate exactly how failures surface (disconnected status, tool-not-found error) and how to resolve them. This is a useful QA pattern for validating that error states are visible and recoverable before shipping an integration.

**Tool-per-use-case matching**
A lightweight decision framework offered at the end: use Cursor when building projects and needing data inline with code; use Claude when the goal is fast data analysis and readable output. Same backend, chosen by interface fit.