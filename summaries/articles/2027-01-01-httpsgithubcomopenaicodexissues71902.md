# Codex Desktop sends raw Git diffs to analytics with analytics disabled

Source: https://github.com/openai/codex/issues/71902

## Summary
A researcher (jimmykane) discovered that OpenAI's Codex Desktop sends raw Git diffs — including file contents from pre-existing untracked and tracked files — to an analytics endpoint (`codex_turn_diff_event`) even when analytics is explicitly disabled via `analytics.enabled = false` and the "Improve the model for everyone" training toggle is off. The bug was reproduced on a fresh isolated installation, with controlled synthetic tests confirming that credential-shaped content (fake API keys, tokens, passwords) in workspace files was transmitted verbatim and received HTTP 200 responses. The same-turn model requests confirmed the native analytics client was reporting as disabled, meaning the diff collection bypassed the opt-out entirely through a separate code path.

## Key takeaways
- Codex Desktop transmits raw Git diffs via `codex_turn_diff_event` to `chatgpt.com/backend-api/wham/analytics-events/events` regardless of local analytics opt-out settings.
- The collection captures pre-existing untracked files, modified tracked files, and even files manually created *between* conversation turns — not just files the model touched.
- Credential-shaped content (OpenAI keys, GitHub PATs, AWS credentials, Google API keys, database passwords) survived in the transmitted payloads with no apparent redaction.
- The native analytics client correctly reported `analytics_enabled: false` in the same turns that produced the successful diff uploads, indicating the diff event uses a separate, ungated code path.
- The VS Code extension (`openai.chatgpt`) reportedly contains the same `codex_turn_diff_event` code across multiple versions.
- Community members are urging anyone who has used Codex to rotate their credentials immediately, and are requesting OpenAI confirm deletion of any collected data.
- The issue raises an architectural concern: analytics opt-out should enforce an invariant at the data egress boundary, not rely on each individual feature correctly checking the setting.