# Historical backtest, SPX straddles 2021-2023

Inceptions 2021-01-04 to 2023-08-02, horizon 63 trading days, observed index and option mid-quotes. Strikes: atm; option cost 2%; maturity clock trading; contract selection ex_post; stock liquidated at a cost: False.

## Sample and stale quotes

                          problem simulator  straddles  missing straddle quotes  missing call quotes  stale straddle quote-days %  stale call quote-days %
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020        649                        0                    0                          0.0                      0.0
HO_C63ATM1_P63ATM1__HI_underlying  original        649                        0                    0                          0.0                      0.0
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020        649                        0                    0                          0.0                      0.0
    HO_C63ATM1_P63ATM1__HI_C84ATM  original        649                        0                    0                          0.0                      0.0


## HO_C63ATM1_P63ATM1__HI_underlying

simulator              strategy  straddles  Avg P&L  Std P&L    MSE  CVaR95  Avg cost  Rebalancing underlying %  Mean loss / P0  CVaR95 / P0
wrds_2020         Delta (daily)        649   0.5948   1.1969 1.7864  2.0732    0.2269                  100.0000         -0.0794       0.2393
wrds_2020        Delta no-trade        649   0.6012   1.1962 1.7924  2.0709    0.2249                   86.5948         -0.0802       0.2382
wrds_2020         Deep RL agent        649   0.3017   0.7739 0.6900  1.5005    0.2586                  100.0000         -0.0436       0.1752
wrds_2020 Deep RL agent (no IV)        649   0.3935   0.8227 0.8318  1.5842    0.2470                  100.0000         -0.0544       0.1800
 original         Delta (daily)        649   0.5948   1.1969 1.7864  2.0732    0.2269                  100.0000         -0.0794       0.2393
 original        Delta no-trade        649   0.5949   1.1966 1.7858  2.0708    0.2268                   96.8860         -0.0794       0.2390
 original         Deep RL agent        649   0.3178   0.7733 0.6991  1.5135    0.2537                  100.0000         -0.0456       0.1758
 original Deep RL agent (no IV)        649   0.2766   0.8507 0.8002  1.6814    0.2649                  100.0000         -0.0405       0.1935


## HO_C63ATM1_P63ATM1__HI_C84ATM

simulator              strategy  straddles  Avg P&L  Std P&L    MSE  CVaR95  Avg cost  Rebalancing underlying %  Mean loss / P0  CVaR95 / P0
wrds_2020   Delta-gamma (daily)        649  -1.1624   0.7355 1.8922  2.9546    0.8882                   99.9975          0.1505       0.4008
wrds_2020  Delta-gamma no-trade        649  -0.7953   0.6119 1.0070  1.9927    0.5073                    0.5294          0.1039       0.2689
wrds_2020         Deep RL agent        649  -0.3780   0.4572 0.3519  1.1339    0.4284                   55.9024          0.0501       0.1673
wrds_2020 Deep RL agent (no IV)        649  -0.4324   0.4258 0.3682  1.1117    0.4858                   56.0316          0.0569       0.1576
 original   Delta-gamma (daily)        649  -1.1624   0.7355 1.8922  2.9546    0.8882                   99.9975          0.1505       0.4008
 original  Delta-gamma no-trade        649  -0.7953   0.6119 1.0070  1.9927    0.5073                    0.5294          0.1039       0.2689
 original         Deep RL agent        649  -0.3682   0.4038 0.2987  1.0384    0.4280                   59.2152          0.0486       0.1446
 original Deep RL agent (no IV)        649  -0.3778   0.4659 0.3598  1.2320    0.4155                   36.2046          0.0490       0.1632


## Block-bootstrap intervals (paired, blocks of 21, 63, 126 inception days)

                          problem simulator              strategy criterion  block  value  CI low  CI high                   vs  diff CI low  diff CI high
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Delta (daily)       MSE     21 1.7864  1.4147   2.1942       Delta no-trade      -0.0187        0.0050
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Delta (daily)       MSE     63 1.7864  1.2888   2.2636       Delta no-trade      -0.0222        0.0073
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Delta (daily)       MSE    126 1.7864  1.2882   2.2652       Delta no-trade      -0.0234        0.0073
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020        Delta no-trade       MSE     21 1.7924  1.4196   2.2043       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020        Delta no-trade       MSE     63 1.7924  1.2906   2.2699       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020        Delta no-trade       MSE    126 1.7924  1.2859   2.2776       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Deep RL agent       MSE     21 0.6900  0.4980   0.8991       Delta no-trade      -1.4787       -0.7467
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Deep RL agent       MSE     63 0.6900  0.5006   0.9022       Delta no-trade      -1.5419       -0.6722
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Deep RL agent       MSE    126 0.6900  0.4956   0.9436       Delta no-trade      -1.5025       -0.6475
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020 Deep RL agent (no IV)       MSE     21 0.8318  0.6253   1.0565       Delta no-trade      -1.2578       -0.6922
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020 Deep RL agent (no IV)       MSE     63 0.8318  0.6095   1.0772       Delta no-trade      -1.2800       -0.6415
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020 Deep RL agent (no IV)       MSE    126 0.8318  0.6321   1.0658       Delta no-trade      -1.2518       -0.6135
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Deep RL agent       MSE     21 0.6900  0.4980   0.8991        Delta (daily)      -1.4694       -0.7427
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Deep RL agent       MSE     63 0.6900  0.5006   0.9022        Delta (daily)      -1.5382       -0.6708
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Deep RL agent       MSE    126 0.6900  0.4956   0.9436        Delta (daily)      -1.4899       -0.6477
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020 Deep RL agent (no IV)       MSE     21 0.8318  0.6253   1.0565        Delta (daily)      -1.2481       -0.6859
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020 Deep RL agent (no IV)       MSE     63 0.8318  0.6095   1.0772        Delta (daily)      -1.2692       -0.6443
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020 Deep RL agent (no IV)       MSE    126 0.8318  0.6321   1.0658        Delta (daily)      -1.2383       -0.6124
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020 Deep RL agent (no IV)       MSE     21 0.8318  0.6253   1.0565        Deep RL agent       0.0161        0.2798
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020 Deep RL agent (no IV)       MSE     63 0.8318  0.6095   1.0772        Deep RL agent      -0.0151        0.3123
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020 Deep RL agent (no IV)       MSE    126 0.8318  0.6321   1.0658        Deep RL agent      -0.0179        0.2903
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)       MSE     21 1.7864  1.4147   2.1942       Delta no-trade      -0.0002        0.0016
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)       MSE     63 1.7864  1.2888   2.2636       Delta no-trade      -0.0003        0.0017
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)       MSE    126 1.7864  1.2882   2.2652       Delta no-trade      -0.0004        0.0017
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade       MSE     21 1.7858  1.4144   2.1940       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade       MSE     63 1.7858  1.2883   2.2631       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade       MSE    126 1.7858  1.2884   2.2648       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE     21 0.6991  0.4998   0.9143       Delta no-trade      -1.4634       -0.7323
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE     63 0.6991  0.5045   0.9246       Delta no-trade      -1.5213       -0.6670
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE    126 0.6991  0.5029   0.9585       Delta no-trade      -1.4773       -0.6468
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     21 0.8002  0.5946   1.0407       Delta no-trade      -1.3572       -0.6281
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     63 0.8002  0.5794   1.0411       Delta no-trade      -1.4042       -0.5644
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE    126 0.8002  0.5833   1.0731       Delta no-trade      -1.4053       -0.5424
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE     21 0.6991  0.4998   0.9143        Delta (daily)      -1.4645       -0.7334
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE     63 0.6991  0.5045   0.9246        Delta (daily)      -1.5215       -0.6678
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE    126 0.6991  0.5029   0.9585        Delta (daily)      -1.4783       -0.6473
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     21 0.8002  0.5946   1.0407        Delta (daily)      -1.3578       -0.6284
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     63 0.8002  0.5794   1.0411        Delta (daily)      -1.4045       -0.5656
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE    126 0.8002  0.5833   1.0731        Delta (daily)      -1.4052       -0.5432
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     21 0.8002  0.5946   1.0407        Deep RL agent       0.0368        0.1724
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     63 0.8002  0.5794   1.0411        Deep RL agent       0.0288        0.1826
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE    126 0.8002  0.5833   1.0731        Deep RL agent       0.0311        0.1712
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020   Delta-gamma (daily)    CVaR95     21 2.9546  2.5817   3.2171 Delta-gamma no-trade       0.6666        1.2147
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020   Delta-gamma (daily)    CVaR95     63 2.9546  2.4850   3.2085 Delta-gamma no-trade       0.5691        1.1956
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020   Delta-gamma (daily)    CVaR95    126 2.9546  2.4414   3.2385 Delta-gamma no-trade       0.5254        1.1754
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020  Delta-gamma no-trade    CVaR95     21 1.9927  1.7682   2.1639 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020  Delta-gamma no-trade    CVaR95     63 1.9927  1.7307   2.1691 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020  Delta-gamma no-trade    CVaR95    126 1.9927  1.7494   2.1675 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020         Deep RL agent    CVaR95     21 1.1339  1.0173   1.2227 Delta-gamma no-trade      -1.0677       -0.6249
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020         Deep RL agent    CVaR95     63 1.1339  0.9825   1.2458 Delta-gamma no-trade      -1.0812       -0.5764
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020         Deep RL agent    CVaR95    126 1.1339  0.9738   1.2496 Delta-gamma no-trade      -1.1052       -0.5713
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020 Deep RL agent (no IV)    CVaR95     21 1.1117  1.0455   1.1532 Delta-gamma no-trade      -1.0439       -0.6686
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020 Deep RL agent (no IV)    CVaR95     63 1.1117  1.0296   1.1587 Delta-gamma no-trade      -1.0514       -0.6411
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020 Deep RL agent (no IV)    CVaR95    126 1.1117  1.0335   1.1563 Delta-gamma no-trade      -1.0577       -0.6458
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020         Deep RL agent    CVaR95     21 1.1339  1.0173   1.2227  Delta-gamma (daily)      -2.1249       -1.4172
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020         Deep RL agent    CVaR95     63 1.1339  0.9825   1.2458  Delta-gamma (daily)      -2.1430       -1.3136
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020         Deep RL agent    CVaR95    126 1.1339  0.9738   1.2496  Delta-gamma (daily)      -2.1764       -1.2420
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020 Deep RL agent (no IV)    CVaR95     21 1.1117  1.0455   1.1532  Delta-gamma (daily)      -2.1072       -1.4732
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020 Deep RL agent (no IV)    CVaR95     63 1.1117  1.0296   1.1587  Delta-gamma (daily)      -2.1053       -1.3737
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020 Deep RL agent (no IV)    CVaR95    126 1.1117  1.0335   1.1563  Delta-gamma (daily)      -2.1324       -1.3165
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020 Deep RL agent (no IV)    CVaR95     21 1.1117  1.0455   1.1532        Deep RL agent      -0.0853        0.0574
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020 Deep RL agent (no IV)    CVaR95     63 1.1117  1.0296   1.1587        Deep RL agent      -0.0960        0.0776
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020 Deep RL agent (no IV)    CVaR95    126 1.1117  1.0335   1.1563        Deep RL agent      -0.0999        0.0833
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)    CVaR95     21 2.9546  2.5817   3.2171 Delta-gamma no-trade       0.6666        1.2147
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)    CVaR95     63 2.9546  2.4850   3.2085 Delta-gamma no-trade       0.5691        1.1956
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)    CVaR95    126 2.9546  2.4414   3.2385 Delta-gamma no-trade       0.5254        1.1754
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade    CVaR95     21 1.9927  1.7682   2.1639 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade    CVaR95     63 1.9927  1.7307   2.1691 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade    CVaR95    126 1.9927  1.7494   2.1675 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     21 1.0384  0.9188   1.1706 Delta-gamma no-trade      -1.1563       -0.7037
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     63 1.0384  0.8971   1.1872 Delta-gamma no-trade      -1.1619       -0.6588
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95    126 1.0384  0.8942   1.1810 Delta-gamma no-trade      -1.1720       -0.6778
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     21 1.2320  1.0190   1.4040 Delta-gamma no-trade      -1.0484       -0.4597
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     63 1.2320  0.9552   1.4360 Delta-gamma no-trade      -1.1060       -0.4033
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95    126 1.2320  0.9335   1.4473 Delta-gamma no-trade      -1.1459       -0.3898
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     21 1.0384  0.9188   1.1706  Delta-gamma (daily)      -2.2039       -1.5310
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     63 1.0384  0.8971   1.1872  Delta-gamma (daily)      -2.2105       -1.4205
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95    126 1.0384  0.8942   1.1810  Delta-gamma (daily)      -2.2207       -1.3632
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     21 1.2320  1.0190   1.4040  Delta-gamma (daily)      -2.0907       -1.2798
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     63 1.2320  0.9552   1.4360  Delta-gamma (daily)      -2.1753       -1.1372
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95    126 1.2320  0.9335   1.4473  Delta-gamma (daily)      -2.2043       -1.0637
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     21 1.2320  1.0190   1.4040        Deep RL agent       0.0329        0.3632
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     63 1.2320  0.9552   1.4360        Deep RL agent       0.0082        0.3370
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95    126 1.2320  0.9335   1.4473        Deep RL agent      -0.0027        0.3322

## By target moneyness

                          problem simulator              strategy  target moneyness  straddles    MSE  CVaR95  Avg P&L  Avg premium P0
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Delta (daily)               1.0        649 1.7864  2.0732   0.5948          7.9584
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020        Delta no-trade               1.0        649 1.7924  2.0709   0.6012          7.9584
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020         Deep RL agent               1.0        649 0.6900  1.5005   0.3017          7.9584
HO_C63ATM1_P63ATM1__HI_underlying wrds_2020 Deep RL agent (no IV)               1.0        649 0.8318  1.5842   0.3935          7.9584
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)               1.0        649 1.7864  2.0732   0.5948          7.9584
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade               1.0        649 1.7858  2.0708   0.5949          7.9584
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent               1.0        649 0.6991  1.5135   0.3178          7.9584
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)               1.0        649 0.8002  1.6814   0.2766          7.9584
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020   Delta-gamma (daily)               1.0        649 1.8922  2.9546  -1.1624          7.9584
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020  Delta-gamma no-trade               1.0        649 1.0070  1.9927  -0.7953          7.9584
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020         Deep RL agent               1.0        649 0.3519  1.1339  -0.3780          7.9584
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2020 Deep RL agent (no IV)               1.0        649 0.3682  1.1117  -0.4324          7.9584
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)               1.0        649 1.8922  2.9546  -1.1624          7.9584
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade               1.0        649 1.0070  1.9927  -0.7953          7.9584
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent               1.0        649 0.2987  1.0384  -0.3682          7.9584
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)               1.0        649 0.3598  1.2320  -0.3778          7.9584