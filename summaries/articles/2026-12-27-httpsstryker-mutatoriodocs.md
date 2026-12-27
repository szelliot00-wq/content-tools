# Stryker – What is mutation testing?

Source: https://stryker-mutator.io/docs/

## Summary
Mutation testing is a technique that automatically introduces small bugs ("mutants") into your production code and then runs your test suite against each one. If your tests catch the bug (fail), the mutant is "killed" — a good outcome. If your tests still pass, the mutant "survived," indicating a gap in test coverage. Stryker is a tool that implements this approach for JavaScript, C#, and Scala.

## Key takeaways
- **Mutation testing goes beyond code coverage**: Code coverage only tells you which lines were executed, not whether your assertions actually validate correctness.
- **The core mechanic**: Mutants are injected one at a time; a killed mutant means tests caught it, a surviving mutant means tests missed it.
- **Mutation score matters**: The higher the percentage of killed mutants, the more effective your test suite is.
- **Stryker automates the process**: It finds code to mutate, applies changes (e.g., flipping operators, removing conditionals), runs tests, and reports results per mutant.
- **Surviving mutants reveal missing tests**: A survived mutant points to a specific behavior your tests don't assert — actionable feedback, not just a coverage number.