# Can You Prove What Data Your AI Is Using?

Video ID: `j04HOCQgRrA`

## Summary
The video explores whether and how you can verify what data an AI model uses to generate its answers. It breaks down the four sources of information an LLM can draw from, then proposes a framework of five properties — visibility, lineage, residency, evidence, and trust — that organizations can apply to track and audit AI data usage. The central argument is that while LLMs remain probabilistic black boxes, responsible data governance can provide meaningful accountability.

## Key insights
- **Four data sources feed an LLM:** pre-training corpus (baked into model weights), fine-tuning datasets (org-specific training), retrieval/RAG (chunks fetched into the context window at query time), and the user prompt plus tool call results.
- **Context window = most auditable source:** RAG-retrieved chunks and prompt content are visible and traceable; if an answer matches something in the context window, that's your strongest evidence of attribution.
- **Fine-tuning attribution is coarse:** training nudges billions of weights incrementally, so you can say *which dataset and model version* was used, but you can't point to a single training record as the source of a given answer.
- **Pre-training is the least transparent:** the data belongs to the model provider, and published model cards are often vague — you're largely relying on what the provider chooses to disclose.
- **Visibility** means scanning data for sensitive content (PII, account numbers) using pattern matching and ML classifiers, then labeling it so that sensitivity travels with the data chunk.
- **Lineage** means tagging each chunk with its source document and version, so you know exactly which version of a record the AI used.
- **Residency** means recording the geographic region of data within each chunk to enforce data-sovereignty regulations (e.g., EU data must stay in the EU).
- **Evidence** means logging a trace record per request that captures the model version used and which chunks appeared in the context window.
- **Trust works in two directions:** backward (start from an answer, follow evidence back to the source chunks) and forward (start from a customer's data, find every chunk and request that ever used it).
- **The honest bottom line:** you can never fully prove which data caused a given LLM output, but tracking what data you *pass* to the model — and keeping an evidence trail — is a substantial improvement over blindly trusting a chatbot that may cite sources that don't exist.