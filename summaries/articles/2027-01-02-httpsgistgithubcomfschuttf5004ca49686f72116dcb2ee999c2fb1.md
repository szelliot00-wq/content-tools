# Blood language: More sweat and tears than proper benchmarking

Source: https://gist.github.com/fschutt/f5004ca49686f72116dcb2ee999c2fb1

## Summary
A developer (fschutt) systematically debunks the marketing claims of "Blood," a new AI-era programming language that launched in late December 2026 with flashy benchmarks. Going claim by claim, they show that Blood's performance numbers are either fabricated, based on rigged comparisons (e.g., single-threaded ripgrep vs. multi-threaded bgrep), or attributable to algorithm choices unrelated to the language itself. The author argues that Blood's hyped launch — complete with a slick AI-generated video and hundreds of Hacker News upvotes — exemplifies a broader trend of AI-assisted projects using misleading benchmarks to manufacture credibility.

## Key takeaways
- **The terminal benchmark was hallucinated**: No public Blood vs. libghostty benchmark exists; independent testing showed Blood at roughly parity, not 60% faster.
- **Compression speedup is algorithmic, not linguistic**: Blood's deflate gains come from borrowing Zstandard algorithms, not from language features — and it blocks streaming compression.
- **JSON and grep benchmarks used unfair comparisons**: simdjson was tested with AVX-512 disabled and slower APIs; ripgrep was forced into single-threaded mode while bgrep ran multi-threaded. Corrected results show modest or no advantage.
- **The 1BRC number appears fabricated**: The Rust baseline was copied from a 2024 README and is now 4x faster than Blood's claimed time.
- **"No lifetimes" is misleading**: Blood just renamed lifetime annotations; the SECURITY.md admits the checker still accepts some unsafe programs.
- **"150ms recheck" cherry-picks syntax checking**: A full dev build took 24.9 seconds, and build times are slower than Cargo for most real workloads.
- **The verification system verifies nothing real**: It checks a hand-written abstract model, never the actual implementation.
- **"Felix's law"**: Every time an AI-assisted project claims massive outperformance of a best-in-class incumbent, the benchmarks are broken.