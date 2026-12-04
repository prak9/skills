# Status, Reflection, Completion, And Handoff

Read this file before setting `阻塞`, `待验收`, or `完成`, when a material reflection trigger fires, or when status and evidence disagree.

## 1. Status Vocabulary & Transitions

Valid statuses: `待开始 / 进行中 / 阻塞 / 待验证 / 待验收 / 完成 / 已取消` (plus `探索中` for a program). In Full plans, task packages own task status; `program.md` derives project state and does not duplicate task status.

- **`阻塞`**: name the missing information, permission, prerequisite, or external state and exact unblock action. Do not cross a `Blocked` readiness gate; continue independent authorized work.
- **`待验证`**: implementation exists but the declared verifier has not passed.
- **`待验收`**: verification evidence is complete and only an explicitly retained, still-pending human decision remains; name its owner and subject (never invent this from a generic preference for review).
- **`完成`**: acceptance conditions passed with evidence, no active node remains, and required durable writeback is done.
- **`已取消`**: record the reason and downstream consequence.
- **Deliberate waiting & scope:** a decision analysis is `完成` once its evidence is satisfied (even if it recommends deferring action). Authorized ongoing monitoring stays active (`进行中`) until its stop condition; an external prerequisite blocks only dependent work (record condition, owner, next checkpoint, and fallback in existing fields—no parallel waiting ledger).

## 2. Node Reflection (`R-*`)

Turn consequential events into durable operational rules without turning routine success into prose:

- **Triggers (Lite & Full Linear):** write an evidence-linked `R-*` only when (a) evidence retires an assumption or changes method/scope/order/verifier/risk, (b) a verifier fails or reality escapes a passing checker, or (c) a checkpoint yields a reusable rule. Mark routine passing nodes explicitly `None` (blank/`Pending` stays unresolved).
- **Loop mode:** every verified attempt requires one `R-*` (even on pass); create `RUN-*` only when raw execution details remain consequential.
- **Authoritative location:** Lite -> `Reflection Log` in `program.md`; Full/Loop -> `Reflections` in `memory.md`. Keep IDs stable and append-only; record decision-relevant summaries, never hidden chain-of-thought.

| Field | Requirement |
|---|---|
| Scope | Task and atomic node or decision checkpoint. |
| Evidence | Verifier, run, diff, incident, or observation supporting the reflection. |
| Wrong / changed | Failed expectation, retired assumption, or `None: <why expectation held>`. |
| Right / preserve | Useful pattern and the boundary within which it should repeat. |
| Next rule | Concrete change to next action, verifier, constraint, or reusable rule. |

Distinguish outcome luck from process quality. If reality contradicts a passing checker, record the escaped failure class and revise the sensor. If >=2 fixes sharing one premise fail the same verifier (**attack the premise**), put the shared premise in `Wrong / changed` and make testing it directly the `Next rule`. Distill durable rules into `D-*`/`F-*` linked to `R-*`.

## 3. Completion Bar & Evidence-First Handoff

Every completed task requires:
- acceptance criteria checked and tied to raw evidence (not maker self-report);
- relevant runtime behavior (or documented user journey for changed public/Agent workflows) verified;
- terminal atomic nodes and required `R-*` / `None` entries recorded;
- consequential findings/decisions written once to the authoritative record (`Lite` -> `program.md`; `Full/Loop` -> `memory.md`) and verified on disk (promising to write later is unfinished work);
- adoption or ongoing operating signals verified only when explicitly part of accepted scope (otherwise close the scoped implementation and hand off cleanly);
- for Loop/unattended jobs: declared independent checker and raw evidence path verified, verification finer than the change slice, and any retained human judgment named. Use a short teach-back/quiz only when explicitly required or when a concrete operational comprehension gap exists.

**Anti-cognitive-surrender handoff format:**
1. **Evidence before summary:** lead the completion report with the exact verification commands executed and raw evidence pointers (test output, log, trace, diff, screenshot) *before* narrative prose so the reviewer is not anchored by fluent summary text.
2. **Decisions made without asking:** list any defaults chosen, scope trims, or conflicting-requirement interpretations resolved autonomously during execution.
3. **Not checked / residual risk:** explicitly state what the passing checks did *not* prove, unverified behavior, remaining work, and completion date.
4. **Proactive phase handoff & fork (avoid lossy mid-task compaction):** at major phase boundaries (e.g., after research, eval, or a large refactor), start a fresh session via a brief handoff note in `${TMPDIR:-/tmp}/handoff-<slug>.md` (exact active file paths, confirmed decisions, **context pointers** to specs/ADRs/issues/commits, redacted secrets/PII, and **Suggested Skills**) rather than letting a single long thread hit lossy auto-compaction. When a parallel side quest appears while relevant results are hot in context, **fork** a separate session instead of cramming both tracks serially.
