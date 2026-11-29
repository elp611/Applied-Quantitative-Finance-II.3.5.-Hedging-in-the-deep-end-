# Replication with original vs WRDS data

Simulated paths per market: 50,000 (train/valid/test = [0.7, 0.15, 0.15]), horizon 63 days, sigma convention: corrected.

## 1. Estimated JIVR parameters

Full table: `parameters_comparison.csv`; copula: `copula_comparison.csv`; series: `historical_betas.png`.

| name | original | wrds | difference |
|---|---|---|---|
| beta_1 alpha / lambda | 0.0009 | 0.0002 | -0.0007 |
| beta_1 theta_1 | 0.9963 | 0.9962 | -0.0001 |
| beta_1 theta_2 | 0.0037 | 0.0043 | 0.0007 |
| beta_1 theta_3 | 0.0000 | 0.0034 | 0.0034 |
| beta_1 omega | 0.2676 | 0.2670 | -0.0006 |
| beta_1 kappa | 0.8382 | 0.7855 | -0.0528 |
| beta_1 a | 0.1342 | 0.1337 | -0.0005 |
| beta_1 gamma | -0.1118 | -0.3323 | -0.2205 |
| beta_1 beta_NIG | 0.1438 | 0.0146 | -0.1292 |
| beta_1 gamma_NIG | 1.3511 | 1.3133 | -0.0378 |
| beta_2 alpha / lambda | 0.0084 | 0.0078 | -0.0006 |
| beta_2 theta_1 | -0.0139 | -0.0208 | -0.0070 |
| beta_2 theta_2 | 0.8778 | 0.8691 | -0.0087 |
| beta_2 theta_3 | -0.0326 | -0.0248 | 0.0078 |
| beta_2 theta_5 | -0.0478 | -0.0341 | 0.0137 |
| beta_2 nu | 0.0894 | 0.1000 | 0.0106 |
| beta_2 sigma*sqrt(252) | 0.3803 | 0.5423 | 0.1621 |
| beta_2 kappa | 0.9658 | 0.9819 | 0.0162 |
| beta_2 a | 0.0983 | 0.0891 | -0.0091 |
| beta_2 gamma | -1.4829 | -2.0843 | -0.6014 |
| beta_2 beta_NIG | 0.8529 | 0.8809 | 0.0279 |
| beta_2 gamma_NIG | 1.5389 | 1.4099 | -0.1290 |
| beta_3 alpha / lambda | 0.0008 | -0.0008 | -0.0015 |
| beta_3 theta_1 | 0.0000 | 0.0083 | 0.0083 |
| beta_3 theta_2 | 0.0013 | 0.0000 | -0.0013 |
| beta_3 theta_3 | 0.9971 | 0.9986 | 0.0016 |
| beta_3 theta_4 | 0.0000 | -0.0580 | -0.0580 |
| beta_3 theta_5 | 0.0000 | 0.0161 | 0.0161 |
| beta_3 sigma*sqrt(252) | 0.0522 | 0.2436 | 0.1914 |
| beta_3 kappa | 0.9743 | 0.9972 | 0.0230 |
| beta_3 a | 0.0926 | 0.1369 | 0.0443 |
| beta_3 gamma | 0.0968 | 0.1073 | 0.0105 |
| beta_3 beta_NIG | 0.0291 | -0.0589 | -0.0880 |
| beta_3 gamma_NIG | 2.2848 | 1.2568 | -1.0280 |
| beta_4 alpha / lambda | -0.0014 | -0.0012 | 0.0002 |
| beta_4 theta_1 | 0.0028 | 0.0079 | 0.0051 |
| beta_4 theta_3 | 0.0037 | 0.0000 | -0.0037 |
| beta_4 theta_4 | 0.9803 | 0.9397 | -0.0406 |
| beta_4 theta_5 | 0.0000 | 0.0135 | 0.0135 |
| beta_4 sigma*sqrt(252) | 0.0486 | 0.2482 | 0.1996 |
| beta_4 kappa | 0.9454 | 0.9984 | 0.0530 |
| beta_4 a | 0.1022 | 0.1225 | 0.0203 |
| beta_4 gamma | 0.0606 | 0.0344 | -0.0262 |
| beta_4 beta_NIG | -0.1591 | -0.1416 | 0.0174 |
| beta_4 gamma_NIG | 1.4500 | 1.2202 | -0.2298 |
| beta_5 alpha / lambda | 0.0007 | -0.0000 | -0.0007 |
| beta_5 theta_1 | 0.0000 | 0.0070 | 0.0070 |
| beta_5 theta_3 | -0.0042 | -0.0106 | -0.0064 |
| beta_5 theta_4 | 0.0000 | 0.0117 | 0.0117 |
| beta_5 theta_5 | 0.9860 | 0.9549 | -0.0311 |
| beta_5 sigma*sqrt(252) | 0.0515 | 0.1090 | 0.0574 |
| beta_5 kappa | 0.9808 | 0.9844 | 0.0036 |
| beta_5 a | 0.1005 | 0.1353 | 0.0348 |
| beta_5 gamma | -0.1030 | -0.3876 | -0.2846 |
| beta_5 beta_NIG | 0.0927 | 0.2060 | 0.1134 |
| beta_5 gamma_NIG | 1.4285 | 1.2132 | -0.2153 |
| SP500 alpha / lambda | 2.7113 | 2.6023 | -0.1090 |
| SP500 omega | 0.9773 | 1.0270 | 0.0497 |
| SP500 kappa | 0.8890 | 0.8863 | -0.0027 |
| SP500 a | 0.0561 | 0.0549 | -0.0012 |
| SP500 gamma | 2.5078 | 2.5554 | 0.0476 |
| SP500 beta_NIG | -0.6413 | -0.6352 | 0.0061 |
| SP500 gamma_NIG | 2.0397 | 2.0128 | -0.0269 |

## 2. Simulated markets

Figure: `simulated_markets.png`.

|  | original | wrds |
|---|---|---|
| paths | 50000.0000 | 50000.0000 |
| 63d log-return mean | 0.0225 | 0.0217 |
| 63d log-return std | 0.0834 | 0.0829 |
| 63d return 1% quantile | -0.2397 | -0.2456 |
| 63d return 99% quantile | 0.2006 | 0.1909 |
| realized vol (ann.) | 0.1930 | 0.1950 |
| daily return skewness | -0.4285 | -0.2712 |
| daily return excess kurtosis | 18.9309 | 25.9319 |
| paths with a daily move > 15% (%) | 0.3400 | 0.4280 |
| excess kurtosis excl. those paths | 8.1975 | 8.3130 |
| ATM 1m IV at t=0 (mean) | 0.1831 | 0.1745 |
| ATM 1m IV at t=63 (mean) | 0.1831 | 0.1741 |
| ATM 1m IV at t=63 (95% quantile) | 0.2953 | 0.2822 |

## 3. Hedging performance on test paths

`trained_on` = market used to fit the strategy, `tested_on` = market of the test paths. Hedging errors are losses (positive = the hedge lost money).

### HO_C63ATM1_P63ATM1__HI_underlying

|  | trained_on | tested_on | strategy | Avg P&L | Std P&L | CVaR95 | MSE | Avg cost | Rebalancing underlying % |
|---|---|---|---|---|---|---|---|---|---|
| 0 | original | original | Delta (daily) | 0.3632 | 1.8814 | 4.6117 | 3.6715 | 0.2257 | 100.0000 |
| 1 | original | original | Delta no-trade | 0.3633 | 1.8813 | 4.6114 | 3.6714 | 0.2256 | 95.4677 |
| 2 | original | original | Deep RL agent | 0.2319 | 1.5071 | 3.2734 | 2.3250 | 0.2453 | 100.0000 |
| 3 | wrds | wrds | Delta (daily) | 0.3404 | 1.7431 | 4.5242 | 3.1542 | 0.2292 | 99.9998 |
| 4 | wrds | wrds | Delta no-trade | 0.3782 | 1.7460 | 4.4834 | 3.1916 | 0.1946 | 45.2544 |
| 5 | wrds | wrds | Deep RL agent | 0.2262 | 1.5179 | 3.4923 | 2.3553 | 0.2505 | 99.9998 |
| 6 | original | wrds | Delta no-trade | 0.3405 | 1.7430 | 4.5237 | 3.1540 | 0.2291 | 95.4357 |
| 7 | original | wrds | Deep RL agent | 0.2188 | 1.4758 | 3.5175 | 2.2258 | 0.2495 | 100.0000 |
| 8 | wrds | original | Delta no-trade | 0.3987 | 1.8839 | 4.5793 | 3.7083 | 0.1910 | 45.2828 |
| 9 | wrds | original | Deep RL agent | 0.2286 | 1.5810 | 3.4090 | 2.5519 | 0.2447 | 100.0000 |

### HO_C63ATM1_P63ATM1__HI_C84ATM

|  | trained_on | tested_on | strategy | Avg P&L | Std P&L | CVaR95 | MSE | Avg cost | Rebalancing underlying % | Rebalancing option % |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | original | original | Delta-gamma (daily) | -0.9536 | 1.2666 | 3.3550 | 2.5135 | 1.0976 | 99.9998 | 99.0968 |
| 1 | original | original | Delta-gamma no-trade | -0.4760 | 1.3267 | 2.2876 | 1.9867 | 0.6452 | 1.6211 | 1.6211 |
| 2 | original | original | Deep RL agent | -0.0182 | 1.1510 | 1.1670 | 1.3252 | 0.4317 | 57.4460 | 57.4361 |
| 3 | wrds | wrds | Delta-gamma (daily) | -1.2272 | 1.2027 | 3.7086 | 2.9525 | 1.1367 | 99.9998 | 99.0568 |
| 4 | wrds | wrds | Delta-gamma no-trade | -0.7092 | 1.2026 | 2.2754 | 1.9491 | 0.6651 | 1.7318 | 1.7318 |
| 5 | wrds | wrds | Deep RL agent | -0.2080 | 0.9929 | 1.3765 | 1.0292 | 0.4292 | 56.6572 | 56.6454 |
| 6 | original | wrds | Delta-gamma no-trade | -0.7092 | 1.2026 | 2.2754 | 1.9491 | 0.6651 | 1.7318 | 1.7318 |
| 7 | original | wrds | Deep RL agent | -0.2072 | 0.9326 | 1.4319 | 0.9126 | 0.4359 | 58.5114 | 58.5009 |
| 8 | wrds | original | Delta-gamma no-trade | -0.4760 | 1.3267 | 2.2876 | 1.9867 | 0.6452 | 1.6211 | 1.6211 |
| 9 | wrds | original | Deep RL agent | -0.0178 | 1.2595 | 1.1642 | 1.5867 | 0.4251 | 55.7024 | 55.6931 |


Run time: 26.8 minutes.
