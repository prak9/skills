# Framing, Unknowns, Preferences, And Readiness

Read this file before execution when directions are open, unknowns/tacit criteria could flip the plan, tradeoffs conflict, or a readiness gate is needed. Stop once the solution space is bounded enough to execute; exhaustive certainty is not the goal.

## 1. Concept Refinement & Empirical Prototypes

Use only when a raw idea has materially different directions (`Idea -> Confirmed brief -> Lite or Full plan`):

- Restate the idea as an observable problem for a named user or operator; inspect existing specs, entry points, tests, and docs before proposing options.
- Compare viable directions on **user value** (painkiller vs. vitamin), **feasibility** (cost and hardest unknown), and **differentiation**. For each serious direction, name what must be true, what could kill it, and what is intentionally ignored. Do not keep rejected alternatives as plan state.
- Avoid adversarial review on abstract paper plans alone. When API ergonomics, state transitions, or UI feel is the crux, use **empirical design artifacts**: draft a concise caller-facing README first, or build an **isolated throwaway prototype** matched to the question—for **logic/state**, a single double-clickable HTML file with free-play buttons, guided walkthroughs, and full visible state after every action; for **UI**, 2–3 radically different variants on one route behind a URL-param/floating switcher (no tests, no persistence, no abstractions). Deliver the **design decision** on `main` (optionally committing the throwaway prototype to a separate throwaway branch as a linked primary-source pointer, never merging prototype code into `main`).
- Keep the confirmed brief minimal: observable problem & target user, observable success, chosen direction & why, locked constraints & non-goals, and open assumptions that can still change execution. When a fuzzy domain term crystallizes during framing, record it inline in `GLOSSARY.md` (terms only); write an ADR only when a decision is **hard to reverse**, **surprising without context**, and the **result of a real trade-off**. For a new or changed user/Agent workflow, include the core journey (starting state, interface actions, observable result, failure/recovery) mapped to acceptance evidence and delivery docs. Name adoption/operating ownership only when the requested outcome explicitly extends beyond bounded delivery.

## 2. Unknowns, Intent Debt & Hypothesis-First

Use the four lenses to search—not to build a permanent four-bucket inventory (once discovered, route items into existing constraints, assumptions, decisions, risks, blockers, or reflections):

| Lens | Meaning | Route |
|---|---|---|
| Known knowns | Explicit facts, preferences, accepted evidence | Keep execution-relevant items; verify drift-prone claims. |
| Known unknowns | Recognized open questions | Research from evidence, assign cheapest probe, or block only the dependent action. |
| Unknown knowns | Tacit criteria recognized when shown | Surface via contrasting prototypes, concrete references, or one-at-a-time interviews. |
| Unknown unknowns | Unconsidered factors | Run a **blind-spot pass** across code, tests, config, history, boundaries, failure paths, ops, and security. |

**Anti-cognitive-surrender rules before execution:**
- **Surface intent debt:** explicitly name undecided audience, out-of-scope items, and definition of done instead of silently filling in defaults behind a polished draft.
- **Hypothesis-first:** on non-trivial or high-stakes tasks, record a concise initial hypothesis (even a rough one) before delegating exploration or design, so fluent output does not anchor judgment (in Lite plans, record it under `Material assumptions` or `Active unknowns` rather than inventing a new section).
- **Primary sources over summary chains:** inspect and pass raw primary artifacts (source code, specs, raw data, logs) rather than chaining summaries of summaries across agents.
- **Two-round reset:** if a second round of prompt or plan tweaks still misses the mark, stop patching constraints and rewrite the request/contract cleanly from intent.

**During implementation:** when an edge case or contradiction appears, classify it as fact, human preference, or new risk; investigate facts first; take the conservative reversible option inside negotiable space and record assumption + reversal condition in the active node (`program.md` in Lite; active task package and `memory.md` in Full/Loop—never create a parallel `implementation-notes.md`). Pause only the dependent action if resolution moves a locked bound, scope, acceptance rule, or retained human decision.

## 3. Preferences & Tradeoff Contract

Read repo instructions, rules, skills, and accepted decisions before asking for preferences already recorded there. Classify only preferences that change execution:

| Axis | Values | Rule |
|---|---|---|
| Scope | Strategic / Tactical | Inherit repo/firm strategic defaults; record project-specific overrides in the program without silently contradicting defaults. |
| Form | Declarative / Imperative | State outcome and threshold when method is open; lock method only for fragile, high-stakes, or standardized boundaries. |
| Strength | Locked / Negotiable | Escalate before violating a lock; delegate choices inside negotiable space. |

Record the smallest useful contract (inline in Lite; `PREF-*` IDs in Full only when cross-referenced across tasks): **Strategic defaults**, **Tactical objective**, **Imperative bounds** (paired with rationale), **Negotiable space**, **Material assumptions**, and **Escalate when**. Rank tradeoffs with measurable bounds instead of asking for an unqualified "best"; if a prescribed path is dominated on its own objective, surface the alternative with evidence rather than silently overriding the lock.

## 4. Pre-Execution Grill & Readiness Gate

Use only when an unresolved judgment or evidence gap could flip scope, method, risk, or proceed/stop (`Not required: <reason>` when accepted, directly observable, and no hidden decision is material):

1. **Restate before acting (indirect prompting):** restate noisy threads, bug reports, or tacit workflows in plain language without importing unverified guesses about the cause.
2. Name the decision that flips on pass/fail, the 1–2 uncertainties capable of flipping it, and the evidence that permits, stops, or redirects execution.
3. Put the cheapest belief-changing check before broad implementation; ask one consequential question at a time only when its answer changes the plan (not a questionnaire).

| Core Readiness Field | Meaning |
|---|---|
| Decision this work informs | Action changed by a pass or fail |
| Key uncertainty / hypothesis | Material uncertainty or falsifiable claim |
| Pass / fail evidence | Evidence that permits, kills, pauses, or redirects |
| Cheapest informative check | Smallest test that can change belief |

Add data quality, baseline, operational constraints, `False-positive loop`, or retained human judgment only when material. Set `Ready` once core fields are concrete, contradictions are bounded, and the cheapest informative check is the first node.
