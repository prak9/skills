---
name: how
description: Explain how something works in this codebase by exploring code and producing a clear architectural explanation. Optionally critique the architecture for issues.
---

# How

> Upstream: adapted from `poteto/how` (MIT License; see `LICENSE`).

Explore the codebase to answer "how does X work?" at the level of a senior engineer onboarding onto a subsystem—enough to build a working mental model, not annotated source code.

Two modes:
1. **Explain** (default) — explore and produce a clear architectural explanation.
2. **Critique** — run Explain first, then spawn independent read-only critics to identify architectural issues.

## Explain Mode

1. **Scope & complexity:** parse the target subsystem/flow; if ambiguous, state your best interpretation and start exploring rather than blocking on questions.
   - **Simple** (single module/utility): explore and explain directly in one pass using `references/explainer-prompt.md` for structure.
   - **Complex** (multi-file/cross-service subsystem): decompose into **2–4 non-overlapping exploration angles** (e.g., data/state model, execution/render pipeline, storage/infra) and launch parallel read-only explorer subagents in one turn. Lean simple when unsure.
2. **Explore (complex only):** give each read-only explorer `references/explorer-prompt.md` plus its assigned angle. Explorers read actual code (never guess from filenames), trace input → output / trigger → effect without hand-waving, and return components, traced flows, files read, and non-obvious gotchas.
3. **Synthesize & present:** reconcile overlapping/conflicting explorer findings into one coherent explanation (following `references/explainer-prompt.md`). Adapt these sections to fit the question (omit unneeded ones):
   - **Overview** — 1–2 paragraphs: what it does and why it exists.
   - **Key Concepts** — essential types/abstractions only.
   - **How It Works** — step-by-step prose flow with file/function pointers (only include snippets when genuinely clarifying).
   - **Where Things Live** — brief map of entry files/directories.
   - **Gotchas** — non-obvious invariants, sharp edges, historical quirks.

## Critique Mode

Triggered when the user asks for architectural issues, risks, or improvements:

1. **Explain first:** run Explain Mode so the explanation stands on its own.
2. **Parallel independent critics:** spawn 2–3 read-only critic subagents in one turn (across distinct available models/tiers when supported) using `references/critic-prompt.md` and `references/critique-rubric.md`, passing the Step 1 explanation and relevant file paths so they read real code without re-exploring from scratch.
3. **Pragmatic lead verdict:** categorize findings below the standalone explanation—**Act on** (fix now), **Consider** (real concern, unclear ROI), **Noted** (low-priority valid observation), and **Dismissed** (wrong, missing context, or style preference).
