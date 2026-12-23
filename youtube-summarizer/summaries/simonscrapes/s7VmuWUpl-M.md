# Unfortunately, Claude Code really is this simple (ignore Opus 5.6)

Video ID: `s7VmuWUpl-M`

## Summary
This video argues that Claude Code is built on a single three-step loop — Gather, Act, Verify — and that understanding this loop is more valuable than chasing new features. The presenter, drawing on Anthropic's own engineering descriptions, walks through each stage in detail, explaining common failure modes and how to fix them. Rather than adding complexity, the video advocates for targeted, minimal interventions at whichever stage is actually failing. It is most relevant to solo operators, content creators, and small teams using Claude Code for recurring workflows like invoicing, research, or publishing.

## Key insights
- Claude Code's entire operation reduces to three steps: **Gather** (read context), **Act** (do the work), **Verify** (check the result) — repeated in a loop until done.
- The loop only works if Claude is allowed to complete all three steps; stopping it after the first action and checking manually removes the Verify step.
- Most failures happen in the **Gather stage** because it is a context problem, not a model problem — Claude can only be as good as what it is looking at.
- Overloading `CLAUDE.md` with all rules causes attention dilution; invoice rules compete with newsletter rules even when unrelated. The fix is **domain-specific reference files** (e.g., `invoices.md`, `voice.md`) with pointer lines in `CLAUDE.md`.
- MCPs fix the "too little info" failure mode by letting Claude read the app where data actually lives (Stripe, Notion, etc.) instead of requiring manual copy-paste. They include a full data schema so Claude knows when and how to reach for them.
- In the **Act stage**, most people overbuild. Only two tools are actually needed: **skills** (saved how-to guides for repeated jobs) and **sub-agents** (separate workers for context-heavy tasks).
- Sub-agents protect Claude's context window by handling large reads (e.g., 20 competitor pages) and returning only a short summary — not all the raw content — to the orchestrator.
- Over-splitting into sub-agents introduces handoff failures; the presenter's own content pipeline lost good research examples when split into three agents, and performed better with just one research sub-agent.
- Boris Cherny, the creator of Claude Code, says giving Claude a way to check its work **2–3x's the quality** of the final result.
- Verification must be **specific and measurable**: a screenshot for visual work, re-running sums for numerical work, a checklist (e.g., "every claim has a source", "subject line under 50 characters") for writing.
- There are **three levels of verification**: (1) Claude self-checking via screenshot or tests, (2) a separate reviewer sub-agent with no bias toward the original answer, (3) a hook that enforces the check automatically every time.
- New features can always be bucketed into one of the three stages. A feature only matters if it improves the stage that is actually failing in your workflow. Scheduling a broken weekly report to run every Monday does not fix it.

## Use cases
- **Recurring business documents** (invoices, reports): use skills and domain-specific reference files so Claude applies the right rules only when relevant.
- **Content research and writing pipelines**: use a single research sub-agent that returns summaries, rather than multiple specialized agents, to avoid handoff-related context loss.
- **Visual web work**: add a screenshot-based verify step so layout issues are caught before you review the output.
- **Data-driven tasks** (spreadsheets, pricing pages): verify by re-running source calculations or checking live page state.
- **Client-facing deliverables**: add a reviewer sub-agent that critiques the output independently before it goes out.
- **Non-negotiable compliance rules** (brand, legal, formatting): implement a hook so the check runs automatically, not just when Claude remembers.
- **Feature evaluation**: use the three-box framework to quickly decide whether a new Claude Code feature is worth adopting at all.

## Patterns & frameworks

**The Gather–Act–Verify Loop**
Anthropic's own description of how Claude Code operates. Every task cycles through: read context → take action → check result → repeat. Understanding which stage failed tells you exactly what to fix, rather than rewriting the whole prompt.

**Diagnostic Triage by Stage**
When something goes wrong, ask: Did Claude lack the right information (Gather failure)? Did it know the right thing but do the wrong thing (Act failure)? Did it do the wrong thing and not notice (Verify failure)? Each has a distinct fix, so you can be surgical rather than additive.

**Progressive Disclosure for Context**
Borrowed from UX design. Keep `CLAUDE.md` to only what is true in every session. Move domain-specific rules to separate files (`invoices.md`, `voice.md`). Add pointer lines in `CLAUDE.md` so Claude loads context only when the job calls for it. Reduces attention competition between unrelated rules.

**Skills vs. Sub-Agents Distinction**
Skills = saved how-to (or how-not-to) guides for repeated job types; loaded when the job type appears. Sub-agents = separate workers used only when the main agent would otherwise be flooded with raw context it does not need to retain. Default to a skill; only reach for a sub-agent when context volume justifies the handoff cost.

**Three-Level Verification Ladder**
Start with level 1 (self-check: screenshot, test suite, checklist). Add level 2 (reviewer sub-agent) only for client-facing work. Add level 3 (hook) only after a non-negotiable rule has slipped through repeatedly. Avoid jumping to the most complex level prematurely.

**Two-Question Feature Filter**
When a new Claude Code feature drops: (1) Which of the three boxes does it belong in? (2) Is that box currently failing for me? If the answer to (2) is no, the feature can be safely ignored without meaningful loss.