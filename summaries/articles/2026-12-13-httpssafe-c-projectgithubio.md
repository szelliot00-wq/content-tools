# Memory safe C and C++, checked at compile time

Source: https://safe-c-project.github.io/

## Summary
This article introduces Safe C and Safe C++, compile-time tools that enforce memory safety on existing C/C++ codebases without requiring a language switch. They work as a static checker layered on top of your existing compiler, rejecting unsafe patterns (raw pointers, pointer arithmetic, use-after-move) and suggesting concrete fixes. The rules are formally proved in Lean and validated against real CVEs and the NIST Juliet test suite.

## Key takeaways
- **No language migration required** — Safe C/C++ check a subset of ISO C and C++; your existing compiler and build system are unchanged.
- **Incremental adoption** — run as a CI static check, fix errors at your own pace, and mix checked/unchecked files using `__unsafe {}` blocks for legacy code.
- **Compile-time guarantees** — lifetimes, moves, and thread safety are checked at compile time; runtime overhead is limited to bounds checks the compiler cannot eliminate.
- **Actionable errors** — every violation includes a suggested fix (e.g., replace a raw pointer + length with `std::span`), making fixes suitable for automated tooling or coding agents.
- **Formally verified** — 46 rules proved in Lean, 8,330 NIST Juliet cases passed, and 21/21 real CVEs blocked.
- **C support included** — `safecc` adds ownership annotations (`_Owned`, etc.) as macros, so annotated C files still compile with any standard C compiler.
- **Performance parity with Rust** — the safety model targets the same compile-time cost as Rust's borrow checker, with minimal runtime overhead.