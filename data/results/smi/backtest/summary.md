# Historical backtest, SMI straddles from 2023

Inceptions 2023-01-03 to 2026-05-20, horizon 63 trading days, observed index and option mid-quotes. Strikes: atm; option cost 2%; maturity clock trading; contract selection ex_post; stock liquidated at a cost: False.

## Sample and stale quotes

                          problem     simulator  straddles  missing straddle quotes  missing call quotes  stale straddle quote-days %  stale call quote-days %
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022        822                       22                    0                        0.747                    0.000
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022        822                       22                    0                        0.747                    0.027


## HO_C63ATM1_P63ATM1__HI_underlying

    simulator              strategy  straddles  Avg P&L  Std P&L    MSE  CVaR95  Avg cost  Rebalancing underlying %  Mean loss / P0  CVaR95 / P0
smi_jivr_2022         Delta (daily)        822  -0.1892   1.4764 2.2156  4.3530    0.1954                  100.0000          0.0448       0.7686
smi_jivr_2022        Delta no-trade        822  -0.1888   1.4763 2.2151  4.3536    0.1949                   93.0618          0.0447       0.7687
smi_jivr_2022         Deep RL agent        822  -0.2401   1.3736 1.9443  3.8406    0.2102                   99.4624          0.0506       0.6692
smi_jivr_2022 Deep RL agent (no IV)        822  -0.2956   1.5109 2.3702  4.4458    0.2061                   84.2163          0.0596       0.7649


## HO_C63ATM1_P63ATM1__HI_C84ATM

    simulator              strategy  straddles  Avg P&L  Std P&L    MSE  CVaR95  Avg cost  Rebalancing underlying %  Mean loss / P0  CVaR95 / P0
smi_jivr_2022   Delta-gamma (daily)        822  -0.9517   2.0116 4.9524  4.7482    1.0792                  100.0000          0.1664       0.9171
smi_jivr_2022  Delta-gamma no-trade        822  -0.4498   1.8496 3.6234  3.6088    0.5704                    0.4062          0.0793       0.7167
smi_jivr_2022         Deep RL agent        822   0.0779   1.5515 2.4132  2.3018    0.4552                   48.2870         -0.0103       0.4483
smi_jivr_2022 Deep RL agent (no IV)        822   0.2020   1.8075 3.3079  2.4882    0.4863                   45.1083         -0.0314       0.4839


## Block-bootstrap intervals (paired, blocks of 21, 63, 126 inception days)

                          problem     simulator              strategy criterion  block  value  CI low  CI high                   vs  diff CI low  diff CI high
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022         Delta (daily)       MSE     21 2.2156  1.2391   3.5585       Delta no-trade      -0.0020        0.0032
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022         Delta (daily)       MSE     63 2.2156  1.0569   3.8498       Delta no-trade      -0.0018        0.0027
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022         Delta (daily)       MSE    126 2.2156  1.0462   3.8570       Delta no-trade      -0.0015        0.0024
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022        Delta no-trade       MSE     21 2.2151  1.2381   3.5592       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022        Delta no-trade       MSE     63 2.2151  1.0550   3.8478       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022        Delta no-trade       MSE    126 2.2151  1.0459   3.8561       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022         Deep RL agent       MSE     21 1.9443  1.1649   3.0303       Delta no-trade      -0.8366        0.1108
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022         Deep RL agent       MSE     63 1.9443  1.0809   3.0530       Delta no-trade      -0.9333        0.1596
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022         Deep RL agent       MSE    126 1.9443  1.0772   3.0197       Delta no-trade      -0.9627        0.1636
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022 Deep RL agent (no IV)       MSE     21 2.3702  1.4408   3.5560       Delta no-trade      -0.3574        0.7286
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022 Deep RL agent (no IV)       MSE     63 2.3702  1.2990   3.7232       Delta no-trade      -0.5253        0.8294
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022 Deep RL agent (no IV)       MSE    126 2.3702  1.2714   3.5999       Delta no-trade      -0.5767        0.8599
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022         Deep RL agent       MSE     21 1.9443  1.1649   3.0303        Delta (daily)      -0.8375        0.1098
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022         Deep RL agent       MSE     63 1.9443  1.0809   3.0530        Delta (daily)      -0.9343        0.1603
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022         Deep RL agent       MSE    126 1.9443  1.0772   3.0197        Delta (daily)      -0.9626        0.1629
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022 Deep RL agent (no IV)       MSE     21 2.3702  1.4408   3.5560        Delta (daily)      -0.3591        0.7297
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022 Deep RL agent (no IV)       MSE     63 2.3702  1.2990   3.7232        Delta (daily)      -0.5270        0.8291
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022 Deep RL agent (no IV)       MSE    126 2.3702  1.2714   3.5999        Delta (daily)      -0.5784        0.8597
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022 Deep RL agent (no IV)       MSE     21 2.3702  1.4408   3.5560        Deep RL agent      -0.0528        1.0664
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022 Deep RL agent (no IV)       MSE     63 2.3702  1.2990   3.7232        Deep RL agent      -0.0045        1.0347
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022 Deep RL agent (no IV)       MSE    126 2.3702  1.2714   3.5999        Deep RL agent       0.0437        0.9747
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022   Delta-gamma (daily)    CVaR95     21 4.7482  3.6675   5.7907 Delta-gamma no-trade       0.4773        1.8749
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022   Delta-gamma (daily)    CVaR95     63 4.7482  3.5120   5.7902 Delta-gamma no-trade       0.4318        1.8645
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022   Delta-gamma (daily)    CVaR95    126 4.7482  3.5874   5.7634 Delta-gamma no-trade       0.4916        1.7104
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022  Delta-gamma no-trade    CVaR95     21 3.6088  2.9569   4.2813 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022  Delta-gamma no-trade    CVaR95     63 3.6088  2.9042   4.3455 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022  Delta-gamma no-trade    CVaR95    126 3.6088  2.9861   4.3649 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022         Deep RL agent    CVaR95     21 2.3018  1.9430   2.6100 Delta-gamma no-trade      -1.8641       -0.8335
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022         Deep RL agent    CVaR95     63 2.3018  1.8508   2.5983 Delta-gamma no-trade      -1.9313       -0.8076
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022         Deep RL agent    CVaR95    126 2.3018  1.8455   2.5550 Delta-gamma no-trade      -1.9505       -0.8407
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022 Deep RL agent (no IV)    CVaR95     21 2.4882  2.0289   2.7313 Delta-gamma no-trade      -1.7838       -0.5765
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022 Deep RL agent (no IV)    CVaR95     63 2.4882  1.9270   2.7318 Delta-gamma no-trade      -1.9077       -0.5474
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022 Deep RL agent (no IV)    CVaR95    126 2.4882  1.9010   2.7011 Delta-gamma no-trade      -1.9763       -0.5671
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022         Deep RL agent    CVaR95     21 2.3018  1.9430   2.6100  Delta-gamma (daily)      -3.2737       -1.5382
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022         Deep RL agent    CVaR95     63 2.3018  1.8508   2.5983  Delta-gamma (daily)      -3.3817       -1.4203
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022         Deep RL agent    CVaR95    126 2.3018  1.8455   2.5550  Delta-gamma (daily)      -3.4046       -1.4475
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022 Deep RL agent (no IV)    CVaR95     21 2.4882  2.0289   2.7313  Delta-gamma (daily)      -3.2042       -1.2667
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022 Deep RL agent (no IV)    CVaR95     63 2.4882  1.9270   2.7318  Delta-gamma (daily)      -3.3836       -1.1283
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022 Deep RL agent (no IV)    CVaR95    126 2.4882  1.9010   2.7011  Delta-gamma (daily)      -3.4270       -1.1850
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022 Deep RL agent (no IV)    CVaR95     21 2.4882  2.0289   2.7313        Deep RL agent      -0.0135        0.3092
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022 Deep RL agent (no IV)    CVaR95     63 2.4882  1.9270   2.7318        Deep RL agent      -0.0527        0.3120
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022 Deep RL agent (no IV)    CVaR95    126 2.4882  1.9010   2.7011        Deep RL agent      -0.0717        0.2986

## By target moneyness

                          problem     simulator              strategy  target moneyness  straddles    MSE  CVaR95  Avg P&L  Avg premium P0
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022         Delta (daily)               1.0        822 2.2156  4.3530  -0.1892          6.0466
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022        Delta no-trade               1.0        822 2.2151  4.3536  -0.1888          6.0466
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022         Deep RL agent               1.0        822 1.9443  3.8406  -0.2401          6.0466
HO_C63ATM1_P63ATM1__HI_underlying smi_jivr_2022 Deep RL agent (no IV)               1.0        822 2.3702  4.4458  -0.2956          6.0466
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022   Delta-gamma (daily)               1.0        822 4.9524  4.7482  -0.9517          6.0466
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022  Delta-gamma no-trade               1.0        822 3.6234  3.6088  -0.4498          6.0466
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022         Deep RL agent               1.0        822 2.4132  2.3018   0.0779          6.0466
    HO_C63ATM1_P63ATM1__HI_C84ATM smi_jivr_2022 Deep RL agent (no IV)               1.0        822 3.3079  2.4882   0.2020          6.0466