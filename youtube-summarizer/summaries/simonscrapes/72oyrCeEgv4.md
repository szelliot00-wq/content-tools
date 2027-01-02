# Claude Skills That Embarrass SaaS Companies

Video ID: `72oyrCeEgv4`

## Summary
The video argues that nine free, open-source apps — most built with Claude Code — can replace paid SaaS tools from companies like DocuSign, HubSpot, Canva, and Figma (collectively earning $11B+/year). The core value proposition is not just that these tools are free, but that Claude can *operate* them directly via MCPs (Model Context Protocol connections) or installable skills, eliminating the need to learn new interfaces. The presenter organizes the nine apps into two groups: content creation tools and customer communication/sales tools, then offers a three-question framework for deciding whether to actually cancel a paid subscription. Most relevant to solo founders, small business operators, content creators, and developers who are already using Claude regularly.

## Key insights
- **PhotoCraft** is cited as proof of the broader trend: an AI-agent-built Photoshop rebuild that reached ~84,000 GitHub stars within months of its October launch.
- The key differentiator for all nine tools is **Claude drivability** — an MCP or installable skill that lets Claude do the work inside the tool, not just alongside it.
- **Cap** (~26,000 stars) replaces Loom with screen recording + instant share links, has an official MCP and a one-command Claude Code skill, and can import existing Loom libraries. Claude can search recordings by content (e.g., "find the recording where I explained the pricing page").
- **Concat** replaces CapCut, runs fully locally with no account or watermark, supports auto-captions, background removal, audio cleanup, and local voice cloning from a few seconds of audio. Its built-in MCP lets Claude edit video directly — trim pauses, add captions, export — without the user touching a timeline.
- **Hyperframes** (made open source by HeyGen, ~106,000 stars) replaces After Effects for most use cases. It works by having Claude write video as a webpage, which Hyperframes converts to MP4. Zero render fees, runs locally, and is available directly in Claude's connected directory without a separate MCP setup.
- **Open Design** (~112,000 stars, the largest tool in the video) targets Figma and Canva. It uses your existing Claude Code install as its AI designer, can build landing pages, dashboards, and slide decks, exports to PowerPoint or PDF, and also renders video via Hyperframes.
- The four content tools can be **chained into a single workflow**: Cap records → Concat cuts pauses → Hyperframes adds title card/charts/animations → Open Design turns the transcript into a launch slide deck — all driven by four Claude requests from one interface under one subscription.
- **OpenReply** is the open-source ManyChat: keyword-triggered Instagram DMs via Meta's official API, with tracked links and a follow gate. However, it requires self-hosting (database + persistent worker + your own Meta app), and its MCP is read-only (can check stats but cannot create new campaigns).
- **Chatwoot** (~41,000 stars) replaces Intercom/Zendesk by unifying website chat, email, Instagram, WhatsApp, Facebook, and Telegram into one inbox. It includes an AI agent ("Captain") for common questions, but has no official MCP — only community-built ones, making the Claude integration the weakest of the nine.
- **Twenty** replaces Salesforce/HubSpot with a flexible CRM built on objects, views, workflows, and agents that can be extended as code. Its built-in MCP supports read/write, so Claude can add contacts, update deals, and change fields. The presenter recommends testing it on a copy of your data first.
- **Documenso** is the open-source DocuSign, self-hostable via Docker, eliminating per-seat and per-envelope fees. No official MCP, but connector tools like Composio provide ready-made integrations so Claude can send contracts and check signature status.
- The three customer pipeline tools can be chained: Instagram lead → Chatwoot picks it up → Claude adds them to Twenty → Documenso sends the contract on deal close. The equivalent paid stack would require connecting three separate tools via a costly Zapier account.

## Use cases
- **Content creators and marketers** who pay for Loom, CapCut, After Effects, or Canva and want to consolidate under a single Claude workflow.
- **Solo founders and small teams** running customer support across multiple channels (Instagram, WhatsApp, email) who want a unified inbox without Intercom/Zendesk pricing.
- **Sales-led businesses** that need a CRM and e-signature tool but find HubSpot and DocuSign pricing prohibitive at early stages.
- **Developers and technical operators** comfortable with self-hosting (Docker, databases) who want maximum control and zero SaaS lock-in.
- **Motion designers or freelancers** currently paying for After Effects or hiring animators for product intros and marketing videos.
- **Anyone already on a Claude subscription** looking to extract more value from that single subscription by driving multiple tools from one interface.
- **Businesses running Instagram DM automation** via ManyChat who want to move to a self-hosted, API-compliant alternative.

## Patterns & frameworks

**The "Claude Drivability" test**
The core selection criterion for all nine tools: does an official MCP or installable skill exist? If not, you've only swapped a paid app for a free one you still have to operate manually — which misses the point. The MCP/skill is what converts a free tool into a Claude-powered workflow.

**Three-question subscription cancellation framework**
Before canceling any paid tool, the presenter recommends asking:
1. *Can Claude drive it?* (Official MCP or skill available?)
2. *Who keeps it running?* (Be honest about your willingness to maintain a self-hosted service when it breaks.)
3. *What happens if it goes down for a day?* (Low stakes = video editor; high stakes = contract signing or customer inbox. Risk tolerance should scale with how directly the tool touches revenue and customers.)

**Tool chaining via Claude as the single interface**
Rather than managing four logins and four workflows, Claude sits in the middle of a chain of MCP-connected tools and executes multi-step jobs from a single prompt. The content chain (Cap → Concat → Hyperframes → Open Design) and the sales pipeline chain (OpenReply/Chatwoot → Twenty → Documenso) both illustrate this pattern. The practical benefit: everything runs under one Claude subscription limit instead of multiple separate SaaS bills.

**Open source as AI-native infrastructure**
The video implicitly frames the current wave of open-source tools (many built by AI agents using Claude Code) not as hobbyist alternatives but as production-viable replacements specifically *because* they are designed to be driven by AI. The MCP integration is treated as a first-class feature, not an afterthought.