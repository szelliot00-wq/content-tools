# I Connected LangChain to the Live Web with One Document Loader

Video ID: `vtse64ZVWcI`

## Summary
This video is a sponsored tutorial by Daniel demonstrating how to connect LangChain to live web data using the Decodo API package. The core problem addressed is that LLMs are limited to training data and that most useful web pages block automated scraping via 403 errors, CAPTCHAs, and IP bans. Daniel builds a working solution from scratch — a LangChain agent that fetches live prices through Decodo's document loader, then extends it into a RAG (Retrieval-Augmented Generation) pipeline. It is most relevant to Python developers and AI/ML engineers building LLM applications that require up-to-date web data.

## Key insights
- **Standard HTTP requests fail on many target sites**: A plain API call to the demo site returns a `403 status` with a "automated traffic detected" message — essentially useless for an LLM pipeline.
- **Decodo acts as a data access layer**: It sits between the model and the live web, handling blocks, CAPTCHAs, and JavaScript rendering transparently.
- **One package, one API key**: The official `langchain-decodo` Python package is the only integration needed — no custom proxy setup, no custom headers, no scraper maintenance.
- **Four endpoints available in the Decodo API**: Scrape (single page), Map (discover pages across the web), Crawl (multiple pages), and Search (live web search). Note: not all four are exposed in the LangChain package yet.
- **JavaScript rendering must be explicitly enabled**: It is on by default in Decodo's playground but must be turned on manually in code or agent configurations.
- **DecodoLoader returns clean markdown**: Output is markdown rather than raw HTML, which reduces token consumption and improves model readability.
- **RAG pipeline integration**: The loader fetches multiple URLs at once (e.g., laptops and monitors pages), the markdown is chunked, embeddings are computed, and results are stored in a vector store — enabling semantic search over live content.
- **Live data, not training data**: The agent answered "cheapest laptop" and "cheapest monitor" with actual current prices from the site ($129 for the Lumen monitor), not hallucinated or stale figures.
- **Free tier is sufficient to follow along**: Decodo's free plan offers up to 10,000 requests/month with no credit card required.
- **Analytics dashboard included**: The Decodo dashboard shows request counts, success rates, and target endpoints — useful for debugging production pipelines.
- **Decodo's Crawl and Search endpoints can discover new pages dynamically**, enabling pipelines that grow without manual URL management (though these aren't yet in the LangChain package).
- **Legal/ethical reminder**: The presenter explicitly notes this works on public pages and advises checking a website's terms before scraping.

## Use cases
- Building LLM agents that need real-time pricing, availability, or other frequently-changing data
- Replacing manual web scraping maintenance with a managed data-access layer
- Creating RAG pipelines grounded in live web content rather than static document stores
- Developers hitting 403/CAPTCHA walls when trying to feed web data into AI workflows
- Product analysts or researchers wanting LLM summaries of live web pages
- E-commerce monitoring (price tracking, competitor analysis) fed into an AI reasoning layer
- Any LangChain project where model knowledge cutoff is a limitation

## Patterns & frameworks

**Decodo as a Data Access Layer**
A middleware pattern where Decodo sits between the LLM/agent and the public web. It abstracts away anti-bot measures so the developer only interacts with a clean API. The developer provides a URL; Decodo returns structured markdown or JSON.

**DecodoLoader → Chunk → Embed → Vector Store (RAG Pipeline)**
A standard retrieval-augmented generation pattern adapted for live web data:
1. Fetch live pages via `DecodoLoader` (returns markdown documents)
2. Split markdown into chunks
3. Compute embeddings per chunk
4. Store in a vector store
5. At query time, retrieve nearest chunks and pass to the LLM for grounded answers

**LangChain Agent + Tool Pattern**
The agent autonomously decides when to invoke the Decodo tool, calls it with a URL, reads the result, and constructs its answer — no hardcoded retrieval logic needed. This follows LangChain's standard tool-use agent pattern applied to live web access.

**Free-tier Prototyping Pattern**
The tutorial is structured so the entire build — from install through a working RAG agent — runs within Decodo's free plan limits (10,000 req/month, no credit card), lowering the barrier to validating the approach before committing to paid usage.