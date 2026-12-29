# Options Pricing and Hedging Lab

A learning portfolio of derivative pricing, simulation and risk analysis in Python. The notebooks record reasoning, implementation, checks and ongoing practice for quantitative finance roles. Synthetic interview exercises are practice cases, not claims about an employer's actual assessment.

## Projects

| Project | Notebook | Focus |
| --- | --- | --- |
| 1 | [Payoffs and profit](notebooks/01_payoffs_intro.ipynb) | Vectorised call, put and forward payoffs and plots |
| 2 | [Discrete models and Monte Carlo](notebooks/02_discrete_models.ipynb) | Exact enumeration, simulation and sampling uncertainty |
| 3 | [Binomial replication](notebooks/03_binomial_replication.ipynb) | Replication, backward induction and European call/put pricing |
| 4 | [Option portfolio under a spot shock](notebooks/04_option_portfolio_spot_shock.ipynb) | CSV preparation, duplicate handling, pandas merges and delta-based scenario P&L |
| 5 | [Bond book under a yield curve twist](notebooks/05_bond_book_yield_curve_twist.ipynb) | Zero-curve interpolation, discounted cash-flow pricing and signed scenario P&L |
| 6 | [Trigger Note cash-flow reconciliation](notebooks/06_trigger_note_cash_flow_reconciliation.ipynb) | Worst-of index levels, coupon memory, autocall and principal protection |
| 7 | [Participation Note barrier reconciliation](notebooks/07_participation_note_barrier_reconciliation.ipynb) | European and American barriers, observation cutoffs and upside participation |
| 8 | [Index Guarantee Note repayment reconciliation](notebooks/08_index_guarantee_note_repayment_reconciliation.ipynb) | Scheduled fixing averages, principal protection and capped participation |
| 9 | [Three-note stress test](notebooks/09_three_note_stress_test.ipynb) | Dated cash flows, discounting and position contributions to portfolio stress |
| 10 | [Triple Dutch 15 Monte Carlo](notebooks/10_triple_dutch_monte_carlo.ipynb) | In progress · Itô’s lemma, physical and risk-neutral measures, and path simulation |

Project 4 uses synthetic positions and market data to estimate scenario P&L with fixed deltas and identify positions with missing market coverage. [Positions data](data/04_option_portfolio_spot_shock/positions.csv) · [Market data](data/04_option_portfolio_spot_shock/market.csv)

Project 5 uses synthetic positions, cash flows and zero-curve quotes. The pricing function accepts cash-flow schedules and the quoted curve directly and returns base and shocked prices per bond. The notebook reports a book loss of €32.57, led by B03. Independent price benchmarks and a full zero-shock rerun verified the results. [Project 5 data](data/05_bond_book_yield_curve_twist/)

Project 6 reconciles separate premium and principal payments across three synthetic paths. P1 autocalls on its third observation. P2 repays full principal at maturity, and P3 repays €630 per €1,000 nominal. The notebook includes a worked coupon-memory check, and pytest covers payment at the premium barrier and invariance to closes after autocall. [Scenario data](data/06_trigger_note_cash_flow_reconciliation/scenario_paths.csv) · [Calculation](src/options_lab/trigger_note.py) · [Tests](tests/test_trigger_note.py)

Project 7 reconciles European and American maturity repayments across five synthetic paths. The notebook includes a hand calculation and explains how an earlier breach and a close near the barrier affect repayment. A pytest check covers exact barrier equality. [Scenario data](data/07_participation_note_barrier_reconciliation/scenario_paths.csv) · [Calculation](src/options_lab/participation_note.py) · [Test](tests/test_participation_note.py)

Project 8 compares two Index Guarantee Notes across five paths. Only scheduled closes enter the average. In S2, excluding an extra close gives a Final Value of 96% and repayments of €960 for A and €900 for B. A separate test checks that Note A repays €1,300 per €1,000 nominal at both 120% and 125%. [Scenario data](data/08_index_guarantee_note_repayment_reconciliation/scenario_paths.csv) · [Calculation](src/options_lab/index_note.py) · [Cap test](tests/test_index_note.py)

### Vectorised note calculations

Notebooks 6–8 each run the original loop and a vectorised pandas calculation on the same inputs. The tests check the results against each other and against expected cash amounts. The Trigger Note needs one row per active observation, including the autocall date. The other two notes need one row per scenario.

| Note | Vectorised calculation | Original, 1,500 scenarios | Vectorised, 1,500 scenarios | Speedup |
| --- | --- | ---: | ---: | ---: |
| Trigger | [Grouped cumulative counts for coupon memory and autocall](src/trigger_note_v2.py) | 1,714.36 ms | 35.04 ms | 48.9× |
| Participation | [Grouped breach flags and first breach dates](src/options_lab/participation_note_v2.py) | 543.73 ms | 6.08 ms | 89.4× |
| Index Guarantee | [Scheduled averages, final closes and capped gains](src/options_lab/index_note_v2.py) | 542.24 ms | 6.97 ms | 77.8× |

These are local median runtimes on Python 3.14.0, pandas 3.1.1 and NumPy 2.5.0. Each benchmark replicated the case paths with unique scenario labels, shuffled the rows with seed 42 and verified the outputs before timing the function calls. Input preparation was excluded. The Trigger Note used three timed runs per version and the others used five. The original functions were faster on the small case datasets. The larger runs varied scenario count while keeping each path’s length fixed.

### Project 9 · Three notes, one closing level

The book holds 10 Trigger Notes (T), 15 American Participation Notes (P) and a short position in six Index Guarantee Notes A (G). All four paths end at 95. The table shows signed cash flows discounted to 15 December 2026 in euros. Each row assumes one specified path. No scenario probabilities or market prices enter the calculation.

| Scenario | T | P | G | Book | Change from BASE |
| --- | ---: | ---: | ---: | ---: | ---: |
| BASE | 10,967 | 13,500 | −4,968 | 19,499 | 0 |
| X | 10,946 | 13,500 | −4,968 | 19,478 | −21 |
| Y | 10,946 | 12,825 | −4,860 | 18,911 | −588 |
| Z | 10,379 | 13,500 | −7,020 | 16,859 | −2,640 |

BASE and X have the same average close and the same €21,580 undiscounted total. Coupon memory delays €700 by one year in X, reducing its discounted value by €21. **Z produces the largest fall of €2,640.** The higher repayment on short G costs €2,052, early redemption of T costs €588 and P is unchanged.

[Paths, positions and payment schedule](data/09_three_note_stress_test/) · [Dated cash flows](src/options_lab/dated_cashflows.py) · [Independent cap check](tests/test_index_note.py)

## Repository guide

Most reusable calculations live in `src/options_lab/`. Notebook 6 imports the vectorised Trigger Note directly from `src/trigger_note_v2.py`. Project 9 still imports the original note functions. Automated checks live in `tests/`, and the training handoff records project status and open learning tasks. [Bond pricing module](src/options_lab/bonds.py) · [Training handoff](TRAINING_PROGRESS.md)

## Set up and run

The automated tests have run on Python 3.13 and 3.14. Create a local virtual environment on each computer.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Open a notebook in VS Code with the Python and Jupyter extensions, select this repository's `.venv` as its kernel, and run all cells from a fresh kernel. Notebook paths support starting in the repository root or `notebooks/` directory. The case-study datasets are included in `data/`.

Run the automated tests from the repository root. The `pythonpath` option lets pytest import the local package under `src/`.

```powershell
.\.venv\Scripts\python.exe -m pytest -q -o pythonpath=src
```

## Further learning

Possible extensions include fixed-maturity trees, convergence analysis, American exercise, Black–Scholes pricing and hedging.
