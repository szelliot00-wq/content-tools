# Dav1d 1.6.0 Concorde

Source: https://jbkempf.com/blog/2026/dav1d-1.6.0/

## Summary
dav1d 1.6.0 "Concorde" is a new release of VideoLAN's AV1 decoder, focused primarily on C-level improvements rather than assembly. The headline change is a reworked thread scheduler that dramatically improves multi-core scaling, alongside memory usage reductions and several bug fixes. The release also includes targeted assembly optimizations for x86 and ARM64 platforms.

## Key takeaways
- **Scheduler overhaul**: A new lock-free scheduler wakes threads only when work is available, reducing context switches by ~95% at 64 threads. This yields ~40% more decoding throughput at 64 threads (1,500 → 2,120 fps on 1080p), and performance now scales continuously instead of plateauing or regressing at high thread counts.
- **Two-pass threading fix**: Loop filter mask creation was moved from the serial first pass to the parallelizable second pass, allowing the next frame to start sooner — the more cores, the bigger the benefit.
- **Memory reduction**: Block data is now packed compactly instead of storing full structs for every 4×4 block, saving 6–17% peak memory at 1080p. Lower memory usage also brings a 2–3% speed improvement via fewer cache misses.
- **ARM64 gains**: Prefetching reference frames in 10-bit motion compensation cuts total decoding time by 24–31% on in-order cores (Cortex-A53/A55), which are common in budget phones and TVs.
- **x86 improvements**: Removing slow gather instructions from AVX2 film grain code makes those functions ~2× faster; previously AVX2 was slower than SSSE3 on many CPUs.
- **Future direction**: Most active development has shifted to dav1d's successor, dav2d, but dav1d will continue to be maintained since AV1 has a long lifespan ahead.