# Mode B — Bayesian Intrinsic Growth Valuation

Use alongside Mode A by default for Standard/Full stock research, including a bare ticker, and for explicit Bayesian valuation, intrinsic versus implied growth, posterior updates or FOMO versus fundamentals. Start with coherent competing operating scenarios. A central numerical posterior requires evidence, not merely activation of this mode; when it is not identifiable, the final valuation still includes conditional probability sensitivity or a break-even probability. Business-only research can use the scenario/update lens without valuation.

The decision question is whether evidence-backed joint operating scenarios convert the company's value engine into attractive per-share net returns relative to the requirements of the current price. Choose a horizon appropriate to the business and decision; 3–5 years is an example, not a universal forecast window.

When the reverse-valuation question specifically uses PE and normalized EPS, [conditional PE implied growth](pe-implied-growth.md) provides an optional deterministic calculation. It produces neither priors nor posteriors and does not replace coherent joint scenarios.

When a reliable approximately one-year option surface is available, [the option-implied distribution](options-implied-distribution.md) can show which terminal prices the market currently makes expensive or cheap to insure. Keep those risk-neutral probabilities separate from evidence-based scenario probabilities: neither is a prior for the other without a justified bridge from state prices to real-world likelihoods.

## Inputs

Use a dated current quote, exact security, diluted shares, cash/debt and senior claims alongside verified company fundamentals, industry cycle, demand/supply, historical and guided growth, TAM and penetration, competitive position, valuation, price/multiple changes, consensus revisions, and the new information being evaluated. Mark missing inputs instead of manufacturing precision. A stale or mismatched quote makes the price comparison stale or mismatched; it does not invalidate business-only findings.

## Joint Hypotheses

Define scenarios from the company's actual earning mechanisms—contraction, normalization, share gain, or expansion as relevant. Do not assign universal growth buckets or midpoint values. Each scenario starts from a comparable normalized base and links paid volume, realized price/mix, contribution, fixed costs, capacity, growth duration, reinvestment/incremental returns, financing/dilution, and terminal conditions. Preserve material dependencies; high growth and low reinvestment, or volume above capacity without expansion, cannot be combined without an economic explanation.

Value each coherent scenario before aggregation:

```text
scenario inputs -> dated cash flows -> scenario equity value and net investor payoff
probability-weighted value = sum(p_s * V_s)
```

Use common valuation dates, currency, security basis, and return horizons. Growth-rate means may summarize the distribution but cannot replace it: generally `V(E[g]) != E[V(g)]`. State whether a scenario persists across years or transitions; those are different models. Withhold numeric values when the required inputs are absent rather than converting a growth midpoint into a target price. Probability-weighted values remain conditional on the valuation model and are not uniquely inferred market prices.

## Causal Sandbox Before Scenario Judgment

Before assigning final scenario probabilities, target values or the investment verdict, simulate how the business system could evolve from the dated starting state. This is a structured thought experiment for testing causal completeness—compressing raw reality into clear, decision-grade structure—not free-form storytelling and not a substitute for evidence.

Apply a **decompose → decouple → abstract → recompose** pass: break the system to fundamental units (**elements, relationships, constraints, incentives and dynamics**), decouple single-driver effects holding other variables fixed, abstract the recurring structure, and recompose into the few load-bearing causal threads that govern direction. Push vague intuitions to **pixel-level** specification: governing variables, outcome distributions/ranges, risk borne and concrete action thresholds (retaining honest bounds when point probabilities are unidentifiable).

1. **Lock the initial state.** State the security, date, operating base, demand/backlog or customer state, price and unit economics, capacity and inventory, cost commitments, cash/debt and refinancing needs, diluted shares, competitive/regulatory position, key participant incentives, and material unknowns. Separate observed facts, management guidance, third-party estimates and analyst assumptions.
2. **Introduce branch-defining changes.** Select only shocks, continuations or management choices capable of changing value: demand, price, mix, technology, competition, input cost, capacity, regulation, capital allocation or financing. Specify magnitude/range, timing, duration and prerequisites. Include the rational-status-quo path and strongest adverse mechanism; do not design branches around desired target prices.
3. **Simulate participant responses through time.** For each branch, trace customer, competitor, supplier, employee, regulator, financier and management responses where material. Distinguish immediate effects, adaptation and steady state. Include feedback and constraints: price cuts can change volume and rival behavior; growth can consume working capital and capacity; financing can enable delivery while diluting existing holders; a strong balance sheet can fund defense but cannot create demand.
4. **Carry the mechanism into the statements and security.** Show the compact bridge from operating units and realized price through contribution, fixed cost, reinvestment, working capital, taxes and financing to normalized owner cash, net debt and diluted per-share value. Preserve correlated assumptions within each path and check liquidity/survival before terminal value. Do not average incompatible states or count the same benefit in both cash flow and multiple.
5. **Try to break each path (and enforce multiplicative path-dependency math).** Run the strongest plausible counterfactual, bottleneck or interaction that could reverse it. Identify which assumption is necessary, which evidence merely supports it, what observation distinguishes the rival explanation, and whether failure causes delay, lower value, refinancing/dilution or permanent impairment. **Enforce multiplicative path dependency (`P(path) = ∏ P(step_k | prior steps)`)**: a thesis requiring 10–12 sequential technical, regulatory or commercial handoffs—even if each step looks `90–95%` likely (`0.95^12 ≈ 54%`, `0.95^14 < 50%`)—is a sub-coin-flip option, never a high-certainty base case ("no extra points for degree of difficulty"). Widen or withhold probabilities when several materially different paths remain observationally equivalent.

Expose the useful reasoning in a compact causal trace, table or staged narrative:

```text
dated premise/evidence
-> external change or decision
-> participant response and constraint
-> operating KPI and accounting/cash-flow effect
-> financing/dilution and per-share outcome
-> valuation/return consequence
-> discriminating observation and falsifier
```

The sandbox should change the final scenarios: merge branches whose cash-flow outcomes are economically equivalent, split branches whose financing or common-shareholder outcomes differ, reject internally impossible combinations, and make dependencies visible. Depth follows value sensitivity and uncertainty rather than a fixed number of rounds. A long narrative with no changed assumption, prediction or value consequence is not a deeper simulation.

Keep the sandbox in the same evidence and model record used for the final scenarios. The delivered report should show the decisive transitions and discarded assumption that changes the verdict, not dump every exploratory branch or create a second scenario system.

## Workflow

1. **Ground the prior.** Use an applicable reference class, company economics, cycle, TAM, and competition; expose selection and comparability limits. Put downside caution into scenario and risk tests rather than an arbitrary probability haircut. Market excitement alone does not justify an expansion scenario.
2. **Connect clues and discriminate.** Write `dated observation -> candidate growth/margin mechanism -> strongest rival -> different next predictions and disclosure lag`. Several clues can reveal a mechanism that none establishes alone, but a coherent story is still a hypothesis. Cluster observations sharing an originating event or common cause; ask what each adds conditional on what is already known. A favorable observation expected under both explanations adds little discrimination. Prefer a check that separates them and changes a cash-flow assumption or price hurdle over another confirming headline. Preserve the prospective test in the existing thesis; use [claim reconciliation](thesis-reconciliation.md#prospective-tests-from-clues-to-settleable-claims) when the outcome arrives.
3. **Update probabilities after the sandbox.** Show the prior separately, then explain how the causal simulation and discriminating evidence affect the likelihood interpretation and posterior as points or ranges, with mutually exclusive scenario point probabilities summing to 100%. Without a defensible likelihood or prior, mark the central distribution `不可识别` and use explicitly conditional probability sensitivity or solve for the break-even probability at which the price-value verdict changes; do not fabricate posterior precision to complete the format. Cyclical, one-off, or backlog-timing signals should not automatically raise long-run growth. If the mechanism or reporting entity changes, rebuild the model rather than force an update.
4. **Value the joint scenarios (and decompose price into three layers when cyclical/narrative-heavy).** Carry the operating equation—volume, price/mix, take rate or spread, contribution, necessary fixed cost and capacity—through competitive capture, reinvestment, working capital, financing and net shares into scenario cash flows, equity values, and net investor payoffs before applying posterior probabilities. For cyclical, shortage-beneficiary, or narrative-driven tech stocks, avoid multiplying peak earnings by a steady-state multiple; decompose current price into three layers: **(1) Structural Business Value** (normalized mid-cycle earnings adjusted only for evidenced share gains, mix shift and durable new revenue × moat-matched multiple), **(2) Cycle / Allocation Premium** (discounted temporary excess profits over estimated shortage quarters, vanishing once capacity catches up), and **(3) Narrative & Optionality Premium** (`Current Price − Layer 1 − Layer 2`, flagging elevated multiple-compression risk whenever unproven optionality carries a large share of price, e.g., `> 30%` as a diagnostic warning rather than a rigid cutoff). Show normalized versus peak/trough earnings, sensitivity and tail outcomes, not just weighted growth or an average target. Apply the shared numeric-data rules, including the direct-arithmetic path for wholly hypothetical examples; a data validator does not validate the economic model.
5. **Reverse-engineer the price.** Treat market-implied growth as an inverse problem, not a unique observable. Show combinations of growth duration, steady-state margin, reinvestment/ROIC, dilution, discount rate, and terminal value consistent with price. Name fixed assumptions and free variables. A price alone identifies neither a unique joint forecast nor scenario probabilities; do not present these solutions as observed sell-side consensus.
6. **Compare value with price requirements (12–18m inflection & anti-anchoring probability-adjusted entry).** Identify the exact observed forecast or conditional hurdle that differs, what it already includes, the original evidence supporting the variant, its incremental per-share cash-flow effect and strongest rival. For cyclical, supply-demand or turnaround cases, test where industry capacity, inventory, demand and consensus earnings revisions will sit **12–18 months out** rather than anchoring on strong or weak current prints. For inflecting growth compounders, guard against **historical-price anchoring**: a 5–10x higher valuation *after* a company crosses the prototype-to-scale "Valley of Death" can offer superior **probability-adjusted expected value** than an earlier low-valuation coin flip—provided terminal scale depends on **≤ 3 high-certainty conditions** and you explicitly deduct **cumulative path-to-scale equity dilution** (capital-intensive buildouts can dilute early equity `80–90%` unless self-funded or financed via non-dilutive/asset-backed structures). Show whether prospective return comes from distributions and retained-value compounding, multiple/price convergence, or both; a realization route must not be counted twice. Keep common assumptions fixed for attribution, then stress joint risks. Do not confuse public good news or an above-market target with an unpriced advantage. Keep the operating forecast independently evidenced rather than fitting it to a preferred verdict. Conclude attractive, unattractive, no demonstrated edge or unresolved only to the extent supported by the scenarios and estimation error.
7. **Measure price/fundamental divergence and confirmation.** Separate changes in operating expectations from multiple expansion, monetary/liquidity impulse (direction over static level), theme crowding, short squeeze, and index flow. Note whether leading operating revisions, sector breadth and price behavior have begun **confirming** the forward variant or still run against it—distinguishing an actionable inflection from an early unconfirmed thesis that warrants a `wait` trigger.
8. **Define verification.** Name competing observable predictions, the source and comparable metric, economically justified breakpoint, maturation/disclosure lag and decision effect. Where the decisive variable is unreported, expose proxy limitations instead of treating absent disclosure as falsification.

## Sequential Bayesian Updates

Use the latest recoverable dated judgment as the starting state, not a new opinion assembled around the latest headline. Preserve its hypotheses, **prior provenance** (reference class, base rate or economics), stated **failure conditions**, information cutoff, probabilities/ranges and payoffs. **This update's posterior becomes the next update's prior**; it already incorporates the evidence used to reach it. If the prior is unavailable, say so and establish a new dated baseline rather than invent a history or default to 50/50.

For each material new observation, do not update merely because the headline sounds bullish or bearish. Apply a **two-question diagnosticity gate**:

1. **Diagnosticity (`区分力`):** `LR = P(E_t | H, E_{<t}) / P(E_t | ¬H, E_{<t})` — if explanation A were true versus its strongest rival B, how expected is this observation? **Always give an explicit quantitative LR estimate or bounded range** (e.g., `LR ≈ 1.5x`, `LR ∈ [1.2x, 2.0x]`, or explicit per-scenario relative likelihoods `L_i` with the underlying `P(E_t | H_i)` basis)—never stop at bare qualitative labels such as "显著", `LR >> 1` or `LR << 1`:
   - `LR ≈ 1` (e.g., `0.9x–1.1x`): **noise** — occurs whether `H` or `¬H` is true; do **not** move conviction or position even if the headline looks favorable.
   - `LR > 1` (quantified, e.g., `1.3x–2.0x` moderate / `>3x` strong): **confirming signal** — shifts odds toward `H` in proportion to the estimated ratio.
   - `LR < 1` (quantified, e.g., `0.5x–0.8x` moderate / `<0.3x` strong): **disconfirming signal** — revises odds against `H` in proportion to the estimated ratio.
2. **Incremental diagnosticity (`新增区分力`):** conditional on evidence already incorporated (`E_{<t}`), how much *new* separating power does `E_t` add? Secondary commentary, media reprints or KOL threads repeating an already-counted fact carry **incremental `LR = 1` (zero update)**; guard against echo-chamber double-counting.

`P(evidence | hypothesis)` is not `P(hypothesis | evidence)`. Keep verified observations separate from the analyst's likelihood assumptions and explain source reliability, observation timing and alternative causes where they matter.

When the likelihoods are supported, the sequential calculation is:

```text
L_i = P(E_t | H_i, evidence already used)
LR(A:B) = L_A / L_B
p_t(H_i) = p_previous(H_i) * L_i / sum_j(p_previous(H_j) * L_j)
posterior odds(A:B) = prior odds(A:B) * LR(A:B)
```

Illustrative contrast (illustrative assumptions only, not default numbers): testing `H` (genuine product moat) against `¬H` (marketing-bought growth) from a 30% prior (odds `0.43`): (1) revenue `+40%` alongside S&M `+50%` is likely under both (`80% / 75% => LR ≈ 1.07`, posterior `~31.5%` — noise, no position change); (2) a `20%` across-the-board price hike with flat churn is far likelier under a moat (`60% / 5% => LR = 12`, posterior `~84.7%` — high-diagnosticity update); (3) three KOL articles praising that same price hike add no independent fact (`incremental LR = 1`, posterior stays `84.7%`). Even when exact empirical frequencies are unavailable, express diagnosticity as an explicit conditional numeric range (e.g., `LR ≈ 1.3x–2.0x`) or per-scenario `L_i` bounds with its reasoning, rather than vague qualitative labels alone.

Belief odds `P(A)/P(B)` are not offered payoff odds `G/L`: the former update with relative evidence, while the latter come from the quote and state-contingent net payoffs. Do not substitute one for the other.

Show prior, likelihood/basis, substitution, posterior and uncertainty. The odds form requires finite applicable ratios; impossible-evidence or structural-zero cases need model/source review, not division by zero or a convenient epsilon. The product of unconditional likelihoods is valid only with justified conditional independence. Several articles repeating one contract are one underlying observation; for correlated new evidence use its support **conditional on the history**, not another full credit for the shared cause. Never reuse an old observation simply because it was retrieved again.

When exact point likelihoods lack empirical support, provide an explicitly labeled **conditional LR range** (e.g., `LR ∈ [1.2x, 1.8x]`) and the resulting posterior range—or solve for the **break-even LR threshold** required to flip the decision—rather than retreating to vague adjectives ("显著", `LR >> 1`) or presenting a single unverified number as objective precision. Non-discriminating/already-incorporated evidence (`LR ≈ 1` or `incremental LR = 1`) warrants no change. Missing or not-yet-due disclosure is not automatically adverse evidence; an observable milestone failing when due may be. If a new mechanism lies outside the existing hypothesis set, revise and version the model rather than force every observation into old buckets or convenient zero probabilities.

In the **existing** thesis row or equivalent prose, connect: `previous judgment/cutoff → new evidence and overlap → relative support for rivals → updated judgment → changed scenario cash flows/value/net EV → current bet posture → next discriminating observation`. For parameter-level updates, recalculate affected assumptions and reconcile their joint consequence. When new discriminating evidence is strong enough to **change the choice** (breached core assumption, flipped odds or new regime), **step back into a clean-sheet re-evaluation ("think box")**: re-derive the mechanism, recompute commitment posture, downside risk and worst-case loss from scratch at today's quote rather than anchoring to legacy size or incremental tinkering, and align the conditional recommendation decisively with the updated judgment (subject to actual liquidity, tax and portfolio constraints). A higher success probability need not justify adding if price, costs or concentration worsen; a price-only change can alter the offered payoff without a warranted business-probability update. Reapply the [bet decision constraints](uncertainty-exposure.md#required-final-bet-recommendation), keeping numerical sizing conditional on actual portfolio inputs.

Choose the next observation by its ability to distinguish the live explanations and change the decision, not by how reassuring it would be. No new diary, automatic watchlist, recurring polling or trade is authorized by this loop; the next evidence arrival starts another scoped update with the preserved posterior.

## Output

When integrated into Mode A, contribute the relevant scenarios, belief update, price requirements and uncertainty to one report; the standalone outline below is not a second mandatory report. Skip out-of-scope valuation/exposure sections for business-only work.

For company-level stock-opportunity or valuation work, the integrated report's closing synthesis contains one compact table: scenario and horizon; the decisive causal transition from starting state through participant response and constraint; normalized earnings/FCF and financing/dilution; analyst probability or conditional sensitivity; per-share value; return/downside from the dated quote; decisive evidence and falsifier. Follow it with the probability-weighted value/return when a distribution is defensible, or the break-even probability and valuation sensitivity when it is not. Then list the discriminating signals to observe and genuine potential catalysts within the next six months, and end the main body with [the supported bet recommendation](uncertainty-exposure.md#required-final-bet-recommendation) (followed by the data/calculation appendix when applicable). Do not merge option-implied risk-neutral probabilities into the analyst distribution.

The functional blocks below define required analytical coverage, **not literal user-facing headings**; phrase delivered section titles around the specific company's investment questions rather than internal labels like `Causal Sandbox` or `Prior And Posterior`:

```markdown
## Company And Decision
## Prior And Posterior Joint Scenarios
## Scenario Cash Flows, Values, Net Returns, And Tail
## Reverse-DCF / Market-Implied Joint Assumptions
## Price Versus Fundamental Update
## Valuation State And Scenario Range
## Upside Requirements And Downside Risks
## Verification Window, Falsifier, And Conditional Exposure Posture
## Sources And Missing Inputs
## Final Bet / No-Bet Recommendation And Binding Constraints
```

Keep thesis quality, valuation and exposure separate. The final conditional research posture needs evidence, substituted payoff calculations, uncertainty and a binding risk gate; numerical sizing requires actual portfolio constraints. Do not default to a starter position, infer an existing holding or treat the research conclusion as trade authorization.
