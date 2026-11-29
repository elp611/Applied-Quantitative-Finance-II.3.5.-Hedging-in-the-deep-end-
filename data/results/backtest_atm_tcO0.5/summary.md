# Historical backtest, SPX straddles from 2023

Inceptions 2023-01-03 to 2025-05-30, horizon 63 trading days, observed index and option mid-quotes. Strikes: atm; option cost 0.5%; maturity clock trading; contract selection ex_post; stock liquidated at a cost: False.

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
wrds_2022   Delta-gamma (daily)        604  -0.5173   0.4800 0.4980  1.7853    0.3700                  100.0000          0.0865       0.3151
wrds_2022  Delta-gamma no-trade        604  -0.3868   0.4154 0.3222  1.2284    0.2045                    0.7370          0.0633       0.2308
wrds_2022         Deep RL agent        604  -0.2791   0.3538 0.2030  0.8948    0.2097                   69.4430          0.0485       0.1739
wrds_2022 Deep RL agent (no IV)        604  -0.2308   0.3286 0.1612  0.8302    0.2194                   58.2087          0.0401       0.1582
 original   Delta-gamma (daily)        604  -0.5173   0.4800 0.4980  1.7853    0.3700                  100.0000          0.0865       0.3151
 original  Delta-gamma no-trade        604  -0.3868   0.4154 0.3222  1.2284    0.2045                    0.7370          0.0633       0.2308
 original         Deep RL agent        604  -0.2399   0.4572 0.2666  1.0718    0.1736                   40.4801          0.0418       0.2073
 original Deep RL agent (no IV)        604  -0.2340   0.3439 0.1730  0.8735    0.2194                   82.7280          0.0408       0.1671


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
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)    CVaR95     21 1.7853  1.3942   2.1109 Delta-gamma no-trade       0.1817        0.8764
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)    CVaR95     63 1.7853  1.3918   2.1064 Delta-gamma no-trade       0.2020        0.8730
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)    CVaR95    126 1.7853  1.4477   2.0882 Delta-gamma no-trade       0.2619        0.8407
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade    CVaR95     21 1.2284  1.0773   1.3554 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade    CVaR95     63 1.2284  1.0380   1.3687 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade    CVaR95    126 1.2284  1.0052   1.3644 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95     21 0.8948  0.6742   1.0301 Delta-gamma no-trade      -0.5414       -0.1752
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95     63 0.8948  0.6559   1.0188 Delta-gamma no-trade      -0.5909       -0.1314
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95    126 0.8948  0.6494   0.9997 Delta-gamma no-trade      -0.6437       -0.0631
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     21 0.8302  0.6617   0.9636 Delta-gamma no-trade      -0.5598       -0.2763
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     63 0.8302  0.6486   0.9623 Delta-gamma no-trade      -0.5804       -0.2516
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95    126 0.8302  0.6536   0.9576 Delta-gamma no-trade      -0.6146       -0.1955
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95     21 0.8948  0.6742   1.0301  Delta-gamma (daily)      -1.3107       -0.4729
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95     63 0.8948  0.6559   1.0188  Delta-gamma (daily)      -1.3385       -0.4679
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95    126 0.8948  0.6494   0.9997  Delta-gamma (daily)      -1.3792       -0.4893
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     21 0.8302  0.6617   0.9636  Delta-gamma (daily)      -1.3329       -0.5354
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     63 0.8302  0.6486   0.9623  Delta-gamma (daily)      -1.3525       -0.5575
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95    126 0.8302  0.6536   0.9576  Delta-gamma (daily)      -1.3726       -0.5882
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     21 0.8302  0.6617   0.9636        Deep RL agent      -0.1584        0.0208
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     63 0.8302  0.6486   0.9623        Deep RL agent      -0.1775        0.0325
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95    126 0.8302  0.6536   0.9576        Deep RL agent      -0.1748        0.0388
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)    CVaR95     21 1.7853  1.3942   2.1109 Delta-gamma no-trade       0.1817        0.8764
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)    CVaR95     63 1.7853  1.3918   2.1064 Delta-gamma no-trade       0.2020        0.8730
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)    CVaR95    126 1.7853  1.4477   2.0882 Delta-gamma no-trade       0.2619        0.8407
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade    CVaR95     21 1.2284  1.0773   1.3554 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade    CVaR95     63 1.2284  1.0380   1.3687 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade    CVaR95    126 1.2284  1.0052   1.3644 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     21 1.0718  0.7654   1.3604 Delta-gamma no-trade      -0.4168        0.0914
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     63 1.0718  0.7535   1.3615 Delta-gamma no-trade      -0.3905        0.0970
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95    126 1.0718  0.7490   1.3579 Delta-gamma no-trade      -0.3940        0.1293
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     21 0.8735  0.6788   1.0360 Delta-gamma no-trade      -0.5337       -0.2165
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     63 0.8735  0.6610   1.0304 Delta-gamma no-trade      -0.5637       -0.1914
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95    126 0.8735  0.6652   1.0208 Delta-gamma no-trade      -0.6058       -0.1319
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     21 1.0718  0.7654   1.3604  Delta-gamma (daily)      -1.2007       -0.1980
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     63 1.0718  0.7535   1.3615  Delta-gamma (daily)      -1.1800       -0.2233
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95    126 1.0718  0.7490   1.3579  Delta-gamma (daily)      -1.1722       -0.2539
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     21 0.8735  0.6788   1.0360  Delta-gamma (daily)      -1.3038       -0.4900
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     63 0.8735  0.6610   1.0304  Delta-gamma (daily)      -1.3278       -0.4970
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95    126 0.8735  0.6652   1.0208  Delta-gamma (daily)      -1.3588       -0.5283
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     21 0.8735  0.6788   1.0360        Deep RL agent      -0.3499        0.0030
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     63 0.8735  0.6610   1.0304        Deep RL agent      -0.3448        0.0146
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95    126 0.8735  0.6652   1.0208        Deep RL agent      -0.3410        0.0263