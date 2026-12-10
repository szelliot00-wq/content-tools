# Claude Explore and Profiles Are Here! Everything You Need to Know in 20 Min

Video ID: `gr3IisyT_mg`

## Summary
This video covers Anthropic's new Claude Explore page and Profile feature for Ultra subscribers, using three hands-on artifact builds (dynamic slides, 3D holiday cards, and a year-in-review) to demonstrate how to create shareable, polished HTML artifacts. The creator's core argument is that great artifacts require iterative feedback and thoughtful user onboarding — not one-shot prompting. It's most relevant to Claude Ultra subscribers, product builders, and content creators who want to publish and share interactive tools built with Claude.

## Key insights
- **Claude Explore** is Anthropic's curated gallery of the best community-built artifacts, organized into Team, Creative, and Personal categories.
- **Claude Profile** is a personal page (available to Ultra subscribers) where you can showcase your best artifacts; claim your handle at `claude.ai/explore?create`.
- Artifacts support viewing images/videos/animations and app-like interaction, but users must **clone** an artifact to save their own data, chat with Claude inside it, or connect their own apps.
- The most important UX pattern for shareable artifacts: **prompt users to clone it as the very first action** in your onboarding UI.
- Publishing to your profile requires clicking Share → "Add to Profile"; Anthropic does a safety review that can take minutes to a couple of days before it appears publicly.
- When you update an artifact, you must **manually republish** it to update the public profile version.
- The dynamic slides artifact was built by giving Claude a "slide scale" prompt encouraging maximum creativity, pointing it to examples of visually impressive decks, and iterating heavily — not one-shotting it.
- Slides are exported as **HTML files** that open in any browser, making them portable without PowerPoint.
- The 3D holiday card was built by **cloning an existing Explore artifact** (Felix Signable's e-card) and modifying it — a recommended approach for getting started.
- A key tradeoff the creator navigated: email delivery vs. shareable link — they chose a **copyable link** that works even without a Claude account.
- The year-in-review artifact works by having the user clone it, then paste a special prompt into a new Claude chat that pulls their conversation memory and connected apps (GitHub, Slack, email) to generate a personalized review.
- Data privacy for the year-in-review: no data is shared until the user actively clones and runs the artifact themselves.
- The creator used a **screen recording of Granola's year-in-review** as a visual reference to show Claude what "good" looks like — a highly effective feedback technique.
- The creator had **343 working sessions with Claude** in the past year, with 9am as peak usage time.
- Favorite community artifacts highlighted: Kudos Garden (team recognition), Team Magazine (monthly HTML recap), New Hire Onboarding Guide (gamified mountain climb), Seating Rearrangement Planner, Professional Photo Editor (Photoshop-lite), Garden Planner, 3D Budget/Financial Projections, Living Cutaways of historical places, Geology Simulator, and Black Hole Simulator.
- The creator explicitly advocates **giving Claude creative freedom** over prescribing boring templates, citing that the best AI outputs come from open-ended prompts.
- Asking Claude to **review its own work and suggest improvements** is a recommended best practice — Claude will often surface polish ideas you wouldn't think of.

## Use cases
- **Content creators and educators** who want to replace static slide decks with dynamic, animated HTML presentations.
- **Teams** looking to build internal tools like kudos boards, monthly magazines, or onboarding guides without engineering resources.
- **Claude Ultra subscribers** who want to establish a public portfolio of AI-built tools and mini-apps.
- **Anyone learning a new topic** who wants an interactive, visual experience instead of reading static text (e.g., historical cutaways, geology simulations).
- **Developers and PMs** who want to rapidly prototype interactive tools (photo editors, financial planners, garden planners) using HTML artifacts.
- **People who use AI heavily** and want a Spotify Wrapped-style year-in-review of their AI usage patterns and work themes.
- **Holiday card senders** who want a personalized, shareable 3D card that recipients can open without a Claude account.
- **Anyone starting from scratch** who wants to shortcut artifact creation by cloning and modifying existing Explore artifacts.

## Patterns & frameworks

**Iterative Artifact Development Loop**
Build a rough first version → give specific feedback → show Claude examples of what "good" looks like (screenshots, screen recordings, links) → ask Claude to review its own output and suggest improvements → repeat. The creator explicitly frames this as "giving a damn" rather than expecting one-shot results.

**Clone-and-Modify Pattern**
Instead of building from scratch, find an existing artifact on Explore that is close to what you want, clone it, and prompt Claude to adapt it for your use case. Reduces initial complexity and leverages community work.

**Onboarding-First Design**
When building artifacts for public use, design the first screen to: (1) demonstrate the artifact's value with a "wow factor" contrast (e.g., boring slide vs. dynamic slide), and (2) explicitly prompt the user to clone the artifact before doing anything else. This drives adoption and enables personalization.

**Creative Freedom Prompting**
Give Claude a loose "scale" or style brief (e.g., "be as creative as possible with slide templates") rather than prescribing a specific design. Point to external examples of impressive work as inspiration. The model performs better with creative latitude than with rigid templates.

**Tradeoff Evaluation Prompt**
When facing a design decision (e.g., email delivery vs. shareable link), explicitly ask Claude to evaluate the tradeoffs between options before committing. This surfaces practical constraints early and leads to better design decisions.

**Reference Video/Screenshot Feedback**
To communicate a desired visual style, record or screenshot an example of a comparable product (e.g., Granola's year-in-review) and share it directly with Claude as a reference. More effective than describing style in words alone.

**Self-Review Prompt**
After Claude produces a working artifact, ask: *"This is good — what additional polish should we make?"* Claude will generate a prioritized improvement list; the creator then selects which suggestions to act on. Treats Claude as a collaborator with its own quality judgment.