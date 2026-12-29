# Quant training progress

Last updated 29 December 2026.

## Current focus and next step

**Current position.** Zak paused Project 10 for case-interview practice and completed the pandas refactors of Projects 6–8. Each notebook now runs the original and vectorised versions. The [benchmark table](README.md#vectorised-note-calculations) records timings at 1,500 scenarios. Project 9 still uses the original functions.

**Suggested next interview drill.** Give Zak a Trigger Note with an incomplete payment schedule. Ask him to predict what happens when an active observation has no matching payment date, then let him write a failing test and decide how to validate the input. The current vectorised lookup can quietly return a missing date. Keep repeat practice in the separate drills project.

**Separate structured-products investigation.** For Zak's research on equity-linked autocallables, resume from the [research log](research/structured_products/RESEARCH_LOG.md) and [conversation](research/structured_products/TRANSCRIPT.md). Discuss the economics of the conditional coupon directly. Skip Exercise 1.1. The LaTeX and PDF report is on hold.

**When returning to [Project 10](notebooks/10_triple_dutch_monte_carlo.ipynb).** Zak has derived the terminal share price for a generic drift. Resume at Section 1. Ask what the drift represents under each measure and how dividends enter. Leave the two expressions, Adyen mean prediction and first simulation to him.

**Other open practice.** Write a small boundary test unaided for a fresh path-dependent payoff. Practise distinguishing a scalar from a Series, reducing a Boolean mask, and checking for a missing date with `isna()`.

**Project 3 continuity:** multi-period European call/put pricers and benchmark/parity assertions remain in `notebooks/03_binomial_replication.ipynb`. The proposed next step is still a shared payoff-driven pricing engine, followed by input validation and boundary cases. Fixed-maturity trees, convergence and American exercise remain unimplemented.

Read `AGENTS.md` for lasting teaching preferences. This file records project progress and handoff context; it is not a full conversation transcript. Verify relevant project state before relying on historical notes.

## Case interview preparation, 26 November 2026

Zak reported that Van Lanschot Kempen invited him to the case-interview stage and that the quant recruiter gave positive feedback on his previous interview. The recruiter advised him to read the forthcoming brochure thoroughly and brush up on Python syntax. The brochure is expected a few days before the interview. Once it arrives, use its details to prioritise preparation.

Zak feels more confident reasoning through a case than recalling the Python syntax to implement his approach. He started short, chat-guided Python practice alongside the bond case on 26 November.

- Give one short task in plain English. Let Zak type and run his first attempt unaided, then review where he got stuck. Distinguish a syntax lapse, such as combining Boolean masks, from uncertainty about an object, such as what the group in a `groupby` loop contains. For the latter, inspecting a small intermediate result helped him.
- Start with core Python and pandas, particularly loop unpacking, collecting results, row and column selection, grouping, merging and missing values. Then mix in NumPy shapes, axes and elementwise operations, plus basic labelled line or scatter plots.
- The suggested rhythm is 10–15 minutes on most days. Revisit difficult operations after a gap with different data, sometimes rebuilding a small piece of a previous case from memory. An occasional unfamiliar timed mini-case can check whether Zak can choose and combine the operations independently. Track unaided completion and recovery from errors.
- A website similar to the arithmetic trainer remains an option to reconsider after trying the notebook format and seeing which operations need repetition.

## Training direction

Prepare for institutional Quant Analyst work and relevant Quant Developer skills, with Van Lanschot Kempen QED-type roles as a benchmark. Develop Python fluency alongside mathematical reasoning, pricing, risk and data skills. Use hints, manageable steps and the cycle: formulate -> predict -> implement -> test -> explain.

Zak generally uses the separate drills project to recreate existing projects for practice. He prefers to use this lab for work that adds new material.

The earlier weekly plan was provisional; no detailed revised schedule has been agreed. Do not use the old Excel preparation tracker.

## Project 1: Payoffs and profit

**Status:** existing payoff implementation and introductory notebook available; reuse these foundations in later pricing work. The original implementation dates and full teaching history are not recorded here.

**Aim:** express long/short call, put and forward payoffs, distinguish payoff from profit, and develop vectorised Python calculations with independent checks.

**Files:**

- `src/options_lab/payoffs.py`
- `tests/test_payoffs.py`
- `notebooks/01_payoffs_intro.ipynb`

**Recorded outcome:** the module implements vectorised long/short call, put and forward payoffs. Seven tests cover independently known values and long/short sign relationships. The notebook contains payoff plotting code and saved outputs. Cash-flow understanding was reinforced in Project 2; do not infer complete mastery of pricing from the existence of payoff code.

### Dated progress

- **7 November 2026:** the handoff records seven passing pytest tests on the desktop using the existing `.venv` and `PYTHONPATH=src`. The introductory notebook was inspected but not freshly executed.
- **10 November 2026:** module and test source inspected again while reorganising this handoff. No changes to those files and no fresh test execution.

## Project 2: Discrete models and Monte Carlo

**Status:** core exercise and simulation extension completed with guidance. Continue reinforcing interpretation in later applications; completion does not imply independent fluency in every concept.

**Aim:** connect a derived probability distribution to exact enumeration, expected trading profits, simulation estimates and uncertainty.

**File:** `notebooks/02_discrete_models.ipynb`. The exploratory function and assertions remain in this notebook. No `src/options_lab/discrete_models.py` or `tests/test_discrete_models.py` exists as of the 10 November file inspection.

### Problem and established results

Two independent fair six-sided dice are rolled. The contract pays `X = max(D1, D2)` euros. Settlement is immediate, with no transaction costs; the objective is expected profit without a risk penalty. The dealer bid is EUR 4.20 and ask EUR 4.60. The choices are buy one, sell one or do nothing.

- Zak derived `P(X <= k) = k^2/36`, `P(X = k) = (2k - 1)/36` for integer `k = 1, ..., 6`, and `E[X] = 161/36` euros.
- Buying gives `X - ask`; selling gives `bid - X`. Expected buyer profit is approximately EUR -0.1278 and seller profit EUR -0.2722, so doing nothing maximises expected profit.
- Positive payout does not imply positive profit. Positive expected profit does not guarantee profit on an individual contract. These are expectations under the stated dice model, not a general derivative-pricing rule or an arbitrage argument.

### Demonstrated work and points to reinforce

- Built all 36 ordered outcomes with NumPy arrays, reshaping and broadcasting; counted probabilities and checked the expected payout against independently derived mathematics.
- Wrote `dice_maxima(n_faces)` for positive integer inputs and hand-written one-face/two-face checks. Used `assert`, `np.isclose` for floating-point results and `np.array_equal` for integer arrays.
- Generated reproducible dice pairs, calculated row maxima and estimated their mean. Implemented sample standard deviation, standard error, approximate 95% confidence intervals and repeated-experiment coverage.
- Correctly predicted that quadrupling trials halves standard error. Discussed why realised error can nevertheless increase on a particular run.
- Needed repeated explanation of sample standard deviation versus standard error, actual discrepancy versus estimated uncertainty, and confidence-interval coverage. Reinforce these through applications rather than assuming they are fully consolidated.
- Corrected confusion between the fixed true expectation and each interval's sample mean, and between trials per experiment and number of experiments. Every constructed interval contains its own centre; coverage asks whether it contains the true expectation.
- Python still benefits from short steps: scalar versus array indexing, shapes and axes, `range`, accumulation, indentation, retaining results, seed placement and displaying output. Leave the first implementation to Zak.

### Dated progress

**7 November 2026 — exercise recorded**

The dice problem and the cumulative-probability hint were recorded as unattempted. No solution had been supplied at that handoff.

**9 November 2026 — derivation and exact enumeration**

- Derived the distribution and expectation. Initially used a single-die variable when differencing cumulative probabilities, and reversed the seller's profit sign; corrected both after feedback.
- Created the notebook with the problem, derivation, `(6, 6)` maxima table, probability loop and buyer/seller profit arrays. Reviewed source and saved outputs agreeing with the theoretical results.
- Understood that buying at an ask of EUR 4.40 has positive expected profit but can lose on a roll of (1, 1). Discussed long-run average profit without claiming guaranteed loss over every finite sequence.

**10 November 2026 — checks and reusable function**

- Added probability accumulation and assertions for total probability and expected payout. Corrected an attempt to index a scalar as `prob[k]`.
- Implemented `dice_maxima(n_faces)` and assertions against `[[1]]` and `[[1, 2], [2, 2]]`. Source was correct on review; the function cell's null execution count does not verify that the assertions ran.

**10 November 2026 — simulation and uncertainty**

- Used `np.random.default_rng(42)`, `rng.integers(1, 7, size=(n, 2))` and `np.max(rolls, axis=1)`. Corrected the initial `(2, 1000)` orientation. Practised slicing, output labels and f-strings; briefly discussed sampling floats and letters.
- Replaced a strict simulation-versus-exact assertion with an assessment of sampling uncertainty. Implemented `estimated_se = np.std(simulated_maxima, ddof=1) / np.sqrt(simulated_maxima.size)`.
- Explained the N-1 sample-variance denominator, including that unbiased variance does not imply exactly unbiased sample standard deviation.
- Reviewed these saved results for seed 42:

| Trials per experiment | Estimated mean (EUR) | Exact minus estimated (EUR) | Estimated SE (EUR) |
| --- | --- | --- | --- |
| 1,000 | 4.453 | 0.01922 | 0.04499 |
| 4,000 | 4.43675 | 0.03547 | 0.02243 |

The 1,000-trial result was inspected earlier; the notebook was subsequently changed to 4,000 trials. The latter estimate was about 1.58 standard errors below the truth.

- Constructed `mean +/- 1.96 * estimated_se`. Explained the normal approximation, approximately 68% coverage for one SE and 95% for 1.96 SE, and why coverage is not a guarantee. Removed an assertion requiring every interval to contain the benchmark.
- Wrote a loop with the generator initialised outside it, correcting `for i in 3` to `range(3)`. Counted **194 covering intervals out of 200 experiments**, each with 4,000 dice pairs: **97% observed coverage**. Discussed sampling variation around nominal 95% coverage.
- Zak wrote a conclusion. At his documentation request, the assistant clarified its coverage wording and corrected the missing “not” in “does not guarantee”.

**10 November 2026 — application to expected profit and closure**

- Discussed shifting `[L,U]` to `[L-a,U-a]` for expected buyer profit at fixed ask `a`; standard error and width stay unchanged.
- At an ask of EUR 4.45, the reviewed single-run profit interval includes zero although exact expected profit is approximately EUR 0.02222. Zak recognised that greater simulation precision would help assess the sign. This application was discussed algebraically; no new implementation was assigned.
- Added the final Markdown reminder: more trials reduce sampling uncertainty without removing individual-contract loss risk; intervals depend on the assumed model. Closed this learning block and selected binomial replication as the next direction.

### Verification and notebook cautions

Source and saved outputs were reviewed; the assistant did not freshly execute the whole notebook or run pytest during this project session. A null execution count is not proof of a successful run. Notebook changes were sometimes unsaved, so save before requesting review.

The repeated-experiment cell overwrites names such as `simulated_mean` and `lower_bound` from the earlier single-run cell. Rerun the relevant cell before reusing its results. The initial trading conclusion retains informal long-run wording; the discussion distinguished negative expectation from certain finite-sample loss.

## Project 3: Binomial pricing, replication and backward induction

**Status:** in progress. One-period theory, explicit two-period hedging, multi-period European call/put implementations and selected benchmark/parity checks have been completed with guidance. Consolidation, input validation and extensions remain open.

**Aim:** connect statewise replication, no-arbitrage pricing, risk-neutral valuation and dynamic hedging, then implement backward induction for a recombining tree.

**Files:** `notebooks/03_binomial_replication.ipynb`, reusing `src/options_lab/payoffs.py`. Pricing functions and exploratory checks currently live in the notebook.

### Established work, recorded 13 November 2026

These notes summarise the intervening training discussions and notebook reviews. Individual earlier session dates were not recorded here.

- Used a practice model with stock price EUR 100, terminal prices EUR 120/80, strike EUR 100 and cash growth factor `R=1.05`. Assumptions include no dividends, frictionless trading, fractional shares, short selling and borrowing/lending at the same rate. Both states are possible.
- Derived call replication with delta `0.5`, cash `-800/21` euros and initial price `250/21`, approximately EUR 11.904762. Negative cash denotes borrowing. Worked through arbitrage cash flows for both an underpriced and an overpriced call.
- Distinguished stock price, strike, option premium, terminal payoff and financing cost. Matching both state payoffs determines the replication cost independently of real-world state probabilities.
- Derived risk-neutral up weight `q=(R*S_0-S_d)/(S_u-S_d)=5/8` and the discounted weighted-payoff price. Zak showed algebraically that this equals the replicating portfolio cost. Discussed real-world expected payoff EUR 16 with up probability 80%, and the strict no-arbitrage condition `S_d < R*S_0 < S_u`, including stock/cash arbitrage when it fails.
- Wrote one-period call and put pricing functions and a general `replicate_one_period` function. Its tuple contains delta, cash, q, replication price and risk-neutral price, in that order. Assertions check both state payoffs and agreement of pricing methods.
- Explored call strike EUR 110 and a strike above both terminal prices. Derived put delta `-0.5`, cash `60/1.05` euros and price approximately EUR 7.142857. Checked put–call parity `C_0-P_0=S_0-K/R` with `np.isclose`, discussing floating-point rounding.
- Resolved notebook imports using the existing source-path setup. Practised retaining full function results, tuple indexing and execution order. A running kernel previously masked a variable used before assignment, which was subsequently reordered.

### Two-period replication and hedging, reviewed 13 November 2026

- Extended the model with `u=1.2`, `d=0.8` and `R=1.05` per period, European expiry at `t=2`. Terminal stock prices are EUR 64, 96 and 144, with call payoffs EUR 0, 0 and 44.
- Worked backwards from final payoffs to continuing option values at `t=1`. Up-node value is approximately EUR 26.190476 and down-node value is zero. Reinforced why immediate exercise value EUR 20 at the up node is different from the continuing European option value.
- Calculated initial price approximately EUR 15.589569 and checked against `44*q**2/R**2`. Initial delta is approximately 0.654762 and cash approximately EUR -49.886621. After an up move, delta is `11/12` and cash approximately EUR -83.809524. After a down move, both holdings are zero.
- Verified self-financing rebalancing in both states with assertions. Buying approximately 0.261905 extra shares after an up move requires additional borrowing. After a down move, selling the initial shares raises approximately EUR 52.380952, exactly repaying the accrued loan.
- Checked up–down and up–up terminal portfolio values against call payoffs, using the rebalanced cash position. Saved execution count 20 showed no errors and price output EUR 15.590. Zero holdings after the first down move explain zero terminal payoffs along both remaining paths.

### Current multi-period attempt and open learning point, 13 November 2026

- Generated the `n+1` terminal stock prices in ascending order using a list comprehension with `S_0*u**k*d**(n-k)`. Correctly paired neighbouring children in a discounted risk-neutral calculation.
- For `n=3`, reviewed saved output `[0, 9.04761905, 48.76190476]` for the three option values at `t=2`. Discussed shrinking layers `4 -> 3 -> 2 -> 1` and constant `q=(R-d)/(u-d)` when multipliers and the cash growth factor are the same at every node.
- Introduced NumPy slices `[:-1]` and `[1:]` for neighbouring pairs. Zak currently uses a list comprehension, which can remain while he consolidates the calculation.
- At the 13 November handoff, the saved cell used `n=2`, created `stock_prices` and a separate `call_payoffs` array, and bounded the function's loop with `len(stock_prices)-1`. The function still applied `call_payoff` internally and was called with stock prices. Revision to operate directly on option values was pending at that checkpoint.
- Explained why applying the payoff function to a continuing option value would lose that value. Terminal payoffs are calculated once, then every backward step weights and discounts the resulting child option values. Zak asked for this explanation immediately before ending the session, so understanding remains to be checked through his implementation.
- At that checkpoint, the cell had a null execution count with retained output `[0, 26.19047619]` and terminal payoffs `[0, 0, 44]`. No complete multi-period pricer had yet been implemented. Later progress is recorded below.

### Session resumed, 16 November 2026

- Confirmed that the 13 November handoff was saved and includes the one-period theory, two-period replication, self-financing checks and unfinished multi-period function.
- Reinspected the last notebook cell after Zak reported a computer shutdown. The saved implementation remains at the pending revision described above. No new completed calculation or demonstrated understanding has been recorded since that handoff.
- Restated the immediate task: make `backward_step` accept child option values, use the input length for neighbouring pairs, and apply it first to `call_payoffs` and then to its own result. With the current `n=2`, array lengths should shrink `3 -> 2 -> 1`, with the final value checked against the earlier two-period replication price.
- Supplied terminal commands to stage the notebook and handoff, commit and push to `origin main`. Completion of those user-run commands has not been verified.

### Guided function revision, 16 November 2026

- Zak requested stronger guidance through hints, including for individual code replacements. Updated `AGENTS.md` with that primary teaching instruction. Keep exercise implementation with Zak unless he explicitly requests direct code or a solution.
- Worked through function parameters versus global variables, input versus output arrays, and terminal stock prices versus option payoffs versus continuing option values. Needed several concrete examples before correctly using the supplied `values` array throughout `backward_step`.
- Established overlapping neighbouring pairs. An array of length `m` has `m-1` pairs. Corrected the proposed `m/2` count, reliance on global `n` and global `stock_prices`, and accidental reapplication of `call_payoff` inside the backward step.
- Completed `backward_step(values, q, R)` using a list comprehension over `len(values)-1`. Zak recognised that each output layer supplies the next call's input. Continued from terminal `call_payoffs`, preserving ascending stock-price order and weights `(1-q)` for the lower child and `q` for the upper child.

### Repeated backward induction and interpretation, 17 November 2026

- Wrote a while-loop starting from `call_payoffs.copy()`. Initially continued while at least one entry remained and produced an empty array after reaching the initial price. Corrected the condition to `len(current_values) >= 2`, stopping at one entry.
- Reviewed the two-period result EUR 15.58956916 and its assertion against the explicit replication result. Renamed the evolving array `current_values`, then discussed returning its single entry.
- Explained copying versus rebinding. The current backward step returns a new array, so assigning it to `current_values` preserves the terminal payoff array even without `.copy()`. A copy creates independent storage if entries are subsequently modified in place.
- Discussed how the assumed stock dynamics enter pricing, exact replication within the model, volatility and implied volatility, and practical hedging limitations. This was conceptual discussion, with primary-source references, rather than a new implementation. Reinforce understanding through later applications.
- Explained that increasing `n` while holding per-period `u`, `d` and `R` fixed lengthens the horizon. Refining a fixed maturity requires adjusting the per-period parameters. A saved exploratory `n=10` run, reviewed on 19 November, ended at approximately EUR 44.69179528. That run was not independently benchmarked.

### Reusable pricers and multi-period parity, 19 November 2026

- Verified a saved one-period loop result of EUR 11.90476190 and the matching earlier call price. Derived `q` from `q*S_u+(1-q)*S_d=R*S_0` and recognised that substituting stock multipliers removes `S_0` from the expression for `q`.
- Designed `call_value_calculator(S_0, K, u, d, R, n)`. Corrected an initial omission of `K` from the arguments, which had left it dependent on notebook global state. The function calculates `q`, terminal prices/payoffs, repeatedly calls `backward_step`, and returns `current_values[0]` as a scalar.
- Implemented `put_value_calculator` with the same inputs and backward induction, changing the terminal payoff to `put_payoff`. Both functions reuse the notebook's `backward_step` and imported payoff helpers.
- Reviewed saved assertions comparing the call pricer at `n=1` with `Call_0`, the call at `n=2` with `C_0`, and the put at `n=1` with `Put_0`. These reference earlier replication examples. The naming of `C_0` still denotes the two-period example in this notebook.
- Zak derived the borrowing amount `K/R**n` needed to repay `K` after `n` periods and implemented the multi-period parity check `C_0-P_0=S_0-K/R**n` for the same strike and maturity, under the existing no-dividend assumptions.
- Latest saved pricing cell has execution count 14, no saved error, and three-period outputs approximately EUR 21.12352877659 for the call and EUR 7.50728862974 for the put. Its parity assertion compares the three-period price difference with `S_0-K/R**3`. Zak also reported that it passed. The assertion is mathematically correct for the current matching inputs; a broader parameter sweep has not been performed.

### Verification, limitations and proposed continuation

The assistant reviewed notebook source and saved outputs, without freshly executing the notebook or pytest during this block. Save and rerun relevant cells when resuming, checking kernel state if behaviour differs. The latest assertions depend on earlier notebook benchmark variables, so execution order still matters.

The two pricing functions duplicate the same tree and induction logic. They currently assume valid inputs and do not enforce the no-arbitrage condition, positive stock/cash parameters or an integer step count. Boundary cases such as expiry at `n=0` have not been explicitly checked. Keep per-period `R` distinct from an annual interest rate. American exercise, volatility-based tree construction, convergence tests, sensitivity analysis and calibration remain unimplemented.

Suggested next sequence is a shared European pricing engine with an explicit payoff input, validation and independent boundary checks, then a fixed-maturity volatility-based tree. Discuss each step's purpose and leave the first implementation to Zak. Module extraction and automated tests can follow the established notebook behaviour. This is a proposed progression rather than a fixed syllabus.

## Project 4: Option portfolio under a spot shock

**Status, 24 November 2026:** complete as guided synthetic interview practice. This is not claimed to be an actual employer case or an independently completed timed assessment. The former standalone interview-preparation notebook was integrated as Project 4 on 22 November.

**Files:** `notebooks/04_option_portfolio_spot_shock.ipynb`, `data/04_option_portfolio_spot_shock/positions.csv`, and `data/04_option_portfolio_spot_shock/market.csv`.

- Practised DataFrame/Series selection, positional versus label indexing, NumPy conversion, array accumulation, and column assignment.
- Removed identical market rows, retained trade rows with a left merge on underlying, and enforced many-to-one market keys.
- Calculated per-trade spot-shock P&L, grouped by underlying using `sum(min_count=1)`, and calculated a covered-position total. Missing P&L remains distinct from zero.
- Zak added `PnL_check`, calculating the formula explicitly for each trade, and `assert np.allclose(PnL, PnL_check, equal_nan=True)`. This is a completed consistency check of `scenario_PnL`, including agreement on missing results. It is useful but shares the same DataFrame inputs and formula, so cannot independently establish correct matching, units or financial interpretation.
- Zak corrected the coverage calculation and reporting: five original trades are covered and one is not. His `uncovered(positions)` function returns `['T5']`. He corrected both the initial reliance on global `positions_new` and the mixing of index labels with positional `.iloc` selection; the final function uses its argument and positional indexing consistently.
- Added a risk explanation identifying ALP as the largest net loss contributor, T5 as lacking market coverage, and fixed delta as a local approximation rather than full option repricing. The note now explicitly says delta is frozen in the approximation; this does not establish zero gamma for the actual options.
- Calculation cells were preserved. Migration added a problem statement/status, repository-relative data loading, portable kernel metadata, pandas/tzdata requirements and README links. Original CSV bytes were retained, including the duplicate used by the exercise.

**Integration verification on 22 November 2026:** all code cells in Projects 1–4 executed successfully in separate fresh Python 3.13 kernels from `notebooks/`; Project 4 additionally executed from the repository root. Project 4 outputs were refreshed. All seven existing pytest tests passed, and `pip check` reported no broken requirements. Earlier notebook outputs were not rewritten by these checks. These are historical integration results, not newly rerun pytest results for the completed notebook.

### Completion review, 24 November 2026

On 23 November the assistant extracted the final `uncovered` definition and tested it in isolation without notebook globals. It passed independent examples with non-consecutive index labels and multiple missing P&Ls, no missing values including a valid zero, and an empty table. These diagnostic checks were executed externally; they were not added as notebook cells or automated test files.

On 24 November all saved Project 4 code cells were executed sequentially in a fresh Python process from the repository root. This was a fresh execution of the code, not a Jupyter-kernel run, and it did not rewrite saved notebook outputs. Additional checks verified retained trade count, unique cleaned market keys, uncovered trade identification, covered count, total P&L and largest loss contributor. All passed. No fresh execution or pytest run was needed for the subsequent progress-file-only edit.

| Requirement | Completion evidence |
| --- | --- |
| Per-trade scenario P&L | Implemented and displayed in `positions_new`. |
| One copy of each identical market record | Implemented with `.drop_duplicates()`; the original CSV deliberately retains its duplicate. |
| List trades without market data | `uncovered(positions_new)` returns and prints `['T5']`. |
| Net P&L by underlying | ALP: EUR -2,080; BRV: EUR 100; CEN: EUR 700; DOR: missing. Uses `groupby`, `sum(min_count=1)` and `reset_index()`. |
| Total for covered positions | EUR -1,280, excluding unavailable P&L; this is not the total risk of all six trades. |
| Covered original trade count | Five of six trades; one uncovered trade. |
| Calculation check | `PnL_check` and `np.allclose(..., equal_nan=True)` compare expanded algebra with `scenario_PnL`. Accepted as the substitute for the written hand calculation at Zak's explicit request. This is a consistency check, not an independent pricing benchmark. |
| Duplicate or missing-match check | `validate="many_to_one"` guards market-key uniqueness. Assistant-run independent missing-value cases and final retained-trade/uncovered-ID checks passed; no further learner-written diagnostic is required to close this exercise. |
| Risk explanation | Present: names ALP, identifies T5 as missing market coverage and explains the fixed-delta approximation. |

**Learning points to reinforce through future cases:** Series versus DataFrame; labels versus positions; function arguments versus globals; retaining returned results; matching by business key rather than row order; per-trade versus grouped counts; missing data versus zero P&L; and local sensitivity versus full repricing. Substantial step-by-step guidance was used, so completion does not establish independent pandas fluency under time pressure.

**Optional tidy-up only:** the notebook still contains an obsolete Markdown reference to a coverage issue, although the reporting is now correct. Presentation, prose length and spelling, repeated calculations and the unused `Delta_S2` helper can be revisited if desired. These are not unfinished assignment requirements. Do not extend or rewrite Zak's exercise code without a new request.

## Project 5: Bond book under a yield curve twist

**Status, 27 November 2026.** Complete as guided synthetic interview practice. The notebook reports base and shocked prices, signed position P&L and total book P&L in euros. It discounts cash flows using continuously compounded zero rates and linearly interpolates the rates and shocks at payment dates.

**Files.** `notebooks/05_bond_book_yield_curve_twist.ipynb`, the three case CSVs in `data/05_bond_book_yield_curve_twist/`, and the larger synthetic `cashflows.csv` and `curve.csv` in its `stress_test/` subdirectory.

- Left-joined the cash flows to the curve by payment year and identified the distinct missing dates, 1.5 and 2.5 years. The two 1.5-year cash flows share one interpolation input.
- Used `zip` to pair each missing date with its distance Series. Retrieved both bounding curve rows using Boolean masks, `.idxmin()` and `.loc`. Fixed a repeated `above` mask that selected the same row twice and caused division by zero. Practised reading a selected row as a Series indexed by column name.
- Corrected the weights in `linear_inter` after tracing the value returned at the lower endpoint. Both case dates are midpoints, where equal weights had hidden the error. The notebook interpolates base zero rates and basis-point shocks separately. Discussed why interpolation after adding the shocks at the quoted maturities gives the same result once the units agree.
- Built a lookup with one row per missing date and left-merged it back into the cash flows. Practised naming Series and columns, interpreting merge suffixes, and using `.fillna()` with a fallback Series to preserve quoted values and fill interpolated ones. Retained `bond_id` and all nine cash-flow rows. Trimmed comments and corrected the explanation of the join key.
- Replaced the dictionary of Boolean masks with `.groupby("bond_id")`. Practised distinguishing the `DataFrameGroupBy` object from the individual DataFrame it yields for each bond, and using `.get_group()` to inspect one schedule. The group supplies the three aligned Series for `bond_prices`. The bond ID and price go into one result dictionary, and the list of dictionaries becomes `bond_prices_df`. Each bond is priced once.
- The pricer uses Python's `sum()` for the generator and converts percentage quotes to decimal rates inside the function. The rate inputs are already matched to the payment dates.
- Replaced the per-date concatenation of two growing Series with a list of dictionaries, one per missing payment year. The lookup DataFrame is built once with named columns. Keeping those columns when the lookup has zero rows lets the same merge work when every date is already quoted.
- Added `validate="many_to_one"` to the initial curve merge. Repeated payment dates on the cash-flow side are valid, and a duplicate maturity quote now raises a `MergeError` before it can multiply a cash-flow row. Added a range guard before interpolation. It combines two Boolean Series with `|` and uses `.any()` to raise a `ValueError` for dates below or above the quoted range. The bounds themselves are valid.
- `bond_prices(cashflows, curve)` accepts one or more bond schedules and the quoted curve. It matches rates at the payment dates and returns one row per bond with both prices. `bond_prices_calculator` defaults the shock to a scalar zero, which pandas applies to every rate. In the shocked case pandas aligns the supplied shock Series by cash-flow index. Zak corrected the unit conversion from basis points to percentage points and then from percentage quotes to decimal rates.
- The caller joins prices to positions by `bond_id` with `validate="one_to_one"`. Practised using `.assign(PnL=...)` with a lambda that receives the merged table. The final calculation reads both prices and the signed quantity from that table, so the positions CSV can have a different row order. Zak resolved a name collision that led to calling the DataFrame as a function.
- Used `all()` to assert that every bond's zero-shock price equals its base price. The notebook explains the pricing model, the optional shock input and why B03 is the largest loss contributor. No unaided attempt timing was recorded.

**Verification, 25 November 2026.** Ran all saved code cells sequentially in a fresh Python process. Independent discounting matched the three base prices in euros per bond: B01 97.530991, B02 101.989544 and B03 105.070718. B01 provides the single-payment benchmark. Checked both interpolation endpoints, an off-centre date, the nine original rate and shock pairs, and the all-quoted case. Injecting a duplicate quote and testing dates just beyond either curve boundary raised the expected errors. These diagnostics ran outside the notebook.

**Stress test, 25 November 2026.** The synthetic input has 71,602 cash flows across 2,000 bonds, 256 unsorted curve quotes and 2,445 distinct dates requiring interpolation. Both lookup versions preserved the input rows and matched `np.interp` for zero rates and shocks and an independent discounted sum for every base price. The median cell runtime over three runs was 36.1 s for the original lookup and 34.4 s for the revised lookup. A later run of that version with both guards passed on the same inputs in 18.9 s, excluding CSV loading and the reference calculation. That was a single run. Its maximum absolute base-price difference was about EUR 6.8e-13. The stress test covered base valuation and matched shocks.

**Completion verification, 27 November 2026.** Ran all saved code cells in fresh Python namespaces from the repository root and `notebooks/`. A standalone single-bond call succeeded with just the schedule and curve. Independent discounting verified all three base prices, shocked prices and signed position P&Ls. B01's shocked price matched the single-payment benchmark of EUR 97.336124. The book P&L was EUR -32.566186, with B03 the largest loss at EUR -26.622373. A full rerun with zero curve shocks gave exactly zero P&L for each bond and the book. The completion checks used the original case inputs.

## Project 6: Trigger Note cash-flow reconciliation

**Status, 6 December 2026.** Complete as guided synthetic interview practice. The [notebook](notebooks/06_trigger_note_cash_flow_reconciliation.ipynb) imports the [cash-flow function](src/options_lab/trigger_note.py) and displays separate premiums, principal and total payments for each [scenario](data/06_trigger_note_cash_flow_reconciliation/scenario_paths.csv). The [pytest checks](tests/test_trigger_note.py) cover exact premium-barrier equality and confirm that changing a supplied close after autocall leaves the schedule unchanged.

### Step-by-step progress

1. **Track coupon memory.** Sorted observations within each scenario and used a counter for unpaid premiums. When a payment qualified, used the counter to calculate the current and missed premiums together, then reset it. Used `break` to stop processing an autocall path after recording its redemption payment.
2. **Build the cash-flow schedule.** Calculated premium and principal in local variables before constructing the output row, so their sum could populate `total_in_euros` immediately. Recorded zero-payment rows alongside continue, autocall and maturity events.
3. **Align observations and expose the note terms.** Replaced a fixed row shift with column-wise division by each index's starting level. Moved the starting levels, nominal, premium rate, payment dates and three barriers into function arguments. Checked that doubling nominal scaled every euro amount without changing events or worst-of levels.
4. **Take the worst-of across the basket.** Replaced pairwise index comparisons with one minimum per observation. A combined-run check caught a lookup against the full table that fed P1's levels into P2 and P3. Switched the lookup to the current scenario group and checked each path against a standalone run.
5. **Use the dictionary to define the basket.** An extra-column test exposed that dropping only the two identifier columns let metadata enter the calculation. Used the starting-level keys to select columns for both normalisation and the minimum. Kept the original names on the normalised copy to resolve a `KeyError` caused by renaming the columns before selecting them by key.
6. **Move the function and reconcile the results.** Moved the calculation to `src/options_lab/trigger_note.py` and loaded the notebook's `src` path before importing it. Rechecked row counts, dates, events and cash amounts, including shuffled input and a third index that changed the memory payment.
7. **Write the automated checks.** Built a four-row synthetic path in the test file. For barrier equality, selected one premium cell after a row or one-element list had returned a Series. For early redemption, compared schedules before and after modifying a later close and used `.iloc[-1]` to check the final event.
8. **Explain the results.** The assistant wrote the hand calculation for P1's catch-up premium. Zak identified P1 as the early redemption path and used P3 to explain why looking only at Index B can mislead. The assistant edited that explanation into the finished notebook and restored the original €1,000 nominal for the displayed case.

**Verified outcome.** At the exercise's €1,000 nominal, P1 pays €140 in catch-up premium at observation two and autocalls at observation three for a final payment of €1,070. P2 and P3 mature with final payments of €1,000 and €630. The €2,000 trial doubled the euro amounts while leaving dates, events and worst-of levels unchanged.

**Completion verification, 6 December 2026.** Re-ran the renamed notebook from the repository root and `notebooks/` in fresh Python processes. Verified all 11 cash flows and repeated the nominal-scaling check. All nine pytest tests passed, including the two new Trigger Note tests.

### Zak's retrospective, 6 December 2026

**Time and outcome.** The exercise was allocated 40 minutes. Zak reported more than three hours of active work and estimated roughly four hours including debugging. He considered the project a success and felt he had learnt a lot. Much of the extra time went into trying approaches he later set aside.

- **Preparing the inputs came relatively quickly.** Zak built the normalised index table early on. His first version used hard-coded `.shift()` calls to line up values. Dividing each index column by its own starting level made that step simpler and kept each observation on its original row.
- **Calculating what went into each row took much longer.** Zak settled early on using a dictionary for each output row, then struggled to produce the amounts and events it needed. He explored branches for individual scenarios, pairwise Boolean comparisons and masks. Computing one worst-of level with `np.min()` at each observation let the same payoff rules work across scenarios and basket sizes.
- **Coupon memory was the hardest part.** The sticking point was when to increment the missed-premium counter, when to use it and when to reset it. Zak worked through that sequence with guidance. The remaining work felt more straightforward once the counter worked.

**Training follow-up, complete.** Zak completed the coupon-memory follow-up in the separate drills project. The 6 December drill handoff records a 25-minute first attempt, followed by corrections and verification of coupon catch-up, autocall and maturity repayments.

**Vectorisation, 28–29 December 2026.** Zak built the [second version](src/trigger_note_v2.py) with guidance. He aligned starting prices by column name, used a row minimum for the worst-of and broadcast maturity dates with grouped `transform`. A grouped `cummax` followed by a grouped shift keeps the autocall row active and excludes later observations. Grouping by scenario and the cumulative number of eligible coupons resets the missed-coupon counter. Zak used `cumcount` and `map` for payment dates. The new comparison test combines an early redemption and a path with two missed coupons, catch-up and a loss at maturity.

**Complexity discussion.** Zak derived the cost of the old redemption-date list searches on a path without early redemption. For $N$ scenarios and $M$ observations per scenario this step takes $O(NM^2)$ versus $O(NM)$ for the Boolean comparison once the maturity dates are available. Both are linear in $N$ at fixed $M$. The measured speedups cover the full functions, including sorting, and do not establish the scaling in $M$.

## Project 7 · Participation Note barrier reconciliation

**Status, 7 December 2026.** Complete as guided synthetic interview practice. The [notebook](notebooks/07_participation_note_barrier_reconciliation.ipynb) applies the [payoff function](src/options_lab/participation_note.py) to five [scenario paths](data/07_participation_note_barrier_reconciliation/scenario_paths.csv) and reports the final close, first American breach date, both repayments and American minus European.

- **Timing and 40-minute checkpoint.** Zak reported about one hour to reach his first correct reconciliation table. At 40 minutes he had sorted and normalised the closes, grouped by scenario and drafted both repayment branches. The code stopped when an American barrier comparison passed a Boolean Series directly to `if`.
- **Implementation.** Zak used a Boolean comparison before applying `any()`, included the final observation in the cutoff and used the minimum filtered date to find the first breach. He corrected the upside calculation to apply participation to the gain. After moving the function to the module, he resolved the notebook import path and moved the return outside the scenario loop.
- **Checks and explanation.** Zak wrote the [pytest check](tests/test_participation_note.py) for a path that touches 70% and finishes at 85%. He used `isna()` to check the missing breach date and asserted that each repayment equals nominal. The assistant added the scenario A hand calculation and the desk explanation comparing A and B at the same final close and C and D at the protection threshold.

**Completion verification, 7 December 2026.** Executed the saved notebook code from the repository root and `notebooks/` in fresh Python processes. All five rows matched independent benchmarks, including breach dates and differences. All ten pytest tests passed.

**Vectorisation, 29 December 2026.** Zak used grouped `any` on strict breach flags, the minimum breach date and the final close. He aligned Series by scenario in a DataFrame before resetting the index. The [second version](src/options_lab/participation_note_v2.py) counts nominal once after recovery, keeps protection at exactly 70% if no earlier breach occurred and reports closes in index points. He corrected the swapped repayment labels. The five case rows matched exactly, including missing breach dates. Another 343 synthetic paths agreed within €0.0000000001. The [tests](tests/test_participation_note.py) include repeated breaches in unordered data and recovery to or above the starting level.

## Project 8 · Index Guarantee Note repayment reconciliation

**Complete, 17 December 2026.** The [Case 4 notebook](notebooks/08_index_guarantee_note_repayment_reconciliation.ipynb) and [payoff function](src/options_lab/index_note.py) reconcile both notes across five [synthetic scenarios](data/08_index_guarantee_note_repayment_reconciliation/scenario_paths.csv). The notebook reports the last scheduled close, normalised Final Value, both repayments and A minus B.

- **Implementation.** Zak converted the fixing-date list to pandas dates and used `.isin()` before averaging, excluding the off-schedule S2 close. He applied Note A's cap and corrected Note B to calculate participation on nominal, then put the payoff function in `src/options_lab/`.
- **Write-up.** The S2 hand check gives a Final Value of 240 points, or 96% of the starting level. Note A repays €960 and Note B repays €900, a difference of €60. The product-control explanation compares the fixing averages for S2 and S3 and identifies the cap as the main driver in S5.
- **10 December verification.** Ran the saved notebook code in fresh Python processes from the repository root and `notebooks/`. All five rows matched independent benchmarks, including Note A at and above the cap. The ten existing pytest tests passed.
- **17 December boundary test.** Zak wrote the [Note A test](tests/test_index_note.py) using Z from Case 5. Changing only the 2028 close from 160 to 175 moves the normalised average from 120% to 125%. Both paths pay €1,300 per note. The test checks each amount independently and then compares the two results.

**Vectorisation, 29 December 2026.** Zak used named aggregations for the mean and last scheduled close, then `clip` for Note A’s cap. He caught overlapping masks in S2 and distinguished Note B’s €900 protected amount from the €1,000 basis for participation. The [second version](src/options_lab/index_note_v2.py) matches the original across all five paths. Both versions use the corrected column name `normalised_final_value`. The expanded tests check the full case and the 90%, 100% and 120% boundaries.

## Project 9 · Three-note stress test

**Complete, 17 December 2026.** The [Case 5 notebook](notebooks/09_three_note_stress_test.ipynb) combines the Trigger Note (T), American Participation Note (P) and capped Index Guarantee Note A (G) from Projects 6–8. The [inputs](data/09_three_note_stress_test/) contain unordered paths, signed positions and a payment schedule. Each result is conditional on one path, with payments discounted to 15 December 2026.

### 16 December · Dated cash flows

- **Zak’s implementation.** He checked scheduled dates and used grouped counts to detect duplicate fixings. He combined the three payoff tables by scenario and payment date, retained maturity payments after an early Trigger Note redemption, applied signed quantities and discounted each cash flow on its payment date.
- **Guided work.** We covered multi-column merges, missing values on dates with no payment, and passing dictionaries into a function before unpacking them with `**`. The assistant aligned the dictionary keys, corrected the premium input, fixed the Trigger Note call by naming `nominal` and supplying `payment_dates`, and consolidated the inputs. The Participation Note now returns `scenario` and the Trigger Note accepts `index_start_dictionary`.
- **Verification.** All 16 non-zero payments across nine scenario–payment date rows matched independent checks of repayments, signs, quantities, discount factors and discounted amounts. Removing a fixing and duplicating a fixing each triggered the expected assertion. The saved code in notebooks 06–09 ran successfully. All ten existing tests passed with `PYTHONPATH=src`.

### 17 December · Portfolio report and checks

1. **Reusable calculation.** [`dated_cashflows`](src/options_lab/dated_cashflows.py) takes the two product choices as explicit keyword arguments. It checks scheduled fixings, sums signed quantities by note and joins on scenario and payment date. A missing payment for one note leaves the other positions intact. This matters when T autocalls in Z and P and G still pay in 2029.
2. **Risk summary.** The notebook groups signed and discounted flows by scenario using `sum(min_count=1)`. It subtracts the discounted BASE total, uses `idxmin()` to identify the worst path and checks with `np.isclose` that its three position changes sum to the book change.
3. **Independent checks.** The X hand calculation reconciles T's €1,400 catch-up payment in 2028 and €10,700 maturity payment in 2029. Discounting gives €1,316 + €9,630 = €10,946. The [G cap test](tests/test_index_note.py) checks the per-note amount before applying the short quantity or discount factor.
4. **Desk explanation.** Zak reported answering the desk questions aloud. The notebook now includes a written recap based on the verified figures. No duration, 50-minute checkpoint or time to first complete summary was recorded.

| Path | Discounted book | Change from BASE | Explanation |
| --- | ---: | ---: | --- |
| BASE | €19,499 | €0 | Both BASE and X average 92, end at 95 and pay €21,580 net before discounting. |
| X | €19,478 | −€21 | Coupon memory defers €700 by one year. The discount factor falls from 0.97 to 0.94. |
| Y | €18,911 | −€588 | The close of 65 breaches P's barrier. P loses €675 and T loses €21, partly offset by €108 on short G. |
| Z | €16,859 | −€2,640 | Short G contributes −€2,052, T's first-date autocall contributes −€588 and P contributes €0. |

**Learning feedback.** Zak asked when to use a plain assertion, `pytest.approx` or a pandas comparison. Selecting one repayment with `.iloc[0]` isolates the quantity under test while allowing the fixing averages to differ. He recognised that a mistakenly lowered cap could still produce two equal repayments. His first independent expectation of €1,375 for the second path used the full 25% gain. After reviewing the failure, he applied the cap and corrected the expected amount to €1,300. The useful habit to carry forward is to predict the level and the behaviour separately.

**Session close.** The assistant added the dated payment display and written recap to the notebook. The portfolio calculations and Zak's assertions are unchanged.

**Completion verification, 17 December 2026.** Ran the saved code in notebooks 05–09 from the repository root on Python 3.14.0. Checked all four book totals, discounted position values and changes from BASE, the 16 payments over nine scenario-date rows and both discounted T payments in X. Missing and duplicate fixings each triggered the expected assertion. All 11 pytest tests passed with `-o pythonpath=src`.

**Integration check, 29 December 2026.** Temporarily substituted all three vectorised functions in memory. All dated cash-flow values matched the original for Note A with either Participation Note variant. The four American book totals above were unchanged. Switching to European protection changed only Y, to €19,586. The saved portfolio module still uses the originals. The comparison allowed numeric dtype differences because the original Trigger Note can return integer principal amounts where v2 uses floats.

## Project 10 · Triple Dutch 15 under the physical and risk-neutral measures

**Interim checkpoint, 26 December 2026.** The [notebook](notebooks/10_triple_dutch_monte_carlo.ipynb) grew out of the structured-products investigation. The aim is to compare principal-loss probabilities under $\mathbb{P}$ and $\mathbb{Q}$ and then value a contingent payment. Both the preliminaries and the project remain unfinished.

- **Written so far.** Zak starts with deterministic exponential growth, introduces multiplicative Brownian noise and uses the scaling of increments in a Taylor expansion to motivate Itô’s lemma. He chooses a logarithmic change of variable to make the diffusion coefficient constant, writes the left-endpoint sum and telescopes the integral of a constant integrand. The draft stops at the expression for the transformed process over a fixed horizon.
- **Worked through in discussion.** Zak connected the logarithmic transformation to changing coordinates in mechanics. We compared the sum of relative price increments with the telescoping log increments and traced the difference to quadratic variation. For the Brownian integrand, Zak recovered the zero expectation of the Itô integral and the right-endpoint expectation of $T$. He identified that the right endpoint contains the same increment being multiplied, linking the difference to information available when choosing a holding.
- **Update by 29 December.** Zak corrected the sign of the log drift, restored the initial log price and exponentiated to obtain the terminal share price. In discussion he distinguished conditional and unconditional expectations for Brownian motion. We also discussed martingales, dividends and total return. The written derivations under each measure are still open. Check time labels and the unclosed inline maths delimiter after `X_t = f(S_t)` when resuming.
- **Still ahead.** Finish the derivation under each measure, predict Adyen’s mean price on 15 February 2027 and check paired paths with a recorded seed. Then tackle the three correlated shares, autocall and knock-in boundaries, Monte Carlo uncertainty, the €300 claim and sensitivity to correlation. Keep the 13 August 2026 starting closes separate from the original February reference prices used for barrier tests.
- **Verification.** Read all ten saved cells and ran the imports in the project environment. The three exercise code cells are empty. No simulation results have been produced or checked.

## Environment, verification and repository history

- **29 December 2026.** All 21 pytest checks passed. Ran the saved code in notebooks 06–09 and the imports in 10. The three vectorised case tables matched the originals. Zak wrote the vectorised calculations, with progressively less guidance. The assistant added notebook comparisons and regression tests, ran the benchmarks and checked Project 9.

- **7 November 2026:** seven tests passed on the desktop using `.venv` and `PYTHONPATH=src`. The initial sandbox launch failed; the authorised run outside the sandbox succeeded. No fresh tests were run on 9 or 10 November.
- **7 November 2026:** Git was available; branch `main` tracked `origin/main`, with no divergence from the locally stored remote reference. No fresh remote fetch was performed. This is historical state, not a current sync check.
- `AGENTS.md` was tracked in commit `53d3cb9` (`Add quant training instructions`); Zak reported pushing it successfully.
- **10 November 2026:** provided terminal commands for Zak to commit and push the notebook and handoff. Completion of that user-run push has not been verified. The assistant has not committed or pushed these updates.
- The laptop's repository and Python environment have not been verified. Virtual environments are machine-specific; verify or recreate the environment rather than copying the desktop `.venv`.

## Keeping this handoff current

Keep each project's aim, status, files, demonstrated progress and open learning points concise. Add dated notes inside the relevant project for meaningful session progress. Update the current focus at the top when changing projects. Distinguish source inspection, saved outputs, fresh execution and user reports; preserve unanswered exercises without solutions.

When switching computers, update this handoff, review the changes, then commit and push when requested. On the other machine, clone once or pull the same branch and check the local environment as needed. Resume with:

> Read AGENTS.md and TRAINING_PROGRESS.md. Resume our quant training from the recorded next step, using hints and leaving the first implementation to me.

The repository transfers tracked files, including this handoff; it does not transfer the original local chat transcript.
