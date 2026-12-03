# Agent-Friendly CLI & Feature Map Guide

## 1. CLI Contract Template

Keep the CLI thin to invoke and rich in feedback—encapsulating deterministic plumbing (Playwright/CDP, profiling, fixture seeding, log/snapshot collection) so agents never rebuild one-off scripts:

```text
<cli> --help                       # lists subcommand groups with 1-line descriptions
<cli> <group> --help               # lists actions + copy-pasteable examples
<cli> <group> <action> --json      # deterministic JSON on stdout; human logs on stderr
<cli> <group> <mutate> --dry-run   # shows planned effect without mutating state
```

### Standard JSON Envelope

```json
{
  "ok": true,
  "command": "flow repro-checkout",
  "duration_ms": 842,
  "artifacts": ["artifacts/checkout-desktop.png"],
  "metrics": { "p95_ms": 142, "heap_mb": 64.2 },
  "data": { "order_id": "ord_123", "status": "paid" }
}
```

On failure (`exit != 0`):

```json
{
  "ok": false,
  "error": "AUTH_SESSION_MISSING",
  "message": "No active local test session found at .tmp/session.json",
  "next_action": "Run `scripts/verify auth login --fixture admin` then retry."
}
```

## 2. Feature Map Template

Store as `<repo>/docs/feature-map.md` (or `<repo>/references/features/README.md` + per-area files for large apps). Record both **Expected Proof** and **Blind Spots** so green checks are never mistaken for complete coverage:

```markdown
# Feature Map

| Feature | User / Caller Entry | Key Owning Files | Verify Command | Expected Proof | Known Blind Spots |
|---|---|---|---|---|---|
| Checkout flow | `POST /api/orders` / `/checkout` | `src/checkout/`, `src/payments/` | `scripts/verify flow checkout --json` | `ok: true`, order persisted, receipt screenshot | Real third-party payment webhook timeouts |
| Agents window perf | `/agents` | `src/agents/list.tsx` | `scripts/verify profile agents --json` | `p95_ms < 16`, heap delta `< 5MB`, flamegraph saved | Cold-start disk I/O on low-RAM machines |
| Webhook retry | `worker/webhooks.py` | `src/webhooks/retry.py` | `scripts/verify webhook replay --dry-run` | backoff schedule JSON matches contract | Downstream rate-limit bursts |
```

## 3. Verification Intensity & Autonomy Tiers

Match verifier cost and merge autonomy to **verifiability** and **reversibility** rather than using one fixed setting everywhere:

| Tier | When to use | Verifier loop | Human role |
|---|---|---|---|
| **Single check** | Narrow, easily reversible changes with crisp deterministic tests | Run targeted CLI subcommand + unit/contract checks | Standard review or spot-check |
| **Exploratory verifier loop** | UI flows, perf hillclimbing, or unattended/nightly PRs in high-verifiability repos | Spawn 1–N verifier agents to drive the live app, hunt regressions/edge cases, report back for fixes, and re-verify until green | Daily spot-check audits; feed systemic agent shortcuts into CLI, lint, types, or repo structure |
| **Human-gated** | Irreversible effects (data loss/migrations) or weakly verifiable domains (finance, legal, medical, taste) | CLI collects reproducible evidence, diffs, and repros—never self-approves | Explicit human decision before merge/execution |

## 4. Maintenance & Triage Hygiene

- **Ground every row in runnable commands:** never list imaginary flags or stale routes; update the Feature Map in the same PR when flows change.
- **Triage external reports through the harness first:** reproduce incoming bug/perf reports on `main` to separate real code defects from config/data variance, and batch related reports in an append-only triage buffer before dispatching parallel fixes so shared root causes surface first.
- **Wrap, don't reinvent:** compose existing project tooling (Playwright/CDP, flamegraph/heap profilers, simulator CLIs, pytest/curl) rather than building a parallel test framework.
