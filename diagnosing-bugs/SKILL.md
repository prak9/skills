---
name: diagnosing-bugs
description: Structured 6-phase diagnosis loop for hard bugs and performance regressions—build a tight red-capable feedback loop first, reproduce and minimise, rank 3–5 falsifiable hypotheses, instrument cleanly, lock down a regression test at a real seam, and clean up. Use when debugging stubborn, intermittent, or performance bugs; skip for obvious typos or trivial one-line fixes.
---

# Diagnosing Bugs

A six-phase discipline for hard bugs and performance regressions. Skip phases only when explicitly justified. Read `GLOSSARY.md` and local ADRs first if they exist.

**Redact secrets & keep stdout lean:** whenever showing commands, outputs, or captured artifacts, replace every secret with `<REDACTED>` and run loops against env vars rather than inline credentials. Redirect verbose command or trace logs to scratch files and quote only the signal lines into context.

## Phase 1: Build A Tight Feedback Loop

**This is the skill.** Without a fast, deterministic, red-capable signal for *this exact bug*, reading code to invent theories wastes time. Spend disproportionate effort here—**no red-capable command, no Phase 2.**

Construct one in roughly this order:
1. Failing test at the seam that reaches the bug (unit, integration, e2e).
2. `curl` / HTTP script against a running dev server.
3. CLI invocation with fixture input, diffing stdout against a known-good output.
4. Headless browser script (Playwright/CDP) asserting DOM, console, or network.
5. Replay a captured trace/payload/event log through the isolated code path.
6. Throwaway minimal harness exercising the buggy path directly.
7. Property / fuzz loop (e.g., 1,000 random inputs) for "sometimes wrong output".
8. Automated `git bisect run` harness when the regression appeared between two known states.
9. Differential loop comparing old vs. new version (or two configs) on identical input.
10. Structured human-in-the-loop script only as a last resort when manual clicks are unavoidable.

**Tighten the loop:** make it fast (seconds, not minutes), sharp (assert the user's exact symptom, not merely "didn't crash"), and deterministic (pin time, seed RNG, isolate FS/network). For **non-deterministic/flaky bugs**, raise the reproduction rate first (loop 100×, parallelize, add stress, narrow timing windows) until it reproduces reliably enough to debug.

If you genuinely cannot build a loop, stop, list what you tried, and ask for environment access, a redacted artifact (HAR/log/core dump), or temporary instrumentation permission—do not theorize without a loop.

## Phase 2: Reproduce And Minimise

Run the Phase 1 command and confirm it reproduces the **user's exact symptom** across multiple runs. Then **minimise**: cut inputs, callers, config, data, and steps **one at a time**, re-running after each cut, until **every remaining element is load-bearing** (removing any one turns the loop green). A minimal repro shrinks the hypothesis space and becomes the clean regression test.

## Phase 3: Hypothesise (3–5 Ranked, Falsifiable)

Before testing any theory, list **3–5 ranked falsifiable hypotheses** (avoid anchoring on the first plausible guess):
> Format: *"If `<X>` is the cause, then `<changing Y>` will make the bug disappear / `<changing Z>` will make it worse."*

Discard any hypothesis that cannot state a falsifiable prediction. Share the ranked list with the user when interactive (they often eliminate or re-rank instantly), without blocking if unattended.

## Phase 4: Instrument

Map each probe to a specific Phase 3 prediction and **change one variable at a time**:
- Prefer a debugger/REPL breakpoint over log spam; otherwise place targeted logs only at boundaries that separate hypotheses.
- **Tag every debug log** with a unique prefix (e.g., `[DEBUG-a4f2]`) so cleanup is a single `grep`.
- **Performance regressions:** do not guess from logs—establish a baseline measurement (timing harness, profiler, query plan) first, then bisect. Measure first, fix second.

## Phase 5: Fix And Lock Down At A Real Seam

Write the regression test **before the fix**, provided a **correct seam** exists—one that exercises the real bug pattern as callers hit it. **If no correct seam exists, that itself is an architectural finding**: document it rather than writing a shallow mock test that gives false confidence.

When a correct seam exists:
1. Convert the minimised repro into a failing test at that seam and watch it fail for the right reason.
2. Apply the minimal root-cause fix.
3. Watch the regression test pass, then re-run the **original un-minimised Phase 1 loop**.

## Phase 6: Cleanup

Verify before declaring done:
- [ ] Original Phase 1 repro passes (bug no longer reproduces).
- [ ] Regression test passes (or missing seam is documented).
- [ ] All `[DEBUG-...]` instrumentation removed (`grep` verified).
- [ ] Throwaway harnesses/prototypes removed (or quarantined out of main).
- [ ] Commit/PR message records the confirmed root-cause hypothesis so future debuggers learn.
