# Skills vs. Subagents: How AI Coding Agents Divide Work

Video ID: `Ui3NfHhkhZI`

## Summary
The video explains the difference between skills and subagents in AI coding agents, framing both concepts around context window management. Skills inject focused knowledge into the main agent's context, while subagents offload noisy or parallelizable work into their own isolated context windows. The author illustrates the distinction with a concrete "fix failing tests" example, then maps both dimensions onto a 2x2 quadrant to show when to use each — or both together.

## Key insights
- **The context window is the central organizing principle.** Every design decision about skills vs. subagents comes down to what belongs in the main agent's context and what should stay out of it.
- **Skills add knowledge in.** A skill is a markdown file loaded into the main agent's context when its description matches the current task — it carries conventions, rules, or procedures the agent wouldn't otherwise know.
- **Subagents keep noise out.** Subagents run in separate context windows and return only a summary or result, preventing search results, log output, or large intermediate data from cluttering the main agent's attention.
- **Subagents enable parallelism and independence.** Multiple subagents can run concurrently, and a verifier subagent can check work without the bias of having written it ("not grading its own homework").
- **Skills and subagents compose.** A subagent can load its own skill — e.g., a test runner subagent loads a `log-triage` skill — so each agent carries only the knowledge relevant to its own job.
- **The 2x2 quadrant summarizes the decision:** Does the agent need specialized know-how? → Skill. Should the work happen in a separate context? → Subagent. Both? → A skilled subagent. Neither? → The main agent handles it directly.
- **Progressive disclosure keeps skills lean.** Reference files within a skill folder are only loaded when the skill's instructions explicitly point to them, avoiding unnecessary context bloat.