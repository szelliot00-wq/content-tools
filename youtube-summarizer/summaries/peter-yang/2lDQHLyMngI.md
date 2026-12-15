# ChatGPT Skydive Is Blowing My Mind (It Can Play Video Games for You)

Video ID: `2lDQHLyMngI`

## Summary
The video is a hands-on demo of OpenAI's Skyvern, a computer-use AI feature accessible via the ChatGPT desktop app that lets users voice-dictate tasks for the AI to execute directly on their computer. The creator tests four use cases — playing StarCraft II, painting Starry Night in a browser app, pulling tweet analytics into a Google Doc, and playing Cyberpunk 2077 — with mixed results. It is most relevant to productivity-focused power users, early AI adopters, and product managers evaluating agentic AI capabilities.

## Key insights
- Skyvern is accessed via a dedicated button in the ChatGPT desktop app; users may need to manually update ChatGPT first to get access.
- The StarCraft II test was the standout success: Skyvern mined minerals, built supply depots and barracks in correct build order, responded to mid-game voice commands (scouting, marine rush), and won a match against very easy AI — all without the user touching keyboard or mouse.
- Mid-game commands worked in real time during StarCraft: the creator redirected the AI mid-match ("send one SCV to scout," "send all marines and SCVs to attack"), and Skyvern responded correctly.
- The tweet analytics task was fast and largely successful: Skyvern navigated to Twitter stats, exported 14 days of impression data as a CSV, sorted it by impressions, and pasted the result into an already-open Google Doc.
- The Starry Night painting demo worked but was notably slow — Skyvern picked colors, drew swirls, trees, buildings, and circles, but the pace made it impractical for real use.
- Cyberpunk 2077 was a clear failure: Skyvern struggled with navigation, driving, and spatial orientation in an open-world 3D game, suggesting current limitations with complex, real-time 3D environments.
- The creator flagged that StarCraft success was against "very easy" AI and plans a future test against hard AI to better benchmark capability.
- Skyvern requires a ChatGPT Pro subscription to use.
- At the end of the demo, the creator had Skyvern draft (but not post) a tweet summarizing what went well and what didn't — a meta use case showing self-reflection through the tool itself.

## Use cases
- **Productivity automation**: Scraping and reformatting data from web apps (e.g., pulling social media analytics into a doc) without writing any code.
- **Gaming assistance**: Letting AI handle routine or tactical game actions, particularly in RTS games with discrete, clickable UI elements.
- **Creative generation**: Using AI to operate browser-based creative tools (drawing apps, design tools) for simple generative tasks.
- **Workflow automation for non-technical users**: Replacing scripts or macros with natural-language voice commands for repetitive desktop tasks.
- **QA/evaluation of agentic AI**: Testing how well computer-use AI handles different categories of software (structured UIs vs. real-time 3D environments).
- **Content creation support**: Drafting social posts or summaries based on live activity the AI just performed.

## Patterns & frameworks

**Computer Use as a Capability Spectrum**
The video implicitly surfaces a framework for evaluating computer-use AI: tasks with structured, discrete UI elements (StarCraft's grid-based interface, Twitter's analytics dashboard) perform well, while tasks requiring spatial awareness and real-time 3D interpretation (Cyberpunk driving) fail. The mental model is: *the more a UI resembles a form or a 2D grid, the better agentic AI performs.*

**Voice-First Agentic Loop**
Skyvern operates as a continuous voice-command loop — the user issues a goal, the AI acts, the user observes and issues corrections mid-task, and the AI adapts. This isn't fire-and-forget automation; it's a co-piloting model where human oversight steers the agent in real time.

**Dogfooding the Tool to Summarize Itself**
At the end, the creator asked Skyvern to draft a tweet summarizing the session's results — a pattern of using the agentic tool to reflect on and document its own performance, useful for rapid iteration and sharing findings.