# Learn 95% of Claude Code in 30 Minutes (Updated for Opus 5.6)

Video ID: `qH1I5qr3PD4`

## Summary
This video is a practical, project-based course covering 35 tips for getting the most out of Claude Code and the latest Claude models (specifically Opus 5.6). The instructor builds a real kids' habit-tracking app called "Goodmark" to demonstrate each tip across five phases: Setup, Design, Iterate, Verify, and Automate. Three core themes run throughout: using projects to coordinate agent teams, getting Claude to verify its own work by defining "done," and keeping instructions concise with regular pruning. The video is most relevant to indie developers, product managers, and power users building apps with Claude Code who want to move beyond single-threaded prompting.

---

## Key insights
- **Projects as coordinators**: A Claude project acts as a coordinator agent that manages multiple worker threads (cloud or local), enabling parallel workstreams — e.g., one thread for building the app, another for drawing and animating pets simultaneously.
- **Coordinator vs. worker model selection**: On Claude Ultra, use Opus for both; if token-constrained, use Sonnet for the coordinator and Opus for workers, since most real work happens in worker threads.
- **Define "done" explicitly in project instructions**: The most impactful project setting is writing what "done" means — e.g., "done means you've completed end-to-end testing on all core user flows AND your last message includes a link to try the app, a screenshot of what changed, and test results." If a thread returns without meeting this, send it back.
- **Context window default is best**: Auto-compaction at 400k tokens (Claude's default) is recommended. Increasing to 1M+ tokens can cause confusion and waste. Don't actively manage it with `/compact` anymore — compaction quality has improved significantly.
- **Voice input for brain dumps**: Using voice dictation (via keyboard shortcut or the dictate button) is the most effective way to give Claude context at the start of a project or when steering agents on the go.
- **Research before building**: Always have Claude research the user problem and competitive landscape first. For Goodmark, Claude produced a research artifact categorizing apps as "money-first," "chart-first," or "game-first" — which informed design decisions.
- **Use `/design` for design exploration**: Ask for 2–3 design variations of main screens upfront, ask Claude to be ambitious, and give it reference images (e.g., hand-drawn sketches). The design canvas allows direct copy editing and inline comments.
- **Ask Claude to interview you**: Including "ask me clarifying questions" and "I welcome your feedback to simplify this" in prompts significantly improves output quality and alignment.
- **Claude can make illustrations and motion graphics in code**: Even without an image model, Claude can produce surprisingly good animated characters and onboarding sequences entirely in code.
- **Show reference images/videos for animations**: Giving Claude a reference and asking it to loop until it matches is highly effective for detailed animation work.
- **Effort levels matter for hard tasks**: For complex animations or gnarly tasks, raise effort to High, Extra High, or Max. For most tasks, Medium or High is sufficient.
- **Remote control for on-the-go management**: Enable "connect new sessions to remote control" in profile settings so you can give instructions and view output from your phone. Voice + remote control is especially powerful for steering agents while away.
- **End-to-end tests are the most important**: If you only run one type of test, run E2E tests that have Claude use the app exactly like a real user, covering all core flows.
- **Ask Claude to record a video of its testing**: Screenshots are limited; Claude can record video of itself clicking through user flows, which you can review to verify correctness.
- **Never let Claude edit or skip a test to make it pass**: Include this explicitly in project instructions to prevent cheating (though latest models largely don't do this anyway).
- **Property tests for invariants**: Identify rules that should never break (e.g., "marks should never go negative") and have Claude run dozens or hundreds of random input combinations to find edge-case bugs. The video found a real bug: a parent toggling off a completed task after marks were redeemed caused a negative balance.
- **Fix bugs + add a test + add a hook**: Every bug fix should include a regression test AND a pre-update hook so the test runs automatically before every artifact update.
- **Rule of three for failing tests**: If a test fails three times in a row, stop and have Claude ask for human input rather than keep looping — the test or the plan itself may be wrong.
- **Bigger tasks once test coverage is solid**: Once you have E2E tests, property tests, and hooks in place, you can confidently assign larger features (e.g., "build a weekly review screen") without babysitting Claude.
- **Scheduled tasks for recurring reports**: Use Claude to set up weekly scheduled tasks — e.g., a parent report showing each kid's task completion, consistency trends, and progress toward rewards.
- **Run a project retro to generate new skills**: After shipping, ask Claude to review all conversation threads in the project and suggest skills to build that would streamline similar work next time. The instructor identified "Artifact App Test Harness" and "Artifact App Design to Build" as worth saving.
- **Prune skills with `/doctor prompt-audit`**: Newer models need fewer instructions; older directives like "important: double check everything" can actively degrade performance. The Claude Code team cut over 80% of their own system prompt when moving to newer models.
- **Test on a copy, not production**: Before running any tests, have Claude create a copy of the app with synthetic data so live user data (e.g., a child's real marks and history) isn't corrupted.
- **Run tests in their own thread**: A dedicated verification thread avoids context contamination from build or design threads and ensures the testing AI isn't biased by build instructions.

---

## Use cases
- **Solo developers or indie hackers** building consumer apps with Claude Code who want to move from single-threaded prompting to multi-agent project management.
- **Product managers or non-engineers** who want to prototype and ship real apps using voice input, design canvases, and AI-driven iteration without deep coding knowledge.
- **Parents or educators** looking for a lightweight template to build habit/chore tracking tools for children.
- **Anyone building artifact-based apps** (no external services needed) who wants a repeatable workflow from research → design → build → test → automate.
- **Teams wanting to enforce quality gates** by defining "done" in project instructions so Claude loops until criteria are met, rather than delivering incomplete work.
- **Developers adding test coverage to AI-built apps**, particularly E2E and property-based tests with pre-commit/pre-update hooks.
- **People managing long-running AI tasks remotely** who need to check in and redirect agents from a phone while away from their computer.
- **Anyone with accumulated Claude skills/context** that was written for older models and needs pruning to work better with newer ones.

---

## Patterns & frameworks

**The Five-Phase Build Loop (Setup → Design → Iterate → Verify → Automate)**
A repeatable project structure: set up a coordinator project with clear "done" criteria, research and design before building, build multiple threads in parallel, verify with layered tests, then automate recurring tasks and extract reusable skills.

**Coordinator + Worker Thread Model**
One project thread acts as a coordinator that spawns and manages multiple worker threads (cloud or local). The coordinator receives status updates from workers and routes human input back to the right thread. Scales work without requiring the human to context-switch between threads.

**Define Done in Project Instructions**
Writing an explicit definition of "done" (link to live app + screenshot + test results) in project settings causes Claude to self-verify and loop until criteria are met before reporting back to the human. This is the single highest-leverage project setting.

**The Test Pyramid for AI-Built Apps**
Layered testing strategy: (1) E2E tests simulating real user flows — highest priority; (2) property tests for invariants that should never break; (3) unit tests for small code pieces; (4) differential tests for migrations; (5) LLM-as-judge for subjective quality; (6) code review as a final gate. For most apps, E2E + property tests cover the majority of risk.

**Fix → Test → Hook Triad**
Every bug fix should trigger three actions: fix the bug, add a regression test for it, and add a pre-update hook so that test runs automatically on every future change. Prevents regressions from silently re-entering the codebase.

**Rule of Three for Failing Tests**
If a test fails three consecutive times, do not keep looping — escalate to human review. Used by the Claude Code team internally. Recognizes that repeated failure often signals a flawed test or flawed plan, not just a flawed implementation.

**Project Retro → Skills Extraction**
After completing a project, ask Claude to review all conversation threads and suggest reusable skills to build. Mirrors an engineering team retrospective. Prioritize skills for workflows you'll repeat often; skip one-off tasks.

**Voice + Remote Control for Async Steering**
Combining voice dictation with remote control (enabled in profile settings) lets you give natural-language instructions and review agent output from a mobile device, making it possible to manage long-running builds without being at a desk.