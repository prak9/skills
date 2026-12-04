---
name: verify-harness
description: Build or maintain an agent-friendly self-verification harness for a software repository—combining a compact Feature Map (user-visible features, entry points, verification commands) and a composable verification CLI. Use when setting up repeatable end-to-end verification infrastructure for a project, not for writing one-off unit tests.
---

# Verify Harness

Verification is the highest-leverage multiplier for autonomous coding agents. **Close the loop for one agent before scaling to many**: eliminate the human as an information relay between the running app (DevTools, flamegraphs, heap snapshots, logs) and the agent. Prefer repeatable tools and a concise Feature Map over generic "verify carefully" prose that forces agents to improvise fragile one-off scripts every session.

## Scope Gate

Use when a repository changes frequently and agents repeatedly burn turns—or require human intervention—on setup, auth, seeding state, driving UI/API flows, profiling, or capturing proof. Skip for tiny single-file scripts where one standard test command already gives end-to-end confidence.

## Core Principles

- **Deterministic plumbing in CLI; judgment in the agent:** wrap repeatable mechanics (Playwright, Chrome DevTools Protocol, flamegraphs/heap capture, fixture seeding, repro scripts, AST checks) into reliable repo-local commands so agents stop re-debugging one-off scripts and focus on diagnosis.
- **Independent evidence & hillclimbing metrics:** reject tests that merely mirror implementation logic. Expose real user-flow outcomes, runtime state, or objective performance metrics so an agent can observe the effect of each edit and hillclimb measurably.
- **Mine real human interventions:** audit recent sessions to find where a human still had to run, inspect, or debug something—each repeated intervention is the exact next verification subcommand to build.
- **Repro-first triage for external feedback:** connect incoming bug or performance reports to the harness first—reproduce on current `main`, separate code defects from config/data differences, and cluster related reports to expose shared root causes before dispatching parallel fixes.
- **Scale autonomy strictly by verifiability & reversibility:** tune verification intensity (from one check to exploratory live-app verifiers hunting regressions until merge-ready) to the risk. High-verifiability, easily reversible work can scale autonomy paired with **periodic spot-check audits** that turn systemic agent shortcuts into better tools, types, lint, or structure; irreversible or weakly verifiable changes (data loss, finance, medical, legal) keep explicit human gates.

## Two Core Assets

### 1. Agent-Friendly Verification CLI
Wrap repetitive operational and verification steps into one small repo-local CLI (e.g., `<repo>/scripts/verify` or `<repo>/tools/devctl`). Follow all six design standards (details and templates in [CLI & Feature Map guide](references/cli-and-feature-map.md)):

1. **Deep, composable modules** — high-level subcommands that hide plumbing while remaining pipeable.
2. **`--dry-run` on destructive/mutating commands** — safe preview before touching state or external systems.
3. **Progressive disclosure via subcommands** — group capabilities logically (`auth`, `seed`, `run`, `profile`, `inspect`) instead of one flag-soup entrypoint.
4. **Self-correcting error messages** — on failure, print the concrete cause AND the exact next command or fix the agent should run.
5. **Rich `--help`** — concise examples and expected outputs right in CLI help so agents self-discover without reading source.
6. **Machine-readable output (`--json`) & log redirection** — stable structured stdout for assertions and parsing; redirect verbose build/test/trace logs to files and return a compact summary + file path so raw stdout never floods context.

### 2. Feature Map (Materialized Repo Memory)
Generate and maintain a lightweight `<repo>/docs/feature-map.md` (or `<repo>/references/features/` for large apps) mapping:
- Each user-visible feature or critical workflow;
- How a user/caller reaches it (URL/route, CLI command, API endpoint, owning files);
- The exact verification command, observable pass signal (stdout JSON, HTTP check, screenshot, trace, perf metric), and **known blind spots** (what a green check does NOT prove).

## Workflow

1. **Audit human-relay friction.** Inspect recent chats/runs to find where humans still relay DevTools/log/UI output or where agents fail to prove changes.
2. **Do one unit by hand, then design the minimal CLI.** Execute one representative verification flow manually first so the CLI matches observed reality instead of speculation; pick the smallest subcommand set that closes the loop using existing repo runtimes (Python/Node/Bash) with zero unnecessary dependencies.
3. **Implement and dogfood.** Build the CLI, test `--help`, `--dry-run`, `--json`, and at least one intentional failure path to confirm the error guides recovery.
4. **Generate/refresh the Feature Map.** Scan routes, entry points, and tests; verify every listed command actually runs and note blind spots.
5. **Define maintenance & spot-check loop.** Update the Feature Map and CLI in the same PR when flows change, and use periodic spot-checks of autonomous runs to harden recurring gaps.

## Deliverable

Deliver the working CLI, Feature Map (with blind spots), and a real end-to-end verification run proving an agent can reproduce and verify a representative workflow in one command.
