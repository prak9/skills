---
name: tdd
description: Write a focused failing test before fixing a bug, then prove it passes after the fix. Use only when the user explicitly asks for TDD, a failing test, or a regression test, OR when the bug has an obvious cheap local test target. Skip when the test path is unclear, expensive, integration-heavy, or not requested.
---

# TDD Bug Fix

When fixing a bug with a clear, cheap test path, make the broken behavior executable before changing production code. The goal is a focused regression test that fails before the fix and passes after it.

Do not force a test when it would be impractical. If the available test would require broad harness setup, brittle mocks, slow end-to-end infrastructure, production-only state, vague reproduction steps, or large unrelated fixture churn, skip adding a new test and use the closest useful verification instead.

## Workflow

1. **Understand the bug or behavior & read domain language.** Check `GLOSSARY.md` and local ADRs if present so test names match domain vocabulary. Identify the intended behavior, current behavior, affected path, and smallest observable reproduction.
2. **Agree the public seam first.** Pick the narrowest public boundary (seam) where behavior is observable without reaching into internals. State the proposed seam with a one-line note on **what it catches and what it misses** before writing tests. If no practical test path is obvious, do not create one from scratch just to satisfy the workflow.
3. **Write one failing test (vertical tracer-bullet slice).** Add one focused test that encodes intended behavior from an independent oracle (known-good literal, worked example, or spec)—never horizontal-slice by writing all tests upfront before any implementation.
4. **Run the new test before fixing.** Confirm it fails for the intended reason. If it passes or fails for an unrelated reason, correct the test or reproduction before editing production code.
5. **Implement the minimal change.** Make the smallest production change that turns that single test green while preserving nearby contracts.
6. **Rerun and repeat.** Confirm the test passes alongside nearby checks, then move to the next vertical slice. Keep broad structural refactoring separate from the red → green cycle.

## If A Failing Test Is Impractical

Use the closest executable regression check instead: a targeted script, manual reproduction command, browser automation, snapshot comparison, log assertion, or focused integration check.

**Prefer no new test over a bad test.** A bad test mostly tests mocks, encodes current implementation details, depends on timing or unrelated global state, needs expensive infrastructure for a small fix, would still pass if the function returned nothing, or would be deleted immediately after proving the fix.

## Guardrails

- Test behavior the way a user/caller observes it, not internal implementation details.
- For high-value or subtle logic, use **mutation checks** (e.g., mutating a branch/condition or running a mutation tester) to prove assertions actually **kill surviving mutants** rather than inflating line coverage; delete genuinely unreachable dead code.
- Do not change tests merely to match a wrong implementation.
- Do not weaken existing assertions unless expected behavior genuinely changed and the reason is clear.
- Keep the regression test focused on the bug; avoid broad fixture churn or unrelated coverage expansion.
- If the bug is flaky, make the test deterministic where possible and document the signal locked down.
- If the bug exposes a broader failure class, land the focused regression path first, then consider sibling coverage.

## Final Response

Report the evidence, not just the outcome:
- Name the failing-before test or executable check and the failure it produced.
- Name the passing-after test run and any nearby validation performed.
- If failing-before evidence could not be demonstrated, state why and describe the closest regression check used instead.
