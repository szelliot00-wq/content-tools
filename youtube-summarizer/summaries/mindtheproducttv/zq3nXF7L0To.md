# What the PostHog breach and the AI attacks on US government systems mean for product people

Video ID: `zq3nXF7L0To`

## Summary
This episode of *Now Shipping* (Mind the Product) analyzes two December 2025 security breaches — the PostHog API key theft and AI-assisted attacks on ~80 US government systems — through a product management lens. Host Mike Delsito argues that the vulnerabilities exploited in both cases trace back to product decisions: what to ship, what to store, what to deprecate, and what flows to make frictionless. The core argument is that AI is dramatically shrinking the window between a vulnerability existing and being exploited, making previously acceptable product shortcuts newly dangerous. The video is most relevant to product managers, product engineers, and technical PMs building AI-integrated products or managing developer tooling.

## Key insights
- **PostHog breach chain (Dec 6–8):** A four-step exploit chain — MCP server bug → deprecated SQL-injectable endpoint → privilege escalation via validation logic flaw → data warehouse access — yielded 329 AI service keys (250 Google, rest OpenAI/Anthropic/others) and exposed names/emails of 321 customers
- **Keys are cash:** An AI API key lets anyone run models on your account and bill you; this is what made the keys the primary target, not user data
- **Three sources of key leakage in PostHog's case:** customers pasting keys into setup wizards, end-user keys captured in AI traces sent by customer products, and PostHog's own AI features creating internal copies of traces that contained keys
- **Open source amplifies attack surface:** PostHog's public codebase let the attacker study its architecture before probing the live app. PostHog acknowledged this is an intentional tradeoff with real costs
- **Government attacks: 80 systems in <13 hours:** The tool R-Tex (open source AI hacking framework, originally released for defense by a Chinese engineer, pulled from GitHub in October but already copied) automated exploitation of a Microsoft IIS zero-day (Nemesis IIS), achieving full control of 31 servers; 1,800+ federal servers remained unpatched days after Microsoft's Dec 8 patch
- **The patch window is now measured in hours:** The Microsoft IIS flaw was patched and actively exploited on the same day it was disclosed
- **AI on both sides:** PostHog detected the attacker using an AI-driven log investigation tool; the government attackers were caught partly because their own AI tooling was left exposed on the open internet — sloppy opsec
- **What AI changes isn't the attack type, it's the speed:** SQL injection and unpatched servers are old techniques; AI automation lets attackers hit far more targets without adding people, eliminating the human bottleneck
- **Product flows are attack surfaces:** Password reset and signup flows — designed to be friendly and forgiving — are exactly what R-Tex hammers with high-volume automated requests
- **PostHog couldn't revoke customer-saved keys:** ~2,400 admins had to rotate keys manually because PostHog's architecture didn't allow programmatic revocation of keys saved in customer settings — a capability gap discovered on the worst day

## Use cases
- **PMs building AI-integrated products** that accept or store API keys (bring-your-own-key models, LLM-powered features, MCP integrations)
- **PMs owning developer tools or platforms** where customers send sensitive data through prompts, traces, or event streams
- **Teams auditing technical debt** — specifically deprecated endpoints, old integrations, and agent access points that were never formally closed
- **Product/engineering leads preparing incident response** who need to know what they can and can't do for customers during a breach (key revocation, session invalidation, audit logs)
- **Anyone designing authentication flows** (password reset, signup, account recovery) who needs to evaluate rate-limiting and abuse resistance
- **Teams deciding logging strategy** — what to log, what to strip, who has access to raw data, and what the cost tradeoff is between observability and storage
- **PMs at open source companies** weighing the security implications of public codebases, public changelogs, and public APIs

## Patterns & frameworks

**The Attack Chain Model**
Any breach is rarely one hole — it's a sequence of smaller flaws that chain together. PostHog's four-step chain illustrates this. Product implication: think about what a partial compromise enables, not just whether individual components are secure in isolation.

**"A Door Is a Door" Audit**
List every way an agent (MCP server, API, integration, plugin) can reach your product. For each entry, record who owns it and the worst action it can take with its current access level. Then add deprecated/legacy endpoints to the same list and assign ownership and shutdown dates.

**The Patch Clock Exercise**
Ask: if a critical flaw dropped tomorrow in something your product depends on, how fast could it be patched? Who has authority to pull engineers off the roadmap at 2am without a meeting? The answer should be decided before the incident, not during it. Roadmaps need an explicit lane for drop-everything emergencies.

**Design the Worst Day**
Before an incident, map what you *cannot* do for customers under breach conditions. Can a customer rotate a key, sign everyone out, and read an audit log without filing a support ticket? Build that self-service capability proactively. PostHog's gap (no programmatic key revocation) was discovered the hard way.

**Secrets Audit in Prompts/Traces/Logs**
Take one AI feature, ask an engineer to search the last 30 days of prompts, traces, and logs for anything resembling a key or password. Decide explicitly: what gets stored, what gets stripped on ingestion, who can access raw data. PostHog's advice, quoted verbatim: *"Never put a secret in a prompt, an event, or a trace"* — but the product must assume users will do it anyway and defend accordingly.

**Continuous AI Monitoring**
PostHog caught the attacker with an AI log investigation tool and is now running it continuously. The framework: whatever mechanism detected the breach should be promoted to always-on monitoring, not a one-time forensic tool.

**The 3am Question**
A closing heuristic for PMs: *"If somebody got through our front door tonight, what's the first thing they'd go looking for — and where might they find it?"* If the answer comes back fast, you're in decent shape. If it takes a while, it warrants a meeting, not a Slack message.