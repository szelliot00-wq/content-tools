# How an Ex-Anthropic Engineer Made $500K ARR with ChatGPT Plugins

Video ID: `i4drpjZN1CI`

## Summary
Pietro Schirano, founder and CEO of Magic Path (formerly an engineer at Anthropic and designer at Uber/Facebook), describes how his AI design tool reached $500K ARR in a single week by becoming one of the first apps built on OpenAI's new "plugin extension" platform. The video covers how Magic Path co-developed this platform with OpenAI, the mechanics of how ChatGPT plugins work as first-class apps, and concrete marketing and distribution strategies for plugin builders. Pietro also reflects on his trajectory from designer to AI engineer to founder, arguing that product-minded people have a unique advantage in the AI era. The episode is most relevant to AI founders, indie hackers, and product managers looking to grow their apps through platform partnerships and distribution leverage.

## Key insights
- **$500K ARR in one week** came almost entirely from being featured in OpenAI's "New and Noteworthy" top-6 plugin slots at launch, which Pietro estimated was equivalent to $250,000/day in advertising value.
- **Plugin extensions vs. old MCP plugins**: The old model was asynchronous (agent runs a tool, returns a response). The new "plugin extension" model lets your tool run as a live, interactive surface *inside* ChatGPT's UI — your app lives in the sidebar with 1.8 billion monthly active users.
- **Zero AI inference cost**: ChatGPT users run queries against their own OpenAI subscription. Magic Path only charges $10/month for platform access, with near-zero marginal cost per user since they're not paying for model tokens.
- **Near-zero churn for plugin users**: Pietro reported that users who discover Magic Path through the ChatGPT plugin show significantly lower churn than direct sign-ups, because the tool is embedded in a workflow they already use daily.
- **Co-development with OpenAI**: Pietro cold-pitched the idea of Codex as an API surface for third-party tools. OpenAI reached back out ~1.5 months later to build it together, letting Pietro influence platform features Magic Path specifically needed (e.g., the ChatGPT composer as an open API surface).
- **Answer Engine Optimization (AEO)**: A well-written plugin description causes ChatGPT to *proactively suggest* your plugin to users asking related questions — e.g., "I need a canvas for my code" → ChatGPT recommends Magic Path unprompted.
- **Custom ad links with embedded prompts**: OpenAI provides shareable plugin links that pre-load a specific prompt. Pietro targets these by persona: founders get "make 3 landing pages," designers get "make components," PMs get "make flows." The link installs the plugin automatically if not already installed.
- **Cloud-only plugins have a moat over local plugins**: Local plugins don't work in ChatGPT web or on mobile. Being fully cloud-native means Magic Path works on any internet-connected device and can be surfaced via web ad links.
- **Anthropic announced the same plugin surface 3 days before the recording**, showing the pattern is spreading across platforms — not just an OpenAI-specific opportunity.
- **Designer/PM background as an AI advantage**: Pietro argues product people are better positioned than pure engineers to build AI products because AI development is about "employing an intelligence," which requires the same skill set as product strategy and user story writing.
- **Build for models 4–5 years ahead**: Pietro intentionally built products (like Cloud Engineer in 2024, pre-Cursor) assuming far more capable models would arrive. By the time the models caught up, he had accumulated knowledge and positioning others lacked.
- **Viral tweet as a distribution multiplier**: His launch tweet hit ~1 million views, amplifying the OpenAI feature placement. Twitter presence built over years of sharing useful AI experiments (GPT-3 era onward) created the audience that made the launch spike possible.
- **Cloud Engineer (open-source, ~12K GitHub stars)** was essentially Claude Code before Claude Code existed and directly led to Pietro being hired at Anthropic.
- **Community and brand trust are the primary moat**: When Claude Design (an Anthropic product) launched as a near-clone of Magic Path, it had minimal impact because Pietro's community trusts him as a founder and early mover in the space.

## Use cases
- **AI founders building SaaS tools** who want to reduce churn by embedding their product inside a platform users already pay for (ChatGPT, Claude)
- **Solo builders and indie hackers** looking for low-cost distribution without large ad budgets — the plugin store offers organic discovery
- **Product managers** looking to understand how to write effective plugin descriptions and user stories for AI-native products
- **Designers transitioning to AI engineering** who want a roadmap from creative/product thinking to technical founder
- **Developers building vertical tools** (3D viewers, code canvases, design tools) who want to leverage ChatGPT's built-in capabilities (voice, image generation, Codex) without building them from scratch
- **Marketers** looking to understand Answer Engine Optimization (AEO) — how to show up when users ask AI assistants for tool recommendations
- **Founders worried about platform risk** (OpenAI building competing features) who want a framework for thinking about moats in commoditizing AI markets

## Patterns & frameworks

**Plugin Extension Platform Model**
Build your tool as a "plugin extension" rather than a standalone app. Your UI lives inside ChatGPT's sidebar; users access it without switching windows. You inherit ChatGPT's intelligence, voice, image generation, and tool-call capabilities for free. Users pay with their existing ChatGPT subscription; you charge only for platform access.

**"Meet the user where they are" distribution**
Instead of acquiring users to your app, embed your app where users already spend time. Pietro frames this as the antidote to AI subscription fatigue — users won't add another $20/month tool, but they'll pay $10 to unlock a feature inside a tool they already pay for.

**New & Noteworthy flywheel**
For the first two weeks after launch, a successful plugin appears in the top-6 "New and Noteworthy" slots. High visibility → more installs → higher chart ranking → more organic suggestions from ChatGPT → more installs. The loop compounds.

**Persona-targeted deep-link ads**
Create platform-provided shareable URLs that embed a pre-written prompt targeting a specific user persona. The link auto-installs the plugin and launches the prompt. One link per persona segment (founder / designer / PM / developer) maximizes relevance and conversion.

**Build for the model 4–5 years ahead**
Don't optimize for today's model capabilities. Ship products assuming future models will be significantly more capable. By the time models improve, you'll have product-market fit, distribution, and institutional knowledge that late entrants lack.

**"First learn, then build" prompting pattern**
When using an agent to build something on a new platform, first paste the platform docs into the chat with the instruction "learn about this platform," then give the product spec. This two-step approach grounds the agent in the platform's constraints before it starts generating code.

**Community-as-moat framework**
In a world where every product can be cloned quickly, the durable moat is the founder's personal brand, taste, and community trust. Features can be copied; the relationship between a trusted founder and their audience cannot.