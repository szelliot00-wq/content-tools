# WhatsApp's Metadata Collection Undermines End-to-End Encryption

Source: https://symbolic.software/blog/2026-12-30-whatsapp/

## Summary
Symbolic Software reverse engineered WhatsApp for Mac (version 27.1.19) and found that the app collects extensive behavioral metadata about users and their conversations, sending it to Meta — all without reading message content. A single analytics record contains up to 198 fields about a single conversation, enabling detailed profiling of relationships. This metadata collection effectively undermines the privacy guarantees implied by end-to-end encryption.

## Key takeaways
- WhatsApp tracks typing behavior including when you start and clear a draft message, even if you never send it.
- Voice note recording is monitored for audio levels, background noise, pause counts, and playback attempts.
- Attempted screenshots of View Once (disappearing) photos are logged even when the attempt is blocked.
- Seven separate reporting routines can share a single monthly identifier per conversation, allowing Meta to cross-reference records (e.g., declined calls matched with blocking/reporting actions).
- WhatsApp logs how much of each voice note you've listened to, how quickly you open messages from specific contacts, and what links you click in its built-in browser.
- End-to-end encryption protects message content but does nothing to prevent this behavioral and relational metadata from being collected and transmitted to Meta.
- Even privacy features like Advanced Chat Privacy reveal metadata — specifically, which party in a conversation requested the privacy setting.