# Discord: Enabling Project Phoenix

Source: http://ashwinnaren.com/blog/2026_12_18_discord_phoenix_short/

## Summary
The article describes how to enable Discord's "Project Phoenix" (a new client) for users who don't have official Nitro access. It walks through two steps: redirecting the Discord launcher to load Phoenix instead of the legacy client, and using a network proxy tool to intercept and modify WebSocket messages so the app believes your account has the required experiment flag. The author acknowledges this likely violates Discord's Terms of Service.

## Key takeaways
- Project Phoenix is Discord's new client, being rolled out to Nitro subscribers, but the app files are present on all devices.
- You can redirect the launcher to Phoenix by creating a config file (on Mac at a specific path) that points to the Phoenix executable instead of the default client.
- Phoenix performs a server-side access check on login; without an authorized account, it kicks you out immediately.
- A network interceptor (the author used Proxyman) can bypass this by intercepting the `wss://gateway.discord.gg/*` WebSocket and injecting experiment assignment ID `3746822912` with a value of `1` into the `READY` event payload.
- This workaround likely violates Discord's TOS and may become obsolete as Phoenix rolls out more broadly.