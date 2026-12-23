# Show HN: Elda – Erlang with a simpler syntax and a live-reloading shell

Source: https://github.com/otthe/elda

## Summary
Elda is an experimental language front-end for the Erlang compiler, hosted on GitHub by user "otthe." It aims to make Erlang more accessible by offering a simpler, more approachable syntax while retaining full interoperability with Erlang/OTP — Elda and Erlang code can call each other freely. The project includes a live-reloading shell, a rebar3 plugin, and VS Code syntax highlighting support.

## Key takeaways
- Elda compiles to Erlang bytecode and is fully interoperable with existing Erlang/OTP code — no rewrites needed.
- It requires Erlang/OTP 25+ and rebar3 to install and run.
- Single-file execution is supported with no project setup (`elda run hello.elda`), lowering the barrier to entry.
- A VS Code extension provides syntax highlighting, installable from a local build.
- The project is currently experimental/early-stage (2 stars, 0 forks at time of posting).
- It is open source under the Apache-2.0 license.