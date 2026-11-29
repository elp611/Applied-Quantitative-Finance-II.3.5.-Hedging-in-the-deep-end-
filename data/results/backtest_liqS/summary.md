# Historical backtest, SPX straddles from 2023

Inceptions 2023-01-03 to 2025-05-30, horizon 63 trading days, observed index and option mid-quotes. Strikes: atm; option cost 2%; maturity clock trading; contract selection ex_post; stock liquidated at a cost: True.

## Sample and stale quotes

                          problem simulator  straddles  missing straddle quotes  missing call quotes  stale straddle quote-days %  stale call quote-days %
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022        604                        0                    0                          0.0                      0.0
HO_C63ATM1_P63ATM1__HI_underlying  original        604                        0                    0                          0.0                      0.0
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022        604                        0                    0                          0.0                      0.0
    HO_C63ATM1_P63ATM1__HI_C84ATM  original        604                        0                    0                          0.0                      0.0


## HO_C63ATM1_P63ATM1__HI_underlying

simulator              strategy  straddles  Avg P&L  Std P&L    MSE  CVaR95  Avg cost  Rebalancing underlying %  Mean loss / P0  CVaR95 / P0
wrds_2022         Delta (daily)        604  -0.0527   1.2543 1.5761  2.8787    0.2558                  100.0000          0.0277       0.4770
wrds_2022        Delta no-trade        604  -0.0331   1.2451 1.5514  2.7929    0.2407                   60.6948          0.0249       0.4810
wrds_2022         Deep RL agent        604  -0.2862   0.9191 0.9267  2.2694    0.2692                  100.0000          0.0614       0.4776
wrds_2022 Deep RL agent (no IV)        604  -0.4004   0.9984 1.1571  2.5561    0.2742                   99.9947          0.0795       0.5312
 original         Delta (daily)        604  -0.0527   1.2543 1.5761  2.8787    0.2558                  100.0000          0.0277       0.4770
 original        Delta no-trade        604  -0.0526   1.2544 1.5763  2.8792    0.2557                   96.6220          0.0277       0.4770
 original         Deep RL agent        604  -0.3344   0.9763 1.0650  2.4644    0.2750                   99.9973          0.0695       0.5188
 original Deep RL agent (no IV)        604  -0.3139   1.0504 1.2018  2.5554    0.2796                  100.0000          0.0675       0.5196


## HO_C63ATM1_P63ATM1__HI_C84ATM

simulator              strategy  straddles  Avg P&L  Std P&L    MSE  CVaR95  Avg cost  Rebalancing underlying %  Mean loss / P0  CVaR95 / P0
wrds_2022   Delta-gamma (daily)        604  -1.0804   0.5995 1.5267  2.6053    0.9282                  100.0000          0.1805       0.4769
wrds_2022  Delta-gamma no-trade        604  -0.7832   0.4656 0.8301  1.6938    0.5976                    0.7370          0.1283       0.2975
wrds_2022         Deep RL agent        604  -0.4401   0.3717 0.3319  1.2453    0.4768                   55.5651          0.0771       0.2441
wrds_2022 Deep RL agent (no IV)        604  -0.4575   0.3694 0.3458  1.1624    0.4942                   60.0005          0.0793       0.2269
 original   Delta-gamma (daily)        604  -1.0804   0.5995 1.5267  2.6053    0.9282                  100.0000          0.1805       0.4769
 original  Delta-gamma no-trade        604  -0.7832   0.4656 0.8301  1.6938    0.5976                    0.7370          0.1283       0.2975
 original         Deep RL agent        604  -0.4170   0.3398 0.2893  1.1065    0.4855                   57.1459          0.0732       0.2174
 original Deep RL agent (no IV)        604  -0.3981   0.3969 0.3160  1.2695    0.4728                   33.6333          0.0699       0.2458


## Block-bootstrap intervals (paired, blocks of 21, 63, 126 inception days)

                          problem simulator              strategy criterion  block  value  CI low  CI high                   vs  diff CI low  diff CI high
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Delta (daily)       MSE     21 1.5761  0.9645   2.3068       Delta no-trade      -0.0525        0.1185
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Delta (daily)       MSE     63 1.5761  0.6961   2.5688       Delta no-trade      -0.0719        0.1530
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Delta (daily)       MSE    126 1.5761  0.6650   2.6067       Delta no-trade      -0.0647        0.1603
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022        Delta no-trade       MSE     21 1.5514  0.9580   2.2513       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022        Delta no-trade       MSE     63 1.5514  0.7088   2.4824       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022        Delta no-trade       MSE    126 1.5514  0.6905   2.4861       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent       MSE     21 0.9267  0.5628   1.4053       Delta no-trade      -1.2059       -0.1409
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent       MSE     63 0.9267  0.5184   1.5467       Delta no-trade      -1.4974        0.1060
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent       MSE    126 0.9267  0.5620   1.4738       Delta no-trade      -1.5786        0.2240
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE     21 1.1571  0.6875   1.7462       Delta no-trade      -0.9367        0.1191
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE     63 1.1571  0.6325   1.9120       Delta no-trade      -1.2338        0.3609
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE    126 1.1571  0.6694   1.8116       Delta no-trade      -1.3896        0.5359
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent       MSE     21 0.9267  0.5628   1.4053        Delta (daily)      -1.3003       -0.1245
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent       MSE     63 0.9267  0.5184   1.5467        Delta (daily)      -1.6167        0.1366
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent       MSE    126 0.9267  0.5620   1.4738        Delta (daily)      -1.6842        0.2645
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE     21 1.1571  0.6875   1.7462        Delta (daily)      -1.0140        0.1334
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE     63 1.1571  0.6325   1.9120        Delta (daily)      -1.3353        0.3962
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE    126 1.1571  0.6694   1.8116        Delta (daily)      -1.4864        0.5791
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE     21 1.1571  0.6875   1.7462        Deep RL agent       0.0943        0.3944
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE     63 1.1571  0.6325   1.9120        Deep RL agent       0.0664        0.4137
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE    126 1.1571  0.6694   1.8116        Deep RL agent       0.0595        0.3803
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)       MSE     21 1.5761  0.9645   2.3068       Delta no-trade      -0.0005        0.0002
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)       MSE     63 1.5761  0.6961   2.5688       Delta no-trade      -0.0005        0.0001
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)       MSE    126 1.5761  0.6650   2.6067       Delta no-trade      -0.0006        0.0002
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade       MSE     21 1.5763  0.9645   2.3071       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade       MSE     63 1.5763  0.6961   2.5693       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade       MSE    126 1.5763  0.6648   2.6071       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE     21 1.0650  0.6188   1.6287       Delta no-trade      -1.1610        0.0570
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE     63 1.0650  0.5699   1.8310       Delta no-trade      -1.4957        0.3030
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE    126 1.0650  0.6109   1.7325       Delta no-trade      -1.6140        0.4724
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     21 1.2018  0.7190   1.8036       Delta no-trade      -0.8724        0.0906
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     63 1.2018  0.6554   1.9424       Delta no-trade      -1.1078        0.2741
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE    126 1.2018  0.6810   1.7895       Delta no-trade      -1.2379        0.4154
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE     21 1.0650  0.6188   1.6287        Delta (daily)      -1.1606        0.0570
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE     63 1.0650  0.5699   1.8310        Delta (daily)      -1.4953        0.3030
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE    126 1.0650  0.6109   1.7325        Delta (daily)      -1.6135        0.4723
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     21 1.2018  0.7190   1.8036        Delta (daily)      -0.8722        0.0904
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     63 1.2018  0.6554   1.9424        Delta (daily)      -1.1073        0.2741
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE    126 1.2018  0.6810   1.7895        Delta (daily)      -1.2374        0.4153
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     21 1.2018  0.7190   1.8036        Deep RL agent      -0.0100        0.3338
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     63 1.2018  0.6554   1.9424        Deep RL agent      -0.0587        0.4147
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE    126 1.2018  0.6810   1.7895        Deep RL agent      -0.0721        0.4391
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)    CVaR95     21 2.6053  2.1850   2.9617 Delta-gamma no-trade       0.5503        1.1990
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)    CVaR95     63 2.6053  2.2105   2.9392 Delta-gamma no-trade       0.5843        1.1903
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)    CVaR95    126 2.6053  2.2651   2.9055 Delta-gamma no-trade       0.6660        1.1354
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade    CVaR95     21 1.6938  1.5406   1.8519 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade    CVaR95     63 1.6938  1.5120   1.8608 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade    CVaR95    126 1.6938  1.4311   1.8762 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95     21 1.2453  0.9087   1.4804 Delta-gamma no-trade      -0.8279       -0.1741
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95     63 1.2453  0.8793   1.4784 Delta-gamma no-trade      -0.8428       -0.1423
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95    126 1.2453  0.9142   1.4767 Delta-gamma no-trade      -0.8737       -0.0755
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     21 1.1624  0.8918   1.3286 Delta-gamma no-trade      -0.8616       -0.3113
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     63 1.1624  0.8601   1.3213 Delta-gamma no-trade      -0.9029       -0.2719
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95    126 1.1624  0.8467   1.3090 Delta-gamma no-trade      -0.9884       -0.1777
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95     21 1.2453  0.9087   1.4804  Delta-gamma (daily)      -1.8707       -0.8549
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95     63 1.2453  0.8793   1.4784  Delta-gamma (daily)      -1.8697       -0.8857
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95    126 1.2453  0.9142   1.4767  Delta-gamma (daily)      -1.8832       -0.9107
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     21 1.1624  0.8918   1.3286  Delta-gamma (daily)      -1.9111       -0.9806
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     63 1.1624  0.8601   1.3213  Delta-gamma (daily)      -1.9275       -0.9877
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95    126 1.1624  0.8467   1.3090  Delta-gamma (daily)      -1.9788       -1.0366
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     21 1.1624  0.8918   1.3286        Deep RL agent      -0.1696        0.0258
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     63 1.1624  0.8601   1.3213        Deep RL agent      -0.1718        0.0333
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95    126 1.1624  0.8467   1.3090        Deep RL agent      -0.1709        0.0265
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)    CVaR95     21 2.6053  2.1850   2.9617 Delta-gamma no-trade       0.5503        1.1990
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)    CVaR95     63 2.6053  2.2105   2.9392 Delta-gamma no-trade       0.5843        1.1903
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)    CVaR95    126 2.6053  2.2651   2.9055 Delta-gamma no-trade       0.6660        1.1354
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade    CVaR95     21 1.6938  1.5406   1.8519 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade    CVaR95     63 1.6938  1.5120   1.8608 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade    CVaR95    126 1.6938  1.4311   1.8762 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     21 1.1065  0.8480   1.2497 Delta-gamma no-trade      -0.8994       -0.3821
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     63 1.1065  0.8165   1.2385 Delta-gamma no-trade      -0.9386       -0.3438
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95    126 1.1065  0.8121   1.2173 Delta-gamma no-trade      -1.0160       -0.2422
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     21 1.2695  0.9317   1.5341 Delta-gamma no-trade      -0.8320       -0.1193
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     63 1.2695  0.8908   1.5347 Delta-gamma no-trade      -0.8655       -0.0913
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95    126 1.2695  0.8730   1.5347 Delta-gamma no-trade      -0.9601       -0.0240
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     21 1.1065  0.8480   1.2497  Delta-gamma (daily)      -1.9578       -1.0449
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     63 1.1065  0.8165   1.2385  Delta-gamma (daily)      -1.9656       -1.0642
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95    126 1.1065  0.8121   1.2173  Delta-gamma (daily)      -1.9991       -1.0935
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     21 1.2695  0.9317   1.5341  Delta-gamma (daily)      -1.8629       -0.8132
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     63 1.2695  0.8908   1.5347  Delta-gamma (daily)      -1.8856       -0.8347
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95    126 1.2695  0.8730   1.5347  Delta-gamma (daily)      -1.9485       -0.8640
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     21 1.2695  0.9317   1.5341        Deep RL agent      -0.0168        0.3290
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     63 1.2695  0.8908   1.5347        Deep RL agent      -0.0171        0.3323
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95    126 1.2695  0.8730   1.5347        Deep RL agent      -0.0133        0.3410