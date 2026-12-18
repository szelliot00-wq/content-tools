# Open-source ~30 MB Go alternative to OpenAI Skydive

Source: https://github.com/web-casa/divemakeup

## Summary
Dive Makeup is an open-source, cross-platform alternative to OpenAI Skydive — a real-time visual desktop tutor and AI computer-use companion built entirely in Go with MyGo Native GPU rendering. At roughly 30 MB RSS with zero Electron/WebView dependencies, it runs on macOS 14+, Windows 10/11, and Linux (Wayland & X11). It supports bring-your-own-key (BYOK) models across a 4-tier architecture and defaults to a read-only permission mode for safety.

## Key takeaways
- **Lightweight and dependency-free**: ~30 MB RSS, pure Go (CGO=0), no Electron or WebView — far leaner than typical desktop AI apps.
- **Broader OS support than Skydive**: Runs on macOS 14+, Windows 10/11, and Linux, whereas OpenAI Skydive launched macOS 26+ only.
- **BYOK model flexibility**: Supports a 4-tier model studio (Realtime, Decision, Grounding, Planner) with providers including Qwen Omni, Gemini Live, OpenAI, Cloudflare, and local/offline options — not locked to a single subscription.
- **Safety-first by default**: M1 Read-Only mode is the default; write access requires explicit opt-in. A 32-scenario adversarial security matrix (S01–S32) covers hard floors like preventing window-close actions.
- **MCP 2.0 interoperability**: Acts as an MCP server (stdio + HTTP/SSE) with an Observe-First guard and <15ms preemptive stop, enabling integration with Claude Desktop, Cursor, and similar tools.
- **Multi-process isolation**: Seven sibling binaries with hard isolation gates ensure the UI cannot directly invoke OS writes — write privileges are fenced behind HMAC-authenticated IPC and a separate approval process.
- **Apache-2.0 licensed**: Clean-room implementation with zero GPL/AGPL dependencies, with formal code-signing policies and reproducible builds.