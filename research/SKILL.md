---
name: research
description: 开展多 Agent 并行深度调研与跨角度综述，以及设计和审查可证伪实验、消融、预测验证、模型迁移、Prompt/Skill 和 Agent Harness 的对照评测；不用于普通事实检索、单点主张双向质询（用 `judgment-audit`）、完整股票投研（用 `invest`）或日常实现优化。
---

# Research

Two complementary research modes—pick the lightest one that matches the job:

- **Mode A · Parallel Deep Research:** broad surveys, multi-angle investigations, or exhaustive comparisons orchestrated across parallel subagents.
- **Mode B · Controlled Experiments & Evaluation:** designing or auditing falsifiable experiments, ablations, prediction validity, and model/prompt/harness comparisons.

Ordinary single-fact lookups proceed directly without spawning subagents or creating experiment ledgers.

## Mode A: Parallel Deep Research

Act as a lead researcher orchestrating parallel subagents, then synthesize a grounded report:

1. **Orient & fan out:** clarify scope only if genuinely ambiguous; run one quick search to map an unfamiliar landscape. For narrow lookups, answer directly or use at most 2 subagents; for broad topics, decompose into **3–5 non-overlapping sub-questions** (cap at **2–3** on slow or high-thinking models).
2. **Gather in parallel with hard budgets:** spawn concurrent `research` subagents (use browser tooling when a track needs full-page reads of live or authenticated pages; execute directly if subagents are unavailable). Give each subagent a distinct angle, time frame, source scope, and a **budget of 8–12 searches/tool steps**.
3. **Keep evidence primary:** instruct subagents to verify claims against primary sources rather than search snippets, attach exact quotes or raw outputs for key numbers, and return **partial verified findings + remaining gaps** when hitting their budget instead of looping.
4. **Prevent straggler stalls:** read findings as they arrive. If most subagents finish and one track stalls, **cancel the stalled worker and move on**. Run one targeted follow-up pass only if material gaps remain; spawn a fresh verification subagent only for high-stakes or data-heavy reports.
5. **Synthesize cleanly:** write the final report to the Artifact Directory Path when available (or reply directly in headless runs), leading with a **2-sentence top-line summary**, **inline clickable citations**, and an explicit **Unresolved** section whenever sources conflict or data is missing. When writing an artifact, keep chat output to a short pointer and key decisions.

## Mode B: Controlled Experiments & Evaluation

Use when the experiment or its validity is the task—read only the reference that resolves the current methodological question:

| Question | Reference |
|---|---|
| Baseline/candidate comparison, controls or measurement validity | [Controlled research](references/controlled-research.md) |
| Removing components, attributing gains or testing interactions | [Ablation design](references/ablation-design.md) |
| A new model or tool surface motivates changing instructions | [Instruction migration](references/instruction-migration.md) |
| Timing, leakage, probabilities, prediction or simulator validity | [Prediction validation](references/prediction-validation.md) |
| Competing mechanisms, causal identification or falsifiable hypotheses | [Hypothesis formation](references/hypothesis-formation.md) |
| Verification closure, agent memory, permissions or self-edits | [Harness engineering](references/harness-engineering.md) |
| Feedback sampling, adaptive search or repeated evaluation | [Research flywheel](references/research-flywheel.md) |
| Backtest, scorer and research-to-runtime consistency | [Quant strategy iteration](references/quant-strategy-iteration.md) |
| Assisted task performance versus independent learning/transfer | [Human-learning evaluation](references/human-learning.md) |
| Failure attribution or diminishing returns | [Trace attribution](references/trace-attribution.md) |
| Parallel experimental ownership or discovery infrastructure | [Automated discovery](references/automated-discovery.md) |

For substantive experimental results, use [experiment reporting](references/experiment-reporting.md). Optional source-research package formats live in [report design](references/research-reporting.md), [evidence contract](references/evidence-contract.md), and `scripts/validate_research.py`. [Source discovery](references/source-discovery.md), [perspective discovery](references/perspective-discovery.md), [deep research](references/deep-research.md), and [updates](references/research-updates.md) remain available for specialized collection or maintenance problems.

## Shared Validity & Delivery Rules

- **Argument integrity:** separate observation, mechanism, and causal claim. Name the competing explanation and the observation that would distinguish it. Check the **latent construct / model boundary**: a measurable proxy may not be the requested property.
- **Freeze & isolate comparisons:** freeze outcome, cases, evaluator, and material environment; change one factor or related family for attribution, and fix defective evaluators separately before rerunning both arms.
- **Independent evidence only:** count independent originating observations—not URLs, repeated model agreement, or files from one run. Preserve negative and unresolved results, disclosure timing, units, and qualifiers.
- **Guard against overfitting & telemetry gaps:** adaptive selection and reused data inflate gains; keep untouched cases where feasible and include search/verification cost. State what was actually executed—missing telemetry is unknown, and a green validator does not prove semantic correctness.
- **Execute within bounds:** reuse accepted goals, permissions, and records; prefer the cheapest discriminating test (`scripts/run_experiment.py` for bounded command experiments). Research does not authorize external publication, trading, evaluator changes, or expanded resource use. Deliver raw evidence locations, surviving alternatives, validity limits, and what would change the conclusion.
