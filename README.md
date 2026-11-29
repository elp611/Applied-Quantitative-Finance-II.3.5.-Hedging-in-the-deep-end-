# Deep hedging with options on the implied volatility surface: replication and extension

AQM course project. **Group members:** Lorenzo Pagliani, Paula Ramio

We replicate the deep hedging framework of **François, Gauthier, Godin & Pérez-Mendoza (2025),
"Deep Hedging with Options Using the Implied Volatility Surface"**. The market simulator presentin it is the JIVR
model of **François, Galarneau-Vincent, Gauthier & Godin (2023)**, which in turn builds on the IV
surface model of **François et al. (2022)**. We then extend the study with newer data, for that, we needed to walk back and look at how the time series coefficients for the JIVR model were estimated in the aforementioned precedent papers. The authors publish no code for this step (daily surface fits and JIVR estimation), so we implemented it ourselves from the papers' descriptions (`src/data/wrds_download.py`, `src/features/jivr_estimation.py`). The rest of our code
is a reimplementation of the authors' public repository
[cpmendoza/deep-hedging_with_options](https://github.com/cpmendoza/deep-hedging_with_options)
(TensorFlow), rewritten in PyTorch. That repository starts from the already estimated parameters and covers the simulation, pricing, hedging strategies and training. For clarity and reproducibility, we keep the same overall structure for the code.

Thus, reiterating, what we add on top of the original work is:

1. **New data (1996 → 2025).** We rebuilt the model inputs from WRDS OptionMetrics. This covers
   the S&P 500 excess returns and the daily IV-surface coefficients, and we followed the papers'
   data filters closely. We then restimated the JIVR model by maximum likelihood.
2. **Old vs new comparison.** The whole pipeline runs on both the original inputs (1996-2020) and
   our WRDS inputs (1996-2025). By doing so, we can compare the estimated model, the simulated markets and the
   hedging performance, including strategies trained on one market and tested on the other.
3. **Direct replication on the paper's periods.** We re-estimate JIVR on 1996-2020 only (`wrds_2020`) and
   backtest on SPX straddles from January 2021 to October 2023, the window of the reference study, next to
   the published model (`original`) on the same contracts.
4. **A second market (SMI).** We repeat the whole study on the Swiss Market Index (September 2010 → 2026),
   with a model estimated to December 2022 and a backtest on 822 SMI straddles from 2023.

## What is in this repository

We include everything needed to check the results without retraining:

- the code, the configs and the notebook;
- the model inputs of every data version in `data/raw/` (parameters, copulas and the daily series of
  returns, betas and conditional variances);
- all result tables, hedging errors and figures in `data/results/`;
- the trained strategies in `models/`, so that the evaluations and backtests can be rerun directly.

Some files are not included, because they are large or because they are raw licensed data:

- the simulated paths (`data/processed/`, about 4 GB): `python pipeline/run_simulation.py` regenerates them;
- the WRDS/OptionMetrics quote caches and backtest contracts (`data/interim/`): rebuilding them needs a WRDS
  account (`--user <your WRDS username>`, or set `PGUSER`);
- the SMI option file `data/raw/smi/smi.parquet` (300 MB), which is needed only to rebuild the SMI inputs
  and the SMI backtest contracts.

## Project structure 

```
deep_hedging_replication/
├── cfgs/                          configuration files
│   ├── config_simulation.yml      market simulation (data version, number of paths, r, q, costs)
│   ├── config_agent.yml           hedging problem 1 + deep agent hyperparameters (MSE)
│   ├── config_delta_gamma.yml     hedging problem 2 + delta-gamma benchmark (CVaR 95%)
│   └── config_comparison.yml      what run_comparison.py runs
├── data/
│   ├── raw/original/              inputs shipped with the original repository (1996-2020)
│   ├── raw/wrds/                  our WRDS reestimation (1996-2025)
│   ├── raw/wrds_2020/             reestimation on 1996-2020 only, same sample as the reference study
│   ├── raw/wrds_2022/             reestimation on 1996-2022 only (6,794 obs), used by the backtest
│   ├── raw/wrds_sp*/              stronger prior surface fit + re estimation (sensitivity analysis)
│   ├── raw/smi/                   SMI inputs (daily betas, excess returns)
│   ├── raw/smi_jivr*/             JIVR on the SMI: 2010-2026 (smi_jivr) and 2010-2022 (smi_jivr_2022)
│   ├── raw/smi_rates/             daily CHF rate futures, used as the SMI discount curve
│   ├── interim/                   WRDS option quote cache (created by the download script)
│   ├── processed/<version>/       simulated JIVR paths
│   └── results/                   metrics, hedging errors, comparison report
├── models/<version>/<problem>/    trained strategies (PyTorch state dicts)
├── notebooks/
│   └── replication_walkthrough.ipynb
├── pipeline/
│   ├── run_simulation.py          step 1: simulate the JIVR market
│   ├── run_deep_hedging.py        step 2a: deep agent + benchmarks
│   ├── run_delta_gamma.py         step 2b: delta-gamma no-trade benchmark
│   ├── run_comparison.py          everything, for both data versions
│   ├── run_diagnostics.py         extra diagnostics and bootstrap intervals used in the report
│   ├── run_backtest.py            historical backtest from 2023 (model estimated through 2022)
│   ├── run_ablation.py            agent without IV inputs, learned thresholds, threshold grid
│   ├── run_strong_prior.py        stronger prior in the daily surface fit (separate data versions)
│   ├── run_seeds.py               seed repetitions of the full and no-IV agents
│   ├── run_2020.py                direct replication: model on 1996-2020, backtest 2021-2023
│   ├── run_seeds_2020.py          seed repetitions for the 2021-2023 backtest
│   ├── run_smi.py                 the whole study on the SMI (build, estimate, train, backtest)
│   ├── run_seeds_smi.py           seed repetitions for the SMI
│   ├── dropout_holdings.py        holdings and turnover of the policies trained with active dropout
│   └── proposed_figures.py        extra report figures from saved policies (data/results/figures_proposed/)
└── src/
    ├── utils.py                   paths, configs, strikes, risk measures
    ├── data/
    │   ├── wrds_download.py       WRDS/OptionMetrics download + daily IV-surface fit
    │   ├── load_inputs.py         loads one data version (parameters, series, copula)
    │   ├── backtest_builder.py    historical straddles from 2023 in the training format
    │   ├── surface_prior_variant.py  daily surface fit with a stronger prior (sensitivity)
    │   ├── smi_build.py           SMI daily surface fits and excess returns
    │   ├── smi_backtest.py        historical SMI straddles from 2023 in the training format
    │   └── dataset_builder.py     state features, cash flows, delta-gamma positions
    ├── features/
    │   ├── jivr_estimation.py     maximum likelihood estimation of the JIVR model
    │   ├── nig_simulation.py      NIG innovations with a Gaussian copula
    │   ├── jivr_simulation.py     JIVR market simulator
    │   └── market_simulator.py    IV surface, Black-Scholes prices and Greeks of the options
    ├── models/
    │   ├── hedging_engine.py      self financing portfolio with transaction costs, no-trade region
    │   ├── deep_agent.py          deep RL agent (RNN-FNN)
    │   ├── delta_gamma.py         delta gamma hedge with a no-trade threshold (grid-selected or fixed at 2.7)
    │   ├── training.py            training loop, evaluation, performance statistics
    │   └── experiment.py          one data version x one hedging problem
    └── visualization/
        └── evaluation.py          comparison tables and figures
```

## How to run

```bash
pip install -r requirements.txt
#(times estimated by Claude)
# everything (both data versions, both hedging problems, comparison report)
python pipeline/run_comparison.py            # about 40 min on a laptop CPU with the default configs
python pipeline/run_comparison.py --quick    # 1-minute check that the pipeline works
python pipeline/run_diagnostics.py           # fit quality, log scores, residual checks, bootstrap intervals
                                             # (--cache <folder> to point at the WRDS quote cache)

# historical out-of-sample backtest (SPX straddles opened from January 2023)
python -m src.features.jivr_estimation --end-date 2022-12-31 --out data/raw/wrds_2022   # model on 1996-2022 only
python pipeline/run_backtest.py              # train on wrds_2022, backtest 2023-2025 (~26 min, needs WRDS)

# surface ablation: deep agent without the IV-surface state (beta_1..5, h_1..h_5), as in the paper's
# "RL (no IV)" benchmark; ~11 min per run, one run per simulator and problem
python pipeline/run_ablation.py --version wrds_2022 --setup straddle_with_call84
python pipeline/run_ablation.py --collect    # merge results + learned no trade thresholds
python pipeline/run_ablation.py --grid       # delta gamma CVaR on a grid of fixed thresholds
python pipeline/run_backtest.py              # re run: now also evaluates the ablated agents

# backtest variants closer to the paper: 0.5% option cost and/or strikes within +-10% (3,020 straddles)
python pipeline/run_backtest.py --tc-options 0.5 --versions wrds_2022 --train-only   # retrain at 0.5% (~20 min)
python pipeline/run_backtest.py --tc-options 0.5 --versions original --train-only
python pipeline/run_backtest.py --tc-options 0.5                  # ATM, 0.5%
python pipeline/run_backtest.py --strikes range --tc-options 2    # +-10%, 2% (downloads the contracts once, needs WRDS)
python pipeline/run_backtest.py --strikes range --tc-options 0.5  # +-10%, 0.5%
python pipeline/run_ablation.py --grid --tc-options 0.5           # delta gamma threshold grid at 0.5%

# sensitivity: stronger prior in the daily surface fit (baseline files untouched; new versions
# wrds_sp = 1996-2025 and wrds_sp_2022 = 1996-2022; uses the quote cache, no WRDS access)
python pipeline/run_strong_prior.py fit                          # calibration grid, betas, JIVR estimation
python pipeline/run_strong_prior.py train --version wrds_sp      # ~20 min each, can run in parallel
python pipeline/run_strong_prior.py train --version wrds_sp_2022
python pipeline/run_strong_prior.py train --version wrds_sp_2022 --tc-options 0.5 --setups straddle_with_call84
python pipeline/run_strong_prior.py simulated                    # test paths + surface ablation
python pipeline/run_strong_prior.py backtest                     # ATM, 2%
python pipeline/run_strong_prior.py backtest --strikes range --tc-options 0.5
python pipeline/run_strong_prior.py collect                      # data/results/strong_prior/summary.md

# seed repetitions: full and no-IV agents with seeds 1-4 on wrds_2022 and wrds_sp_2022
python pipeline/run_seeds.py train --version wrds_2022 --setup straddle_with_call84 --tc-options 0.5   # one job per version/problem
python pipeline/run_seeds.py evaluate      # test paths + backtests, data/results/seeds/summary.md
python pipeline/run_seeds.py benchmarks    # best benchmark of each evaluation set
# same with standardized agent inputs (DeepHedgingAgent(standardize=True)), results in data/results/seeds_std/
python pipeline/run_seeds.py train --standardize --version wrds_2022 --setup straddle_underlying_only --seeds 0 1 2 3 4
python pipeline/run_seeds.py evaluate --standardize --versions wrds_2022 --seeds 0 1 2 3 4
python pipeline/dropout_holdings.py        # holdings of the active-dropout policies -> data/results/seeds_drop/

# direct replication on the reference periods: model on 1996-2020, backtest 2021-01 -> 2023-10
python -m src.features.jivr_estimation --end-date 2020-12-31 --out data/raw/wrds_2020
python pipeline/run_2020.py download                              # backtest contracts (needs WRDS)
python pipeline/run_2020.py train
python pipeline/run_2020.py backtest                              # also --strikes range --tc-options 0.5
python pipeline/run_seeds_2020.py train --version wrds_2020       # and --version original
python pipeline/run_seeds_2020.py evaluate                        # data/results/seeds_2020/

# second market: the SMI (stages one by one, see the docstring of run_smi.py)
python pipeline/run_smi.py build                                  # daily SMI betas + excess returns
python pipeline/run_smi.py estimate                               # JIVR on 2010-2026 and 2010-2022
python pipeline/run_smi.py train --version smi_jivr
python pipeline/run_smi.py train --version smi_jivr_2022
python pipeline/run_smi.py simulated                              # test paths + surface ablation
python pipeline/run_smi.py backtest                               # 2023-2026 SMI straddles
python pipeline/run_smi.py collect                                # data/results/smi/summary.md
python pipeline/run_seeds_smi.py train --version smi_jivr_2022 --setup straddle_with_call84
python pipeline/run_seeds_smi.py evaluate                         # data/results/smi_seeds/

# extra report figures from the saved policies (nothing is retrained)
python pipeline/proposed_figures.py                               # data/results/figures_proposed/

# or step by step, for the data version set in cfgs/config_simulation.yml
python pipeline/run_simulation.py
python pipeline/run_deep_hedging.py
python pipeline/run_delta_gamma.py
```

The comparison report is written to `data/results/comparison/summary.md` (tables) together with
the CSV files and figures. The ablation results and the learned thresholds are in
`data/results/ablation/` (`summary.md`, `ablation_performance.csv`, `ablation_bootstrap.csv`,
`thresholds.csv`, `delta_gamma_threshold_grid.csv`).

Main ablation findings:

- **Backtest, stock only.** Without the IV inputs, MSE rises from 0.90 to 1.13 (significant for 21-,
  63- and 126-day blocks), and the agent is no longer significantly better than delta hedging.
- **Backtest, stock + call.** The no IV agent does slightly better on CVaR (1.12 vs 1.20, not significant).
- **Learned thresholds.** At a 2% option cost they match Figure 13 of the paper: about 0.02 for
  the deep agents and about 2.7 for delta-gamma. The delta-gamma threshold is kept fixed at the
  reference value 2.7; the validation grid (optimum about 3.3, just below a cliff) is reported only
  as a diagnostic. At 0.5% the grid optimum stays near 2.7-3.3, whereas the paper shows about 2.0.
- **Backtest variants** (`data/results/backtest_<strikes>_tcO<cost>/`). In the setting closest to
  the paper (strikes within ±10%, 0.5% option cost), the deep agent cuts CVaR by 45% versus the
  best benchmark. The no IV agent is then slightly better (0.780 vs 0.841), the opposite of the
  paper; by strike, the full agent is better only for the 95% straddles. Seed repetitions show
  these single-seed differences are within training noise.
- **Stronger prior** (`data/results/strong_prior/`). Dividing the prior variances of the daily
  fit by 10 and adding a prior on beta_4 reproduces the published beta series (daily changes
  correlate 0.88-0.93 with the published ones, against 0.64-0.75) and brings the simulator close to
  the published one, at a fit cost of 0.03 vol points. The deep agent's advantage is unchanged; at
  ±10% / 0.5% the agent without IV inputs is slightly better (0.822 vs 0.863), and the ablation
  results change sign between simulators, so their single-seed differences are within training noise.
- **Five seeds** (`data/results/seeds/`). The deep agent beats the best benchmark in all 70 seed runs
  (the agent without IV inputs in 67). Without IV inputs the stock-only agent is worse in all 20 backtest
  runs. In the stock + call problem the IV effect is never significant averaged over seeds; its sign
  changes across seeds on the baseline simulator, and on the stronger-prior simulator the agent without
  IV inputs is better in most seeds.
- **Active dropout** (`data/results/seeds_drop/`, `pipeline/dropout_holdings.py`). With dropout active in
  training, the stock + call agents largely drop the hedge call (mean |holding| 1.70 -> 0.39) and lose to
  delta-gamma in every 2% backtest seed; the stock-only agents are barely affected.
- **Standardized inputs** (`data/results/seeds_std/`). They do not make stock + call training more
  stable and generalize worse: stock-only MSE over the ±10% strikes is 3.06, worse than delta hedging (1.70).
- **Direct replication, 2021-2023** (`data/results/backtest_2021_2023*/`). On the reference study's backtest
  window (649 ATM straddles), the stock + call agent cuts CVaR versus delta-gamma no-trade by 43% when
  trained on our 1996-2020 estimates (1.13 vs 1.99) and by 48% on the published ones (1.04).
- **SMI** (`data/results/smi/`, `data/results/smi_seeds/`). In the 2023-2026 SMI backtest the stock + call
  agent cuts CVaR by 36% versus delta-gamma no-trade and by 52% versus the daily delta-gamma hedge; the
  stock-only agent cuts MSE by 12%, not significantly.
- **Tracking breaches** (column `Tracking-error breach %`). We only monitor them, they are not in the loss.
  On the simulated paths about 1-2% of the stock-only hedges breach and at most 0.2% of the stock + call
  ones. In the SPX backtests no straddle breaches at all, whereas in the SMI backtest 4-7% of the stock-only
  hedges and 1.3-2.1% of the stock + call hedges do.

To rebuild the WRDS data from scratch (WRDS account with OptionMetrics IvyDB US; credentials read
from `pgpass`):

```bash
python -m src.data.wrds_download --user <wrds_user>    # ~40 min, 18M option quotes
python -m src.features.jivr_estimation                 # ~5 min, writes data/raw/wrds/
python -m src.features.jivr_estimation --validate-original   # sanity check on the original data
```

## Data

| | `original` | `wrds` |
|---|---|---|
| Sample | 1996-01-05 → 2020-12-31 (6,291 days) | 1996-01-05 → 2025-08-29 (7,461 days) |
| Source | files shipped with the original repository | OptionMetrics via WRDS |
| Parameters | `Parameters_2.csv` (Table 5 of the JIVR paper) | our ML estimation |
| Copula | Table 6 of the JIVR paper | our estimation |

The other versions use the same file layout: `wrds_2020` and `wrds_2022` are our estimation on
1996-2020 and 1996-2022 only, `wrds_sp*` the stronger-prior variants, and `smi_jivr` / `smi_jivr_2022`
the SMI model on 2010-2026 and 2010-2022 (inputs built by `src/data/smi_build.py`).

How the WRDS series were built (`src/data/wrds_download.py`):

- **Options.** We use SPX options with standard monthly expiries only, which reproduces the
  paper's sample size (3,818,361 vs 3,814,217 quotes over 1996-2020). We keep OTM options only,
  with ≥ 6 trading days to maturity, mid ≥ $3/8, bid > 0, spread ≤ 175% of mid and maturity
  ≤ 5 years, and we drop 2006-10-09.
- **Implied volatilities.** IVs come from inverting Black's formula on the mid quote, using the
  OptionMetrics forward and zero-coupon curve.
- **Daily surface fit.** Each day's surface is fitted with the Bayesian regression of Appendix B of
  François et al. (2022). We changed one thing there: the paper prints the slope prior as
  (ATM₁y − ATM₁m)/e^{−√(4/12)}, and we use the opposite sign. With the printed sign, β₂ comes out
  negatively correlated (−0.98) with the published series.
- **Returns.** Excess returns are log(S_{t+1}/S_t) − r_t/252 + q_t/252, with r and q from
  OptionMetrics.

How the estimation works (`src/features/jivr_estimation.py`):

- The model is estimated in two steps, following the JIVR paper. First, NIG maximum likelihood is
  run for each series, with the AR matrix selected by BIC backward selection. Second, a Gaussian
  copula is fitted on the residuals.
- On the original data the estimator reproduces Table 6 (copula) at two decimals. It reproduces `Parameters_2.csv` to 3–4 decimals for the AR terms and within 0.02–0.03 for the other parameters, except in the maturity-slope equation, whose likelihood is flat.

Over 1996-2020 our betas correlate with the original series at 0.998 / 0.994 / 0.98 / 0.956 /
0.954. β₃ and β₄ are noisier from day to day than in the original series. As a result their
estimated dynamics differ (larger σ, κ close to 1, innovation correlation 0.78 instead of 0.28).
This also happens when we restrict our data to 1996-2020, so it comes from how the surface is
fitted, not from the extra years.

## What we kept and what we changed compared to the original code

Kept:

- the JIVR equations, the initial states taken from every historical day, and the path-cleaning
  rule;
- the option pricing (IV surface + Black-Scholes) and the state features;
- the RNN-FNN architecture with LSTM cells evaluated one step at a time;
- the smooth no-trade region with a learned threshold for the deep agents and its sharpening at inference;
- the transaction costs, the CVaR/MSE/SMSE losses and the best-validation-epoch model selection;
- the tracking-error indicator, which has no gradient in the original code: we set its weight to 0 and
  report the breach frequency only as a diagnostic.

Our implementation checks against the original code:

- the initial NIG innovations are identical;
- hedged-portfolio values, cash flows and hedging-option prices agree to 4×10⁻⁶.

Changed (on purpose):

| Change | Why |
|---|---|
| PyTorch instead of TensorFlow 1 | TF 1-style graphs no longer run on current Python versions |
| **Long-run variance of β₂–β₅ in the simulator = σ²** (original code: σ²/252) | The variances h are annualized in the estimation. Filtering the original series with σ² reproduces the published h series exactly; with σ²/252 the simulated variances collapse. Set `sigma_convention: "original"` to use the original behaviour |
| BS gamma uses e^{−qτ} (original: e^{−q√τ}) | typo in the original formula; delta-gamma positions change by ~0.05% |
| Dropout off by default (`apply_dropout`) | the original TF1 graph never activates Keras' training mode, so its dropout layers are, as far as we can tell, inactive. With dropout on, the agent learns much more slowly (this was found thanks to the help of Claude) |
| LSTM cell with zero state written out explicitly | mathematically identical to `nn.LSTMCell` applied to one step from a zero state, ~1.5× faster on CPU |
| Simulation vectorized over all starting days | instead of a loop over 6,289 days; same equations |
| NIG quantiles from a tabulated cdf | scipy's `ppf` for the NIG is very slow; checked to 5 decimals |
| 50,000 paths, 20 epochs, train/valid/test = 70/15/15 | the paper uses 500,000 paths and 50 epochs (laptop budget); separate test set instead of reporting on the validation set |
| Optional `feature_idx` in the agent | used for the surface ablation (agent without IV information); the saved full agents are unaffected |
| Best epoch selected on the validation loss of the sharpened (inference) rule | it is the rule used at test time; the original selects on the smooth training rule. The smooth loss is still logged |
| Benchmark thresholds: delta hedge on a validation grid, delta-gamma fixed at the reference 2.7 | with sharpness 1,000 the threshold gradient vanishes, so a learned benchmark threshold barely moves from its start |
| Only "static" hedging instruments | the original code also has rolling ("dynamic") hedging options, which we did not port |

## References

- François, P., Galarneau-Vincent, R., Gauthier, G., & Godin, F. (2022). Venturing into uncharted
  territory: An extensible implied volatility surface model. *Journal of Futures Markets*, 42(10).
- François, P., Galarneau-Vincent, R., Gauthier, G., & Godin, F. (2023). Joint dynamics for the
  underlying asset and its implied volatility surface: A new methodology for option risk
  management. SSRN.
- François, P., Gauthier, G., Godin, F., & Pérez-Mendoza, C. O. (2025). Deep hedging with options
  using the implied volatility surface. arXiv:2504.06208.
- Original code: https://github.com/cpmendoza/deep-hedging_with_options
