# The 7 Levels of Claude (and how to level up)

Video ID: `Bv1fmIknjTU`

## Summary
This video presents a 7-level progression framework for getting dramatically better results from Claude, using a YouTube-to-newsletter workflow as the running example. The core argument is that most people plateau at mediocre output quality not because of bad prompts, but because they haven't set up the right infrastructure around Claude — context, rules, examples, validation checks, and automation. The framework moves from basic setup improvements through increasingly sophisticated patterns until Claude self-corrects 9 out of 10 mistakes before you ever see the output. It is most relevant to content creators, marketers, and knowledge workers who run the same type of job repeatedly in Claude.

## Key insights
- **Moving from terminal to desktop app** unlocks diff view (comment on a single line), a browser pane (Claude can see how content renders), and a sidebar showing all sessions — none of which are visible in a terminal workflow.
- **Projects solve the "starting from zero" problem** — a project holds brand voice, audience info, and permanent rules so every new chat thread inherits them without re-prompting.
- **Voice files built from examples outperform rule descriptions.** Instead of writing "friendly but professional," give Claude actual writing samples and ask it to identify what you do. Patterns like starting sentences with "so" or "and" emerge that generic rules never capture.
- **Give two good examples, not one.** A single example causes Claude to copy its structure; two forces it to learn what they have in common. Add one bad example with an explicit explanation of why it fails.
- **Rules must be specific and measurable with justification attached.** "Write a catchy subject line" means nothing; "under 50 characters, naming the video's main idea, because readers are on phones" is actionable. The justification lets Claude infer the reasoning in situations you haven't written a rule for.
- **The rule-writing habit:** keep a note of every fix you make. When the same fix appears twice, spend 30 seconds asking Claude to add it to the relevant skill. Each rule must follow the same specificity standard from level three.
- **Checklists beat rules for catching mistakes.** Boris Cherny (creator of Claude Code) said giving Claude a way to check its own work produces 2–3x better quality. The key is yes/no questions with required evidence, not an open-ended "review this."
- **Anthropic's internal reliability checklist has 39 items,** each with its reasoning and the past mistake that created it. Claude only runs the checks relevant to the current job. As models improve, items are routinely deleted — the list doesn't just grow forever.
- **Difference between rules and checklist boxes:** a rule tells Claude how to do the job; a checklist box makes it verify what it actually did. They often say the same thing — the box catches the case where the rule gets missed.
- **Add a failsafe to checklists:** if something fails after three correction attempts, Claude stops and reports to you rather than looping indefinitely.
- **Test skills against plain Claude regularly.** When tested, most skills built in January were no longer needed because base model quality had improved enough to match them — and stale skills actively slow Claude down by adding irrelevant context it must weigh.
- **Skill testing method:** run the same job three times with the skill and three times without, compare outputs. Anthropic's skill creator tool automates this side-by-side comparison.
- **Level 7 (automation) should only be built on top of levels 5 and 6.** Scheduling a job without validation checks just automates rework — the output still lands needing fixes, now without you there to catch them in real time.
- **At level 7, the content engine reacts to triggers** (e.g., a new video goes live), drafts in the project's voice using the skill's rules, self-validates against the checklist, and delivers a reviewable result to your inbox — runnable on Anthropic's infrastructure with your computer off.

## Use cases
- Content creators running a recurring YouTube-to-newsletter or YouTube-to-social pipeline
- Marketers managing copy across multiple brands who need consistent brand voice per client
- Consultants or agencies producing weekly client reports or proposals on a repeating format
- Solo operators who want their content engine to run while they're unavailable (travel, weekends)
- Anyone who finds themselves making the same manual fixes to AI output week after week
- Teams wanting to reduce review overhead by having Claude self-validate before output reaches a human
- Anyone evaluating whether their existing Claude skills/prompts are still worth keeping as models improve

## Patterns & frameworks

**The 7 Levels progression**
A maturity ladder from raw terminal use to fully automated, self-validating workflows. Each level addresses a specific failure mode: visibility, context persistence, rule quality, iterative rule capture, self-validation, skill hygiene, and automation.

**Voice file from examples (not rules)**
Share actual writing samples with Claude and ask it to describe what you do, rather than writing tone rules yourself. The output is a voice file of observed patterns (specific, authentic) rather than vague adjectives. Use two contrasting good examples + one bad example with explanation.

**Specific-measurable-justified rules**
Every rule must pass three tests: is it specific enough to check? Is it measurable? Does it include the reason? The justification enables Claude to infer the same logic in adjacent situations not explicitly covered by any rule.

**Skill-as-how-to-guide**
A "skill" is a saved, reusable instruction set for a recurring job type (e.g., newsletter production). It holds the step-by-step process, the rules, and the validation checklist. Claude picks it up automatically when that job type comes up.

**Fix-twice-then-rule habit**
Track manual fixes to drafts. When any fix appears a second time, spend 30 seconds asking Claude to encode it as a new rule in the relevant skill. This converts recurring human effort into one-time rule-writing effort.

**Yes/No validation checklist with evidence**
Append a checklist to every skill with binary questions about things that commonly go wrong (e.g., "does every link appear verbatim in the video description?"). Claude must provide evidence for each tick, not just assert compliance. Fails after three retries surface to the human.

**With-skill vs. without-skill eval**
A testing protocol to determine whether a skill still improves output over base Claude. Run the same job three times each way and compare. Delete or trim skills that don't clearly win — they add noise that degrades the skills that do work.

**Trigger-based content engine (Level 7)**
Automation where an external event (video published, file uploaded) triggers a Claude job that drafts, validates against the checklist, and delivers a reviewable artifact — running on Anthropic's cloud infrastructure independent of the user's machine or presence.