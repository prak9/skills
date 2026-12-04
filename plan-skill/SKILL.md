---
name: plan-skill
description: 为复杂工程、跨会话协作或高风险执行建立可恢复的持久计划状态，维护目标、约束、节点、证据、阻塞与有限复盘；不用于只需做选择的决策分析，也不为单次简单任务强制创建计划文件。
---

# Plan Skill

Keep the lightest state that lets work resume without chat history and finish with verifiable evidence. This skill owns durable execution state and an anti-cognitive-surrender loop (**Frame → Execute & Verify → Evidence-First Handoff**), not domain research, upstream decisions, or final prose.

## 1. Choose The Surface

| Surface | Use when | Authority |
|---|---|---|
| Inline | Ordinary single-session execution without a durable-plan need | Conversation/tool plan; create no files and skip `init_plan.py` |
| Lite | A short recoverable plan is useful | One `program.md` owns outcome, constraints, acceptance, nodes, evidence, and material reflection |
| Full | Multiple owners, handoff, risk, or accumulated state outgrows one file | `program.md` owns contract/index; task packages own task status and atomic evidence; `memory.md` holds durable decisions/findings/runs |
| Loop | Full state must converge through repeated experiments/verification | Full plus a finite Loop contract and consequential run records |

Prefer Inline/Lite. Create task packages just in time and generated outputs only when needed; never hand-maintain a second derivable status view. Code, tests, receipts, and runtime outputs are facts—Markdown points to them. By default, keep resumable plan state in a gitignored repo-local dir (`.plan/<task-id>/`, easy to discover and clean up after completion) and place disposable prototypes or per-iteration scratch outputs in `${TMPDIR:-/tmp}/<repo>-<task-id>/` (or a persistent scratch disk when large outputs risk filling `tmpfs`). For Lite/Full/Loop, initialize with `scripts/init_plan.py <project-root> --title "<title>"` (add `--profile full` only when justified), upgrade Lite via `scripts/upgrade_plan.py --dry-run <project-root>`, and pass `scripts/validate_plan.py --strict <project-root>` before execution authority.

## 2. Pre-Flight: Goal, Intent Debt & Hypothesis

Before decomposing or executing, state the observable outcome, scope/bounds, and pass/fail evidence. Activity and executor self-report are never acceptance evidence.

- **Resolve material ambiguity & intent debt:** surface undecided audience, out-of-scope items, and definition of done instead of silently filling in defaults. For non-trivial/high-stakes tasks, record an initial hypothesis before delegating so fluent output does not anchor judgment.
- **Primary sources over summary chains:** inspect and pass raw primary artifacts rather than chaining agent summaries. If a second round of prompt/plan tweaks still misses the mark, stop patching and rewrite the contract from intent.
- **Contract gate:** for plan-only requests or an explicitly retained gate, show the contract and wait before recording `Confirmed`. For an already authorized, unambiguous request, restate and record it, then proceed without redundant approval. No execution under `Contract status: Draft`; planning alone never authorizes implementation or external effects.

## 3. Execute, Verify & Recover

Decompose around observable behavior and uncertainty, not file lists. Prefer the smallest end-to-end slice with a decisive verifier finer than the change slice.

- **Anti-verification-surrender:** for every material verifier, know both **what green proves** and **what green does NOT prove (blind spots)**. If the checker passes but reality fails, repair the acceptance sensor rather than trusting green. If two or more fixes sharing one premise fail the same gate, stop patching and test the premise directly.
- **Cold-start resume:** recover from `program.md`, the active task, git history, and referenced evidence (never re-run finished work or ignore changed load-bearing premises; verify inherited claims against real artifacts). Preserve unrelated verified work; a failed attempt must not overwrite the best verified result.
- **Pause, handoff/fork & budget slimming:** on an explicit pause, stop at an atomic boundary, cancel nested subagents, take no irreversible action, and leave a cold-start checkpoint pointing to files on disk. Prefer **proactive phase-boundary handoff** (fresh session with exact file paths and confirmed decisions) and **forking** for parallel side quests over running one long thread into lossy mid-task auto-compaction. When `program.md` exceeds `300` lines / `5` banners or `memory.md` exceeds `500` lines, run `scripts/slim_plan.py --dry-run <project-root>` then `scripts/slim_plan.py <project-root>`.
- **Loop discipline:** Loop mode requires a finite budget, bounded scope, independent checker, granularity alignment, frozen calibration, and explicit stop conditions (distinguishing goal completion, convergence, budget exhaustion, and blockage).

## 4. Completion & Evidence-First Handoff

Before advancing dependent work or closing, write consequential results and evidence to the existing authoritative record (`Lite` -> `program.md`; `Full/Loop` -> `memory.md` and task packages); chat text alone is not durable writeback.

- **Evidence before summary:** lead completion handoffs with exact verification commands and raw evidence pointers *before* narrative prose.
- **Surface silent decisions & blind spots:** explicitly list `Decisions made without asking` (defaults/scope trims resolved autonomously) and `Not checked` (residual risks or unverified paths).
- **Clean boundaries:** use `待验收` only for an explicitly retained owner decision after technical evidence passes; blockers name missing condition, owner, and unblock action. Archive or delete temporary execution plans once finished so stale plans do not pollute future context.
- **Upstream handoff:** reuse upstream goals, facts, constraints, conclusions, and evidence; do not rerun upstream work unless missing or contradictory, and do not invoke all four skills by default.

## Conditional Lifecycle References

Read only the lifecycle reference needed for the current step (optional evidence-validity snapshots are never created by default):

| Lifecycle Stage / Trigger | Reference |
|---|---|
| Open directions, material unknowns/intent debt, tradeoff conflicts, or readiness gate | [references/framing-and-readiness.md](references/framing-and-readiness.md) |
| Loop/unattended runs, verification blind spots, parallel ownership, ports, or public doc journeys | [references/loop-and-verification.md](references/loop-and-verification.md) |
| Setting `阻塞`/`待验收`/`完成`, triggered `R-*` reflection, or evidence-first handoff | [references/completion-and-handoff.md](references/completion-and-handoff.md) |
| Recovery difficulty/Clean, optional source-validity snapshots, or auditing recovery changes | [references/maintenance-and-audit.md](references/maintenance-and-audit.md) |
