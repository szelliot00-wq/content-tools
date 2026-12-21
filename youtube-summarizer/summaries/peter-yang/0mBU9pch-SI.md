# I Lead Claude Duet. Here Are My 10 Favorite Use Cases | Karan Ahuja

Video ID: `0mBU9pch-SI`

## Summary
Karan Ahuja, product lead for Claude Duet at Anthropic, walks through his 10 favorite use cases for Claude Duet — both for his work as a PM and his personal life. He frames Duet as a proactive, persistent "chief of staff" agent that sits on top of all Claude products (Projects, Code, Design, meetings) and orchestrates them through natural language and voice. The video blends a live product demo with candid reflections on how the PM role has changed when AI agents handle admin, communication triage, and even prototyping. It is most relevant to knowledge workers, PMs, small business owners, and anyone interested in building or using proactive personal agents.

---

## Key insights
- **Duet is a persistent, proactive agent** — unlike reactive chat, it has its own heartbeat, wakes up on a schedule, monitors connectors (Slack, Gmail, calendar), and brings things to you rather than waiting to be asked
- **The "everything" channel acts as a chief of staff** — one single agent that handles calendar, email, Slack, Teams, docs, decks, and customer emails; most users can get enormous value from this channel alone
- **Channels enable compartmentalization** — Karan uses separate channels for brain dumps, comms, Slack monitoring, sentiment tracking, user research, dogfooding, and personal tasks; each channel has its own goal/objective and cron schedule
- **Morning digest is a core differentiator** — powered by Opus 5.5, it filters 400+ daily notifications down to 4–5 priority items; getting prioritization and signal-to-noise right was a multi-week engineering focus
- **Prototyping directly in Duet → shipped product** — Karan prototyped the channel details page and the connector directory (now live for 15,000 connectors) entirely within Duet using Claude Design canvases, then shared with one design engineer and shipped within hours
- **Duet is the "global orchestrator"** — it sits on top of Claude Projects, Claude Code, Claude Design, Claude meetings, and chats; it stitches context across all of them and surfaces what needs attention
- **Claude meetings integration creates end-to-end workflows** — after a meeting ends, Duet pulls action items from Claude meeting notes, drafts follow-up comms, and marks them ready to send without the user needing to touch email
- **Safety and trust are foundational** — Duet never sends anything on your behalf by default; it learns your writing style, drafts in your voice, and always requires you to hit send; prompt injection defenses and sensitive data protections are core evals
- **40–50–60 hours saved per user** — this is the figure Karan cites from data and user research on time reclaimed by Duet users
- **A technical recruiter at Anthropic** automated admin/paperwork with Duet and now focuses entirely on candidate experience — cited as a concrete example of emotional/social job value beyond functional time savings
- **Small business owner with 12 restaurants** runs every department (marketing, finance, accounting) through Duet channels and reports feeling "six months ahead" of their team
- **A photographer** automated lead generation, booking, and customer outreach for weddings and birthdays entirely through Duet
- **Personal use cases are substantial** — Karan uses Duet to monitor flights for parents visiting from India, project-manage a backyard ADU, flag passport expiry for a Cabo trip, track kindergarten application deadlines, manage a health concierge channel (second opinions, test results, appointments), and curate a daily parenting tips digest
- **Voice is a primary interface** — especially valuable for non-AI-native users and for people on the go; Karan uses voice for brain dumps, whiteboard sessions, and prototyping ideas during his commute
- **The PM job has not lost its core value** — prioritization, taste, craft, and human judgment remain essential; AI speeds up the iteration loop but does not replace the decision-maker
- **"The future is here but unevenly distributed"** — Karan believes Duet will give non-technical users the same agentic unlock that Claude Code gave engineers

---

## Use cases
- **Communication triage**: filtering 400+ daily Slack/email notifications to a prioritized top 5 without opening either app
- **Morning digest**: starting the day with a proactive briefing of what needs attention, with tasks already 80% completed
- **Brain dumps**: voice-noting thoughts during a commute or before bed so the agent captures priorities and improves over time
- **Rapid prototyping**: spinning up design variants (Claude Design canvases) for new product features and sharing with the team same-day
- **Sentiment monitoring**: running a cron job across social media, blogs, and press to deliver a daily product sentiment digest
- **User research automation**: emailing churned and active users, scheduling interviews, triaging responses to surface the five most valuable people to talk to that week
- **Post-meeting follow-through**: auto-capturing action items from Claude meeting notes and drafting ready-to-send follow-ups
- **Small business operations**: running department channels (marketing, finance, accounting) for a multi-location restaurant business
- **Lead generation**: automating outreach, booking, and customer acquisition for a solo photography business
- **Personal project management**: tracking an ADU remodel, city paperwork, school application deadlines, international travel logistics
- **Health concierge**: monitoring medical test results, scheduling appointments, finding second opinions
- **Dogfooding pipeline**: logging product complaints that auto-route to a team Slack channel for immediate visibility

---

## Patterns & frameworks

**Channels as compartmentalization**
Rather than one monolithic agent, Karan creates named channels each with a discrete goal and objective. Each channel runs its own cron schedule, has its own context, and reports into the "everything" channel. This keeps tasks clean, prevents context pollution, and lets the agent develop specialized judgment per domain.

**Global orchestrator model**
Duet is positioned as the top layer that coordinates across all other Claude surfaces (Projects, Code, Design, meetings, chats). The pattern: use Duet for life/work orchestration and context stitching; drop into specialized surfaces (Projects, Code) only for deep focused work. The orchestrator surfaces what's happening across all sessions so you don't have to.

**Proactive vs. reactive agent design**
The key product distinction: Claude app is reactive (you go to it); Duet is proactive (it comes to you). The heartbeat + cron architecture is what enables this. The design principle is that the agent should take tasks 80% of the way to completion before surfacing them, not just notify you that something exists.

**Signal-to-noise prioritization eval**
Before shipping the morning digest, the team built explicit evals: given 50–100 tasks, can the agent identify the top 5–10? They ran side-by-sides internally, ranked outputs against their own mental models, then scaled to external testers. The eval question was not just "did you surface the right things?" but "did you actually move the task forward?"

**"Be everything for someone, not something for everyone"**
Karan's zero-to-one product philosophy: pick a specific audience and over-serve them rather than building a generalist product. For Duet, that meant anchoring on knowledge workers and small business owners (where Claude usage data already pointed) rather than chasing mass consumer use cases. This focus drove faster, more opinionated product decisions.

**The emotional jobs-to-be-done lens**
Beyond functional time savings, Karan evaluates Duet on emotional and social jobs: does it reduce anxiety, restore joy in work, and give people access to their full potential? He uses this frame in user research (the recruiter example, the restaurant owner example) and as an internal north star for what "good" looks like.

**PM iteration loop acceleration**
The modern PM workflow Karan describes: brain dump → Duet prototype → share artifact with one or two collaborators → ship. The loop that used to take days or weeks (Slack message → Figma → engineering) now takes hours. The human contribution shifts from execution to taste, judgment, and knowing when something is worth shipping.