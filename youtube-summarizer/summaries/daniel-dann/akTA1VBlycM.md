# Building an AI Personal Assistant Inside iMessage with Photon (2026)

Video ID: `akTA1VBlycM`

## Summary
Daniel demonstrates how to build an AI personal assistant accessible via iMessage without requiring any Apple hardware (Mac Mini, jailbroken phone, etc.). The build uses Photon, an API-based messaging framework, combined with the Mastra agent framework and Claude Code to generate the implementation. The core argument is that AI agents are only as useful as their accessibility — giving an agent a real phone number and a familiar messaging interface removes friction for end users. This is most relevant to developers building consumer-facing AI agents who want to reach users through existing messaging channels.

## Key insights
- Traditional iMessage integrations for AI agents require physical Apple hardware (Mac Mini, jailbroken iPhone) running continuously in the background — Photon eliminates this via an API-based connection
- Photon provides a free $100 credit on signup to experiment with the platform
- API keys in Photon are shown only once at creation — copy immediately or lose access
- Key permissions are configurable: read-only or full read/write access
- The initial proof-of-concept is a simple echo test: send "Hi," receive "Hi" back — confirming the messaging bridge works before adding AI logic
- Claude Code was used to generate the agent scaffolding (Mastra + Photon adapter integration), not hand-written from scratch
- The real-world test involved photographing a receipt and asking the assistant to split a bill between two people ("Jamie and me") — the assistant returned itemized totals inline in iMessage
- The demo runs on a real iPhone, not a simulator
- Photon is open source, so developers can inspect how the messaging layer is constructed
- The same agent logic can be surfaced across WhatsApp, Telegram, SMS, and RCS without rebuilding the core agent

## Use cases
- Developers building personal AI assistants who want users to interact via a messaging app they already use daily
- Teams deploying AI agents for internal use (e.g., expense splitting, task management) accessible over iMessage or SMS
- Startups that want multi-channel agent reach (WhatsApp + iMessage + Telegram) from a single codebase
- Developers who lack access to Apple hardware but want to build iMessage-compatible tooling
- Anyone prototyping a consumer AI product where low-friction access (no app download, no login) is a priority

## Patterns & frameworks

**Photon (messaging adapter framework)**
An API-based bridge that assigns a phone number to an agent and connects it to messaging platforms (iMessage, WhatsApp, Telegram, SMS/RCS). Replaces the need for persistent physical hardware. Open source, so the internals are inspectable.

**Echo-first validation pattern**
Before wiring in real AI logic, the build verifies the messaging connection works with a trivial echo handler. Only after confirming the round-trip (send "Hi" → receive "Hi") does the developer swap in the actual assistant. This isolates infrastructure problems from application logic problems early.

**One agent, many channels**
The core mental model: write agent logic once, then layer different messaging interfaces on top using adapters. Adding a new channel (e.g., Telegram) doesn't require rewriting the agent — only adding a new adapter. Keeps the codebase DRY across communication surfaces.

**Mastra + Photon adapter stack**
The specific technical pattern used: Mastra provides the agent orchestration layer; Photon provides the messaging transport layer. Claude Code scaffolds the integration between them from a natural-language description, reducing boilerplate setup time.