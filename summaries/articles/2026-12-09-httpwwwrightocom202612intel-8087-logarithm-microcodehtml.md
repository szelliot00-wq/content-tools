# The Intel 8087 chip: logarithm algorithms

Source: http://www.righto.com/2026/12/intel-8087-logarithm-microcode.html

## Summary
Ken Shirriff's article reverse-engineers the Intel 8087 floating-point coprocessor's logarithm implementation, tracing the algorithm's history from Henry Briggs' 1617 log tables through CORDIC to the chip's microcode. The 8087 uses a hybrid approach: a CORDIC-style pseudo-division loop to reduce the argument, a Padé rational polynomial approximation to handle the remainder with high accuracy, then a pseudo-multiplication loop to accumulate the result. The article also examines and debunks the claim that Richard Feynman invented this algorithm during the Manhattan Project.

## Key takeaways
- The 8087 provided ~100x speedup over software floating-point; its two logarithm instructions (`FYL2X`, `FYL2XP1`) were its slowest and most complex, taking 700–1100 clock cycles.
- The algorithm's lineage traces to Henry Briggs (1617), who computed logs by factoring numbers into terms of the form `1+q/10^i` — the same digit-by-digit, shift-and-add-with-table approach that CORDIC and the 8087 use in binary.
- The core algorithm uses CORDIC-style **pseudo-division** (multiply by factors `1+2^-k` using bit shifts, record quotient bits) followed by **pseudo-multiplication** (accumulate precomputed `log2(1+2^-k)` constants in reverse order to minimize rounding error).
- A **Padé [2,2] approximation** handles the remaining residual, boosting accuracy from ~2^-16 to ~2^-64 — accounting for roughly 38% of total execution time but essential for the chip's precision.
- The claim that Feynman invented this algorithm at Los Alamos is considered highly dubious: the IBM machines there used decimal arithmetic (not binary), and Feynman never mentioned it in his own detailed writings about that work.
- Floating-point expert William Kahan provided "strong guidance" to the 8087 team and later won the 1989 Turing Award; the 8087 was declared an IEEE Milestone in 2023 for founding IEEE 754.
- `FYL2XP1` (log of `x+1`) exists specifically to preserve precision for arguments near 1, where passing `x+1` to `FYL2X` would lose significant bits to cancellation.