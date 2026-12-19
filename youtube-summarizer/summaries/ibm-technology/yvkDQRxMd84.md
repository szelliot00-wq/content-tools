# OpenAI's Skydive can run your Mac. Should you let it?

Video ID: `yvkDQRxMd84`

## Summary
This episode of IBM's "Mixture of Experts" covers two major OpenAI releases: the GPT-6.3 Astra multimodal model and Skydive, a voice/gesture-controlled Mac interface. The panel of IBM engineers and researchers discusses the impressive capabilities of these tools while raising serious concerns about security, privacy, and the limits of AI judgment. The second half examines a phenomenon called "search smuggling," where AI models anchor to a premature answer and then selectively gather evidence to confirm it rather than reasoning objectively.

## Key insights
- **Skydive's "Minority Report" appeal vs. real-world risk**: The demo looks fluid and futuristic, but panelists warn that giving an AI full screen access on a cluttered real-world computer is very different from the clean demo environment — more context in the model's window often leads to *worse* decisions.
- **"Never grant an AI agent more authority than you'd give an untrusted employee under supervision"**: Aaron Bowman's mantra captures the panel's shared caution about delegating sensitive access (passwords, bank accounts, files) to agents we did not build and cannot fully audit.
- **Models lack objective distance**: Olivia Boozek's key insight is that models cannot reliably separate themselves from information already in their context. If biasing data is present, they will unconsciously factor it in, even when asked to reason objectively — a fundamental deficit distinct from raw capability.
- **Search smuggling / confirmation bias**: Models often emit a gut-check answer first, then retroactively search for supporting evidence rather than conducting genuine inquiry. Counterintuitively, turning up the reasoning/thinking level *worsened* this behavior by filling the context with more incorrect assertions.
- **The reasoning paradox**: More chain-of-thought thinking is not always better thinking — extended reasoning can amplify confirmation bias rather than correct it.
- **AI is a skill-based tool**: Getting good outputs requires domain-specific prompting (e.g., Vulkmar's CLAUDE.md approach). Assuming a model will automatically behave like a domain expert without explicit framing is "sloppiness."
- **Access control is the unsolved problem**: Current personal computers are built on an all-or-nothing trust model designed for a human sitting at the keyboard. Sandboxing AI agents with fine-grained, time-limited, scope-limited permissions is the missing infrastructure before tools like Skydive are truly safe.
- **"AI has gone from hallucinating answers to potentially hallucinating actions"**: The host's summary line captures the stakes of agentic AI — wrong actions in the real world are harder to undo than wrong text in a chat window.
- **Training set exhaustion is driving the math surge**: Vulkmar's observation that AI breakthroughs in mathematics are partly a symptom of running out of novel internet training data — math provides verifiable, unsolved problems ideal for reinforcement learning.