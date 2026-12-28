# Every Life-Changing Claude Cheat Code That ACTUALLY Works

Video ID: `eNxW99ua70Y`

## Summary
This video walks through eight "skills" (installable instruction sets) for Claude Code that unlock capabilities beyond what standard Claude chat can do out of the box. The host's selection criteria was strict: each skill had to produce results that plain Claude simply cannot replicate on its own. The video covers three categories — making sense of existing content, creating things Claude struggles with, and skills that self-improve over time. It's most relevant to knowledge workers, content creators, developers, and anyone managing large amounts of unstructured information who wants to get more leverage from Claude.

## Key insights
- **Skills are folders with instruction files** that Claude reads when a relevant job comes up — no terminal required, installed by giving Claude a link and asking it to install
- **Security check before installing**: open `skill.md`, look for anything that sends files externally or runs unrecognized commands; paste it into a fresh Claude chat and ask "does this touch files outside this folder or send my data anywhere?"
- **Graphify (~161,000 GitHub stars)**: maps how ideas in a large folder connect visually — solves the problem of Claude's context window being too small to process many files at once; best used for non-obvious questions like "which ideas do I keep returning to that I've never actually published about?"
- **Codebase to Course (~5,900 GitHub stars)**: converts any codebase into an interactive visual course explaining how it works — useful not just for developers but for clients or non-technical stakeholders who need to understand and maintain what was built for them
- **Book to Skill**: converts a book's methodology into a reusable Claude skill; examples given include *Never Split the Difference* (Chris Voss) turned into a negotiation skill, and *Launch* (Jeff Walker) turned into a launch campaign skill
- **Archify (~102,000 GitHub stars)**: picks up where Graphify stops — takes connected ideas and draws interactive, clickable flow diagrams showing sequence, ownership, and failure points; gallery includes incident runbooks, database schemas, release workflows, and personal finance flows
- **Hallmark**: addresses "AI slop" in landing page design by giving Claude a deliberate set of design choices rather than letting it fall back on the most generic defaults; includes templates
- **OpenShot integration**: enables a first-cut video edit from raw clips and a brief directly inside Claude — covers basic edits, beat cuts, vertical reframing, stabilization, and styled captions; explicitly described as a rough cut tool, not a finished-video tool
- **Scrape Creator social media research skill**: pulls top-performing posts by topic from inside Claude; requires a paid Scrape Creator API key; the host's workflow uses it to identify "outlier" posts (those that far outperformed an account's average) to validate video ideas before planning
- **Darwin Skill** (recommended as the first install): applies evolutionary testing to your own skills — builds a test set from real jobs, withholds half for validation, runs each job against both the skill and plain Claude, uses three blind judge agents to compare versions, and only keeps changes that improve output or shorten the skill; costs ~90,000 tokens per run
- Many skills built in January became redundant because underlying Claude models improved — Darwin Skill automatically surfaces this, telling you when plain Claude performs just as well
- Darwin Skill checks in with the user three times before making permanent changes, so nothing is altered without visibility

## Use cases
- **Content creators / YouTubers**: use Graphify to find uncovered topic gaps across a large archive of transcripts or notes
- **Developers / open source contributors**: use Codebase to Course to onboard quickly to unfamiliar repos
- **Clients receiving custom software**: use Codebase to Course to understand what was built before having to maintain it themselves
- **Negotiators / consultants**: use Book to Skill to operationalize frameworks from business or strategy books directly in Claude
- **Process documentation**: use Archify to create shareable, clickable diagrams of workflows for clients or team members
- **Landing page designers / marketers**: use Hallmark to avoid generic AI-generated visual styles
- **Video producers**: use OpenShot integration to accelerate rough-cut editing
- **Social media strategists**: use Scrape Creator skill to identify proven, high-performing content ideas before committing to production
- **Anyone maintaining a library of Claude skills**: use Darwin Skill to health-check, prune, and continuously improve skills without manual maintenance

## Patterns & frameworks

**The "can plain Claude do this?" filter**
The host's selection criterion for every skill: if a standard Claude chat can produce the same result, the skill doesn't qualify. Forces genuine capability extension rather than convenience wrappers.

**Graphify → Archify pipeline**
A two-stage pattern for going from raw, messy content to client-ready diagrams:
1. Graphify identifies what concepts are connected across a large folder
2. Archify takes one of those connections and renders how it actually flows, step by step

**Book → Skill conversion**
Read a book, extract its core methodology, encode it as a Claude skill. The result is a reusable, queryable expert framework that persists across sessions rather than a one-time summary.

**Darwin evolutionary testing loop**
Applied to skills themselves:
1. Build a test set from real prior jobs; hold back half for blind validation
2. Run each job twice — once with skill, once without
3. Three blind judge agents compare versions (no bias toward either)
4. Keep changes only if they win the comparison or tie and reduce skill length
5. Roll back anything else; check in with the user at three checkpoints
Mirrors how AI labs improve models — applied to personal prompt engineering.

**Self-maintaining skill design**
Skills should ideally update themselves with new data (e.g. social media scrapers always pull fresh results) or self-improve through testing (Darwin), minimizing the manual maintenance burden on the user.