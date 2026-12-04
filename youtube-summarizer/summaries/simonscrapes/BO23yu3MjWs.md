# Anthropic Just Rewrote the Claude Rulebook

Video ID: `BO23yu3MjWs`

## Summary
This video by a product/AI tools creator covers six rules that the Claude Code team (via Lydia Hallie) says you should stop following when using Claude Code for automated, recurring workflows. The core argument is that the default instincts people bring to AI tooling — reviewing outputs at the end, approving every step, running tools one at a time, trusting prompts alone, and manually managing multiple sessions — are all actively counterproductive. The video translates each principle into concrete workflow patterns using examples like client reports, invoice processing, and Instagram content. It is most relevant to knowledge workers, freelancers, and operators who are running Claude Code for recurring, semi-autonomous jobs rather than one-off tasks.

## Key insights
- **Don't check output at the end — set pass/fail checkpoints throughout.** The same prompt run three times on a login migration produced three different outcomes, all of which looked correct at a glance. The fix is inline checkpoints that return pass/fail so you review a log, not the full output.
- **Use exit code 2, not code 1, in hook scripts.** Most check scripts exit with code 1 on failure, which Claude Code treats as "done anyway." Only exit code 2 forces Claude to go back and fix the problem.
- **Auto mode outperforms humans at catching dangerous commands.** Anthropic tested auto mode vs. real users in August: humans caught only ~14% of clearly dangerous commands (file deletions, key leaks mixed into a list), while auto mode blocked ~89%. Manual approval was never actually safer.
- **Run `/auto mode setup` to configure auto mode for your actual workflow.** Auto mode defaults to only trusting your working folder, so it still stops on legitimate recurring tasks (saving to a shared folder, posting to Slack). The setup command drafts a permissions list from your recent sessions.
- **Code mode (released November 12) cuts token use roughly in half.** Instead of calling tools one at a time and dumping full results into context, Claude writes a script that makes all calls, filters results, and returns only the answer. In the creator's test: 18% context usage vs. 29% for the same Notion task. Currently terminal-only; not available in desktop app, VS Code, or Cloud Sessions.
- **Code mode is better for reading/research tasks, weaker for editing files.** Use it for jobs that pull information together; avoid it for jobs that make many file changes.
- **Deny rules beat prompts for irreversible actions.** Prompts are not guarantees. For anything you can't undo (sending email, deleting client files, reading `.env` API keys), write an explicit deny rule in settings. Deny rules are checked before auto mode's classifier even sees the command.
- **By default, auto mode allows Claude to read your `.env` file** (where API keys live). This is a gap most people haven't closed — worth writing a deny rule for it immediately.
- **Sandbox limits what a command can reach, not just whether it runs.** Permissions control execution; `/sandbox` controls file and network access for everything a command spawns. Add rules for SSH keys too.
- **For long-running or sensitive jobs, use a cloud session.** Cloud sessions get a fresh machine with a copy of your folder — your local keys are simply not present. API keys are injected as secrets the model can use but never see.
- **Use a fresh Claude session to review output, not the session that produced it.** At Anthropic, every piece of work is reviewed by an independent session with no context about the job. Review depth scales with risk: docs need no human review once checks pass; normal work gets one reviewer; risky changes get two.
- **Sort recurring jobs into three tiers:** runs fully autonomously, requires one human check, requires deeper scrutiny. This eliminates most review overhead while keeping accountability where it matters.
- **Use one orchestrator session instead of eight parallel chats.** Claude Code Projects (still in beta) lets a main session delegate tasks to worker threads and review what comes back — without the user context-switching. Set the orchestrator to a judgment-focused model (Fable 5.2) and workers to a task-focused model (Opus 5.5). Projects also eliminate the need to manually compact or clear context.

## Use cases
- **Recurring client deliverables** (reports, invoices, contracts) where silent variation across runs is high-risk
- **CRM/data export processing** where the same brief should always produce the same structured output
- **Content pipelines** (social captions, carousels, short-form video scripts) that can run autonomously once checks are configured
- **Multi-connector research tasks** (pulling from Notion, Gmail, Slack) where token/context efficiency matters
- **Bookkeeping and receipt matching** workflows where credentials must stay out of the chat
- **Any workflow touching irreversible actions** — sending email, deleting files, posting to external services
- **Teams or solo operators running 5+ concurrent Claude sessions** who are losing track of which chat is doing what
- **Non-developers using plugins or third-party scripts** who can't audit code for supply-chain tampering

## Patterns & frameworks

**Pass/Fail Checkpoint Pattern**
Set explicit checkpoints at key stages of a job rather than reviewing the final output. Each checkpoint returns a binary pass/fail. Review the log, not the work. If a checkpoint fails, Claude is forced (via exit code 2) to find a fix before continuing.

**Hook Scripts with Exit Code 2**
Hooks are scripts Claude Code runs automatically at set moments: on every file edit, on every task completion, or before session end. Must exit with code 2 (not code 1) to actually block Claude and trigger remediation.

**Deny-First Security Model**
Before a job runs, decide what can never happen and encode it as explicit deny rules in settings. Deny rules are evaluated before auto mode's classifier, making them the hardest layer to bypass. The mental test: "If Claude gets this wrong once, can I take it back?" — if no, it becomes a deny rule.

**Layered Permission Architecture**
Three concentric layers: (1) Deny rules — block outright before any classifier sees it; (2) Auto mode — probabilistic safety classifier; (3) Sandbox — restricts file/network access for everything a command spawns, including child processes. Cloud sessions add a fourth layer by physically removing local credentials from the environment.

**Tiered Review Framework**
Classify recurring jobs by reversibility and risk:
- Tier 1 (fully autonomous): passes checks, no human review needed
- Tier 2 (one reviewer): moderate stakes, single human spot-check
- Tier 3 (multiple reviewers): high stakes (invoices, contracts, deploys)
Pair with an independent Claude session that reviews output without context from the producing session.

**Orchestrator/Worker Model (Claude Code Projects)**
One main session acts as orchestrator — it delegates tasks, starts threads, and judges what comes back. It does not do the work itself. Worker threads execute tasks. Models are assigned by role: judgment model (e.g. Fable 5.2) for the orchestrator, capable task model (e.g. Opus 5.5) for workers. Eliminates manual context management and the multi-chat context-switching problem.