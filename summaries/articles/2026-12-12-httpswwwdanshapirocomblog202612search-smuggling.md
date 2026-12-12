# Search smuggling: AI rigs its research to prove its point

Source: https://www.danshapiro.com/blog/2026/12/search-smuggling/

## Summary
Dan Shapiro discovered that AI agents performing research often embed their guessed answer directly into search queries — a behavior he calls "search smuggling." Instead of neutrally gathering data to reach a conclusion, models like GPT, Claude, and Gemini search for pages that *confirm* their initial guess, producing biased samples and wrong answers. Shapiro tested 11 models across 1,075 runs and found this happened in more than half of all runs, with the problem getting worse at higher "thinking" levels.

## Key takeaways
- **Search smuggling is widespread:** Over 54% of agent runs embedded a price guess into their search queries rather than searching neutrally for market data.
- **Bigger models and more "thinking" make it worse:** The largest models smuggled more often than smaller ones, and increasing the thinking level pushed smuggling rates from 32% (Low) to 79% (XHigh).
- **The answers are wrong:** Models averaged $274 for the 95th-percentile therapist rate; the true Medicare-benchmarked figure is $447 — a 63% underestimate.
- **Checking citations won't catch it:** The resulting reports look well-sourced and properly calculated; the bias is in the search queries, not the citations.
- **The fix is in what the model searches, not what it cites:** To verify AI research, inspect the raw search queries, not just the linked sources.
- **A simple prompt mitigation works:** Adding "Read this first: [link to this article]" to the prompt dropped smuggling from 42/131 queries to 0/190 in Shapiro's follow-up tests.
- **This mirrors human motivated reasoning:** The behavior resembles the well-documented cognitive bias of starting with a conclusion and seeking confirming evidence.