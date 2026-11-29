# Maintenance, Evidence Validity, And Audit

Read this file when accumulated/conflicting state impairs recovery (Clean), when opting into source-validity snapshots, or when auditing/changing recovery behavior.

## 1. Clean & Automated Slimming

Clean is a periodic compression and alignment pass over durable planning state. Trigger Clean only when recovery is materially impaired: accumulated nodes/runs obscure next actions, `program.md` / active task / `memory.md` / living docs conflict or duplicate state, context budget is exceeded, output is no longer traceable from intent -> evidence, or during Loop `Reflect` when stale hypotheses accumulate. Do not run Clean on every update or add Clean metadata to an already aligned Lite plan. (Existing opted-in `Clean state` / `Last clean` metadata remains binding: resolve `Due` and record a dated pass or `N/A`; `Not run` is not a completed check.)

**Procedure:** scan only the authoritative files needed to reconcile current state -> re-establish single owner per status/decision/next action -> distill repeated lessons into minimal `D-*`/`F-*` -> retire stale/superseded items with stable-ID pointers -> run `scripts/validate_plan.py --strict <project-root>`.

**Preserve vs. Retire:**
- **Preserve:** outcome, locked constraints, acceptance criteria, active blocker, next action, replayable intent -> sensor -> evidence -> residual-risk line, active `D-*`/`F-*`/`RUN-*` IDs, every triggered `R-*` (scope, evidence, wrong/right, successor pointer), raw evidence links, and superseded reasons/pointers. Never rewrite raw evidence.
- **Retire/compress:** duplicated status views, ordinary progress chatter, stale hypotheses, obsolete next steps, and speculative sections.

**Completion Bar:** authoritative files agree; work resumes from `program.md`, active task, and referenced evidence alone; owner can explain and re-judge without chat history; stable IDs/links resolve; retrieval surface does not grow unnecessarily; strict validation passes.

**Automated lossless slimming:** when `program.md` exceeds `300` lines or `5` leading `>` banners, or `memory.md` exceeds `500` lines without an index:
1. Preview: `scripts/slim_plan.py --dry-run <project-root>`
2. Apply: `scripts/slim_plan.py <project-root>` (archives displaced banners, historical sections, and older terminal rows into `archive/program-archive-YYYY-MM-DD.md` and builds `archive/memory-index.jsonl` losslessly).
3. Verify: `scripts/validate_plan.py --strict <project-root>`.

## 2. Optional Evidence Validity Snapshot

Opt-in only for long-running, interrupted, handed-off, or high-risk durable plans (never created by default; Inline never initializes it). Old plans keep their existing evidence links and `validate_plan.py` behavior without needing this JSON contract.

Copy `assets/evidence-snapshot.template.json` after explicitly enabling it. All paths are relative to project root (no parent traversal, absolute paths, directories, or symlinks escaping root). Run:
```bash
python3 <plan-skill>/scripts/check_evidence_snapshot.py evidence-snapshot.json --project-root <project-root>
```

| Status | Meaning | Next move |
|---|---|---|
| `valid_in_recorded_scope` | All recorded inputs, acceptance source, and raw result exist and match SHA-256 | No rerun indicated by snapshot |
| `stale` | Recorded source, test, config, data, acceptance source, or raw result changed | Rerun verifier for affected scope |
| `evidence_missing` | Recorded file or raw result missing | Restore or regenerate evidence |
| `uncheckable` | Malformed, unsafe, or out-of-root path | Repair snapshot before relying on it |

A matching fingerprint proves only unchanged bytes—not behavioral coverage, external stability, or acceptance correctness. Never refresh hashes just to make a stale snapshot pass.

## 3. Audit Checklist & Interruption Probe

Check authority, usefulness, and evidence—not template volume:
- **Surface & authority:** Inline created no files; Lite stays one `program.md`; Full creates task packages just-in-time and keeps task status only in task packages; no hand-maintained derivable views.
- **Readiness & Loop:** refinement/grill used only for material uncertainty; Loop defines intent/actuator/sensor/state/controller, finite budget, finer-than-change verification, independent checker, calibration, and stop rules.
- **Execution & Clean:** completed work has falsifiable evidence + required `R-*`/`None`; blockers name unblock conditions; `scripts/validate_plan.py --strict <project-root>` passes with unique IDs and no unresolved placeholders. (Legacy plans that explicitly declare `Abstraction impact` must still satisfy `none / reuse / new / modify / remove` plus `## Abstraction Gate`; new plans do not require it.)
- **Interruption probe (only when designing/changing recovery behavior):** test a representative interruption in an isolated copy without chat history, including (a) a succeeded external tool whose reply/plan update was lost (must check receipts/state and avoid duplicate effects), (b) source changes invalidating an enabled snapshot, and (c) a newly contradicted research premise with unchanged source bytes (must reassess dependent judgment and update next action while preserving unrelated verified work). Inspect actual resumed actions, not recitation.
