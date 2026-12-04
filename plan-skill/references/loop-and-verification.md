# Loop, Verification, And Executable Specifications

Read this file for Loop mode, unattended repeated execution, multi-agent/parallel ownership, ports/rewrites, or changed public/Agent-facing workflows. Apply only the sections relevant to the task.

## 1. Foundation Controls & Anti-Surrender Verification

Map Loop or high-risk repeated work to five parts before execution:

| Part | Required definition |
|---|---|
| Intent / setpoint | Observable outcome, non-negotiable bounds, and a PASS condition. |
| Actuator | Executor plus allowed files, tools, commands, and side effects. |
| Sensor | Independent checker, selected verification layers, and raw evidence path. |
| State | Current attempt plus append-only events needed to resume and re-judge it. |
| Controller | Finite budget, iterate rule, stop/escalation rule, and irreversible-action gate. |

**Prevent blind loops and verification surrender:**
- **Verification must be finer than the change:** align `Change slice` (largest surface altered), `Verification` (diagnoses more precisely than that slice can fail), and `Memory event` (attempt, result, evidence, changed belief, next rule). Split the slice or strengthen sensors before acting.
- **Independent evidence path:** trace `condition -> plausible failure -> sensor -> raw evidence -> PASS / FAIL decision`. Prefer deterministic checkers over the maker's narrative; separate model judges must use a frozen rubric and seek counterexamples.
- **Declare what green does NOT prove:** a green test written with the same misconception as the code still passes. For each material verifier, state both what a green check proves and its known blind spots. If you cannot name what the checks would miss, do not treat green as complete proof—widen the sensor or require a real review.
- **Cheapest decisive sensor:** route syntax -> compiler; value shape -> type checker/static analysis; call impact -> reference analysis; boundary data -> schema/contract check; runtime/concurrency -> real probe/replay; behavioral invariant -> integration/property test; UI -> screenshot/multimodal check; fuzzy quality -> rubric-bound independent judge; taste/policy/irreversibility -> named human gate. Build a **judgment coverage map** (condition, failure class, sensor, owner, uncovered gap) only for material acceptance conditions.
- **Calibrate without moving goalposts:** freeze acceptance criteria, rubric, sensor versions, and holdout cases per attempt. Version harness changes explicitly; if reality contradicts a passing checker, reopen the acceptance contract and add the cheapest sensor for the escaped failure class.
- **Bound failure & Comprehension Debt:** define timeout, retry, rollback, and escalation upfront; verify existing authorization covers external/hard-to-reverse effects. Preserve a replayable line from intent -> change -> sensor -> evidence -> residual risk so output never outruns the owner's ability to explain and re-judge it.
- **Build minimal verification plumbing first & repro-first triage:** when a repo lacks repeatable verification (forcing humans to relay DevTools/logs or agents to rewrite one-off scripts), make a minimal repo-local verification CLI (`--help`, `--json`, `--dry-run`, self-correcting errors) + Feature Map the first node before scaling edits or parallel loops. For external bug/perf reports, reproduce on `main` first to separate code defects from config/data variance before dispatching fixes.
- **Scale autonomy by verifiability & reversibility:** high-verifiability, easily reversible work can use exploratory live-app verifier loops paired with periodic spot-check audits that harden systemic shortcuts into tools/lint/types; irreversible or weakly verifiable domains (data loss, finance, legal, medical) retain explicit human gates.

## 2. Loop Mode Interface (`Profile: Full`)

Set `Plan mode: Loop`, `Loop state` (`Goal | Plan | Act | Verify | Reflect | Iterate | Pass | Blocked`), and `Loop iteration` (`<started>/<max>`, incremented on attempt start even if invalid/failed).

**Program `Loop Contract` required fields:** `Loop goal`, `Success criteria`, `Execution scope`, `Failure signal`, `Verifier`, `Checker / independence`, `Sensor stack / evidence path` (including known blind spots), `Granularity alignment`, `Max iterations`, `Reflect trigger`, `Iterate rule`, `Stop / escalation condition`, `Irreversible gate / recovery`, `Evaluator version / calibration`, `Memory write rule`.

**Program `Loop State` (one current-state row):**
`| Iteration | Node | Step | Hypothesis / plan delta | Verification / evidence path | Latest result | Decision | Next |`

**Task Interface:** set `Plan mode: Loop`, integer `Loop budget` (`<= Max iterations`), and `Current Loop Attempt` (`| Iteration | Loop step | Node | Change slice | Checker / evidence | Latest result | Reflection | Plan delta | Next |`).

**Transitions:**
- Pre-register Loop constraints as `D-*`; do not invent `RUN-*` before an attempt starts.
- After every verified attempt, write one evidence-linked `R-*` before moving to `Pass`, `Reflect`, or `Blocked`.
- **Attack the premise:** if two or more attempts sharing one premise fail the same gate, stop patching; write the shared premise explicitly and test it directly before another fix under it.
- Continue only when the next attempt changes a belief, method, or falsifiable uncertainty. Stop on success, finite budget, safety trigger, or escalation condition. Run strict validation before execution, handoff, and terminal transitions.

## 3. Executable Specs, Reference Behavior & Work Packets

Use when several agents share one definition, behavior is ported/rewritten, or delivery docs describe a changed public/Agent workflow:

- **Layered oracle (only needed layers):** Outcome, Bounds, Semantic contract (invariants, ordering, errors, side effects), Reference evidence, Executable acceptance (pair unit checks with a **live** scenario + pass predicate when runtime matters, and a **perf** check with trunk baseline when perf is in scope; declare a dependency graph + disjoint file ownership for multi-PR work), Work interfaces, and Unknowns.
- **Reference behavior as evidence:** state which behaviors are preserved vs. retired quirks; build a **differential** harness covering boundary inputs, errors, ordering, and externally visible side effects; record intentional differences with owner and compatibility impact. Surface conflicts between reference code and problem contract instead of silently picking one.
- **Verify delivery docs through the user journey:** run affected Quickstart, CLI, and API examples from documented prerequisites against the exact delivery revision (no hidden developer state). Record doc version, tested artifact version, environment, steps, and raw result. Changing prose to match a bug does not satisfy the requirement.
- **Independent Work Packet:** include `Objective and non-goals`, `Owned / forbidden surface`, `Inputs, outputs, and interface contracts`, `Specification sources`, `Dependencies`, `Locked behavior vs. negotiable space`, `Acceptance conditions and exact verification`, `Expected evidence artifacts`, `Known unknowns and escalation trigger`, and `Completion destination`. Slice packets as **vertical tracer bullets** (complete narrow path through schema/API/UI/tests, sized to one fresh context window), avoiding brittle file paths or code snippets unless inlining a decision-rich state machine/schema/type from a prototype. **Wide-refactor exception:** when a mechanical change's blast radius breaks many call sites at once, sequence it as **expand → batched migrate → contract** (keep CI green per batch, delete old form last) instead of forcing fake vertical slices.
- **Delegation discipline:** the packet bar is the whole bar (workers must not invent extra approval gates; report pre-existing base defects in one line without blocking unrelated work). Spawn **fresh subagents by default** for retries or next queue items, communicating sparsely via **context pointers** (spec, ticket, commit, research note) rather than duplicating prose; resume only when live state is costly to move. For multi-ticket specs, run frontier tickets concurrently in isolated worktrees off one **integration branch**, merge completed tickets back to the integration branch, and run a unified review once the graph completes before cleaning up worktrees.
- **Decouple task splitting from agent spawning:** registering sub-nodes in the shared dependency graph (`T depends_on A, B`) is a pure plan-state operation and does not require spawning a matching number of agents immediately; workers pull open nodes from shared state as capacity frees up.
- **Recursive local decomposition & bottom-up closure:** empower a worker holding local context to register missing prerequisite sub-tasks into the shared DAG and submit the parent integration/test skeleton verified against those child contracts; close the parent node only after every child passes its independent verifier.
- **Scale boundary & bottleneck routing:** Markdown plan files suit low-concurrency teams (roughly 1–5 agents); for higher concurrency, keep the same DAG + verifier-closure protocol on a transactional task queue/database so workers do not collide on Markdown edits. At checkpoints, reallocate worker capacity toward critical-path bottlenecks rather than micromanaging leaf splits.
