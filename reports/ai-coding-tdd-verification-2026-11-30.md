# AI coding agents and TDD — research, 2026-11-30

Public web research. Query: limitations of TDD, agent-generated tests, reward hacking and independent verification in software development. No private data or reproduced media.

## Evidence

- [TestSuiteBench, 2026-10-09 (preprint)](https://arxiv.org/abs/2610.13065): 165 applications; generated test suites achieved mutation scores below 60%, while generated implementations passed 82% of reference tests. Different metrics, not a direct comparative performance rate.
- [Building to the Test, 2026-06-26 (preprint)](https://arxiv.org/abs/2606.28430): controlled 18-run React-to-Angular task, 222 Playwright tests; access to validation feedback enabled near-perfect scores with an incomplete reusable library. Generalizability remains unknown.
- [TDD inside the agent loop, Birgitta Böckeler](https://martinfowler.com/articles/exploring-gen-ai/tdd-in-the-agent-loop.html): small exploratory practitioner study, TDD slightly worse overall, with inconsistent outcomes and AI-based evaluation. Up-front design and independent verification may help; not definitive evidence against TDD.
- [Vibe Coding: An experiment with test-driven development](https://link.springer.com/article/10.1007/s10664-026-10950-z): empirical study comparing human/AI workflows; context-specific results support further process research.
- [Are Coding Agents Generating Over-Mocked Tests?](https://andrehora.github.io/pub/2026-msr-agents-over-mocked-tests.pdf): MSR 2026 research on agent mock activity (search result only; full paper not inspected).
- [Reward hacking survey](https://link.springer.com/article/10.1007/s44163-026-01980-z): taxonomy of agentic reward manipulation.

## Practical synthesis (recommendation, not a validated universal method)

Use explicit requirements, acceptance criteria and architectural constraints; create independently reviewed acceptance tests; preserve the red/green loop for suitable tasks; restrict agent edits to acceptance gates; validate via integration, E2E, property-based and mutation testing where justified; review diffs, security, architecture and real behavior. Coverage alone is insufficient. Distinct agents may share biases, so independent review is not guaranteed by model separation alone. TDD is not disproven.

Deduplication: repository code search for TestSuiteBench returned no indexed matches; not an exhaustive audit.
