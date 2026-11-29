# Historical backtest, SPX straddles from 2023

Inceptions 2023-01-03 to 2025-05-30, horizon 63 trading days, observed index and option mid-quotes. Strikes: atm; option cost 2%; maturity clock trading; contract selection ex_ante; stock liquidated at a cost: False.

## Sample and stale quotes

                          problem simulator  straddles  missing straddle quotes  missing call quotes  stale straddle quote-days %  stale call quote-days %
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022        604                        0                    0                          0.0                      0.0
HO_C63ATM1_P63ATM1__HI_underlying  original        604                        0                    0                          0.0                      0.0
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022        604                        0                    0                          0.0                      0.0
    HO_C63ATM1_P63ATM1__HI_C84ATM  original        604                        0                    0                          0.0                      0.0


## HO_C63ATM1_P63ATM1__HI_underlying

simulator              strategy  straddles  Avg P&L  Std P&L    MSE  CVaR95  Avg cost  Rebalancing underlying %  Mean loss / P0  CVaR95 / P0
wrds_2022         Delta (daily)        604  -0.0084   1.2565 1.5788  2.8365    0.2118                  100.0000          0.0203       0.4699
wrds_2022        Delta no-trade        604   0.0110   1.2472 1.5555  2.7507    0.1969                   60.6948          0.0174       0.4744
wrds_2022         Deep RL agent        604  -0.2442   0.9190 0.9042  2.2360    0.2274                  100.0000          0.0543       0.4704
wrds_2022 Deep RL agent (no IV)        604  -0.3605   0.9986 1.1272  2.5231    0.2345                   99.9947          0.0728       0.5249
 original         Delta (daily)        604  -0.0084   1.2565 1.5788  2.8365    0.2118                  100.0000          0.0203       0.4699
 original        Delta no-trade        604  -0.0083   1.2565 1.5790  2.8370    0.2117                   96.6220          0.0202       0.4699
 original         Deep RL agent        604  -0.2907   0.9762 1.0374  2.4288    0.2317                   99.9973          0.0622       0.5111
 original Deep RL agent (no IV)        604  -0.2716   1.0505 1.1773  2.5190    0.2375                  100.0000          0.0604       0.5123


## HO_C63ATM1_P63ATM1__HI_C84ATM

simulator              strategy  straddles  Avg P&L  Std P&L    MSE  CVaR95  Avg cost  Rebalancing underlying %  Mean loss / P0  CVaR95 / P0
wrds_2022   Delta-gamma (daily)        604  -1.0374   0.5920 1.4267  2.5046    0.8855                  100.0000          0.1731       0.4567
wrds_2022  Delta-gamma no-trade        604  -0.7317   0.4699 0.7562  1.6287    0.5464                    0.7370          0.1195       0.2812
wrds_2022         Deep RL agent        604  -0.4030   0.3725 0.3012  1.2010    0.4399                   55.5651          0.0708       0.2355
wrds_2022 Deep RL agent (no IV)        604  -0.4213   0.3717 0.3157  1.1192    0.4583                   60.0005          0.0731       0.2188
 original   Delta-gamma (daily)        604  -1.0374   0.5920 1.4267  2.5046    0.8855                  100.0000          0.1731       0.4567
 original  Delta-gamma no-trade        604  -0.7317   0.4699 0.7562  1.6287    0.5464                    0.7370          0.1195       0.2812
 original         Deep RL agent        604  -0.3811   0.3419 0.2621  1.0650    0.4499                   57.1459          0.0671       0.2095
 original Deep RL agent (no IV)        604  -0.3584   0.3973 0.2863  1.2247    0.4334                   33.6333          0.0631       0.2371


## Block-bootstrap intervals (paired, blocks of 21, 63, 126 inception days)

                          problem simulator              strategy criterion  block  value  CI low  CI high                   vs  diff CI low  diff CI high
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Delta (daily)       MSE     21 1.5788  0.9749   2.2867       Delta no-trade      -0.0531        0.1159
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Delta (daily)       MSE     63 1.5788  0.7059   2.5566       Delta no-trade      -0.0718        0.1505
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Delta (daily)       MSE    126 1.5788  0.6715   2.6027       Delta no-trade      -0.0646        0.1562
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022        Delta no-trade       MSE     21 1.5555  0.9703   2.2413       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022        Delta no-trade       MSE     63 1.5555  0.7262   2.4629       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022        Delta no-trade       MSE    126 1.5555  0.6949   2.4826       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent       MSE     21 0.9042  0.5507   1.3666       Delta no-trade      -1.2232       -0.1660
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent       MSE     63 0.9042  0.5069   1.5058       Delta no-trade      -1.5136        0.0802
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent       MSE    126 0.9042  0.5487   1.4278       Delta no-trade      -1.6006        0.1934
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE     21 1.1272  0.6740   1.7129       Delta no-trade      -0.9728        0.0873
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE     63 1.1272  0.6176   1.8704       Delta no-trade      -1.2586        0.3306
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE    126 1.1272  0.6697   1.7551       Delta no-trade      -1.4337        0.4947
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent       MSE     21 0.9042  0.5507   1.3666        Delta (daily)      -1.3149       -0.1510
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent       MSE     63 0.9042  0.5069   1.5058        Delta (daily)      -1.6317        0.1011
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent       MSE    126 0.9042  0.5487   1.4278        Delta (daily)      -1.6902        0.2335
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE     21 1.1272  0.6740   1.7129        Delta (daily)      -1.0409        0.1067
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE     63 1.1272  0.6176   1.8704        Delta (daily)      -1.3559        0.3520
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE    126 1.1272  0.6697   1.7551        Delta (daily)      -1.5206        0.5410
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE     21 1.1272  0.6740   1.7129        Deep RL agent       0.0882        0.3862
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE     63 1.1272  0.6176   1.8704        Deep RL agent       0.0595        0.4061
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE    126 1.1272  0.6697   1.7551        Deep RL agent       0.0528        0.3718
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)       MSE     21 1.5788  0.9749   2.2867       Delta no-trade      -0.0005        0.0002
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)       MSE     63 1.5788  0.7059   2.5566       Delta no-trade      -0.0005        0.0001
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)       MSE    126 1.5788  0.6715   2.6027       Delta no-trade      -0.0005        0.0002
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade       MSE     21 1.5790  0.9750   2.2872       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade       MSE     63 1.5790  0.7059   2.5569       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade       MSE    126 1.5790  0.6715   2.6032       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE     21 1.0374  0.6075   1.5959       Delta no-trade      -1.1898        0.0266
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE     63 1.0374  0.5526   1.7777       Delta no-trade      -1.5197        0.2610
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE    126 1.0374  0.5960   1.6767       Delta no-trade      -1.6228        0.4311
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     21 1.1773  0.7078   1.7601       Delta no-trade      -0.9083        0.0629
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     63 1.1773  0.6390   1.8957       Delta no-trade      -1.1307        0.2511
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE    126 1.1773  0.6842   1.7389       Delta no-trade      -1.2587        0.3848
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE     21 1.0374  0.6075   1.5959        Delta (daily)      -1.1893        0.0265
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE     63 1.0374  0.5526   1.7777        Delta (daily)      -1.5194        0.2610
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE    126 1.0374  0.5960   1.6767        Delta (daily)      -1.6223        0.4310
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     21 1.1773  0.7078   1.7601        Delta (daily)      -0.9077        0.0630
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     63 1.1773  0.6390   1.8957        Delta (daily)      -1.1303        0.2510
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE    126 1.1773  0.6842   1.7389        Delta (daily)      -1.2582        0.3847
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     21 1.1773  0.7078   1.7601        Deep RL agent      -0.0057        0.3329
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     63 1.1773  0.6390   1.8957        Deep RL agent      -0.0504        0.4127
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE    126 1.1773  0.6842   1.7389        Deep RL agent      -0.0631        0.4342
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)    CVaR95     21 2.5046  2.1024   2.8328 Delta-gamma no-trade       0.5231        1.1475
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)    CVaR95     63 2.5046  2.1200   2.8159 Delta-gamma no-trade       0.5503        1.1241
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)    CVaR95    126 2.5046  2.1785   2.7756 Delta-gamma no-trade       0.6380        1.0788
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade    CVaR95     21 1.6287  1.5009   1.7543 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade    CVaR95     63 1.6287  1.4653   1.7603 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade    CVaR95    126 1.6287  1.3767   1.7749 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95     21 1.2010  0.8695   1.4303 Delta-gamma no-trade      -0.7824       -0.1627
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95     63 1.2010  0.8381   1.4284 Delta-gamma no-trade      -0.8118       -0.1360
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95    126 1.2010  0.8732   1.4268 Delta-gamma no-trade      -0.8280       -0.0751
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     21 1.1192  0.8523   1.2805 Delta-gamma no-trade      -0.8041       -0.3087
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     63 1.1192  0.8223   1.2713 Delta-gamma no-trade      -0.8557       -0.2675
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95    126 1.1192  0.8066   1.2596 Delta-gamma no-trade      -0.9306       -0.1771
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95     21 1.2010  0.8695   1.4303  Delta-gamma (daily)      -1.7866       -0.8189
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95     63 1.2010  0.8381   1.4284  Delta-gamma (daily)      -1.7909       -0.8506
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95    126 1.2010  0.8732   1.4268  Delta-gamma (daily)      -1.8075       -0.8800
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     21 1.1192  0.8523   1.2805  Delta-gamma (daily)      -1.8249       -0.9420
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     63 1.1192  0.8223   1.2713  Delta-gamma (daily)      -1.8428       -0.9474
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95    126 1.1192  0.8066   1.2596  Delta-gamma (daily)      -1.8936       -0.9977
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     21 1.1192  0.8523   1.2805        Deep RL agent      -0.1695        0.0280
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     63 1.1192  0.8223   1.2713        Deep RL agent      -0.1725        0.0354
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95    126 1.1192  0.8066   1.2596        Deep RL agent      -0.1717        0.0289
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)    CVaR95     21 2.5046  2.1024   2.8328 Delta-gamma no-trade       0.5231        1.1475
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)    CVaR95     63 2.5046  2.1200   2.8159 Delta-gamma no-trade       0.5503        1.1241
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)    CVaR95    126 2.5046  2.1785   2.7756 Delta-gamma no-trade       0.6380        1.0788
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade    CVaR95     21 1.6287  1.5009   1.7543 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade    CVaR95     63 1.6287  1.4653   1.7603 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade    CVaR95    126 1.6287  1.3767   1.7749 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     21 1.0650  0.8083   1.2020 Delta-gamma no-trade      -0.8456       -0.3777
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     63 1.0650  0.7782   1.1948 Delta-gamma no-trade      -0.9018       -0.3327
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95    126 1.0650  0.7695   1.1716 Delta-gamma no-trade      -0.9617       -0.2325
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     21 1.2247  0.8881   1.4836 Delta-gamma no-trade      -0.7702       -0.1108
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     63 1.2247  0.8510   1.4842 Delta-gamma no-trade      -0.8273       -0.0834
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95    126 1.2247  0.8290   1.4842 Delta-gamma no-trade      -0.9027       -0.0225
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     21 1.0650  0.8083   1.2020  Delta-gamma (daily)      -1.8739       -1.0124
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     63 1.0650  0.7782   1.1948  Delta-gamma (daily)      -1.8831       -1.0171
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95    126 1.0650  0.7695   1.1716  Delta-gamma (daily)      -1.9185       -1.0637
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     21 1.2247  0.8881   1.4836  Delta-gamma (daily)      -1.7832       -0.7828
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     63 1.2247  0.8510   1.4842  Delta-gamma (daily)      -1.8045       -0.7978
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95    126 1.2247  0.8290   1.4842  Delta-gamma (daily)      -1.8695       -0.8296
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     21 1.2247  0.8881   1.4836        Deep RL agent      -0.0196        0.3283
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     63 1.2247  0.8510   1.4842        Deep RL agent      -0.0209        0.3314
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95    126 1.2247  0.8290   1.4842        Deep RL agent      -0.0178        0.3408