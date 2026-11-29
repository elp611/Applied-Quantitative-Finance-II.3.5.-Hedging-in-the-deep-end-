# Historical backtest, SPX straddles from 2023

Inceptions 2023-01-03 to 2025-05-30, horizon 63 trading days, observed index and option mid-quotes. Strikes: range; option cost 0.5%; maturity clock trading; contract selection ex_post; stock liquidated at a cost: False.

## Sample and stale quotes

                          problem simulator  straddles  missing straddle quotes  missing call quotes  stale straddle quote-days %  stale call quote-days %
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022       3020                        0                    0                          0.0                      0.0
HO_C63ATM1_P63ATM1__HI_underlying  original       3020                        0                    0                          0.0                      0.0
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022       3020                        0                    0                          0.0                      0.0
    HO_C63ATM1_P63ATM1__HI_C84ATM  original       3020                        0                    0                          0.0                      0.0


## HO_C63ATM1_P63ATM1__HI_underlying

simulator              strategy  straddles  Avg P&L  Std P&L    MSE  CVaR95  Avg cost  Rebalancing underlying %  Mean loss / P0  CVaR95 / P0
wrds_2022         Delta (daily)       3020  -0.0262   1.3028 1.6981  4.0172    0.1784                   99.9984          0.0131       0.4488
wrds_2022        Delta no-trade       3020  -0.0073   1.3042 1.7010  3.9753    0.1632                   46.4879          0.0109       0.4485
wrds_2022         Deep RL agent       3020  -0.1146   1.0156 1.0446  3.0106    0.1928                  100.0000          0.0239       0.3800
wrds_2022 Deep RL agent (no IV)       3020  -0.2814   1.0338 1.1480  3.0162    0.1936                   99.9936          0.0420       0.4090
 original         Delta (daily)       3020  -0.0262   1.3028 1.6981  4.0172    0.1784                   99.9984          0.0131       0.4488
 original        Delta no-trade       3020  -0.0258   1.3029 1.6981  4.0173    0.1783                   92.9251          0.0130       0.4488
 original         Deep RL agent       3020  -0.1959   0.9963 1.0310  2.8442    0.1918                   99.9989          0.0338       0.4044
 original Deep RL agent (no IV)       3020  -0.1306   1.1319 1.2983  3.4352    0.1921                  100.0000          0.0271       0.4215


## HO_C63ATM1_P63ATM1__HI_C84ATM

simulator              strategy  straddles  Avg P&L  Std P&L    MSE  CVaR95  Avg cost  Rebalancing underlying %  Mean loss / P0  CVaR95 / P0
wrds_2022   Delta-gamma (daily)       3020  -0.4881   0.4327 0.4255  1.5339    0.3841                   99.9995          0.0593       0.2297
wrds_2022  Delta-gamma no-trade       3020  -0.3120   0.7335 0.6354  1.6742    0.2236                    0.7830          0.0377       0.2317
wrds_2022         Deep RL agent       3020  -0.2404   0.4074 0.2238  0.8409    0.2047                   58.2472          0.0297       0.1367
wrds_2022 Deep RL agent (no IV)       3020  -0.2059   0.3650 0.1756  0.7805    0.2114                   49.7404          0.0250       0.1244
 original   Delta-gamma (daily)       3020  -0.4881   0.4327 0.4255  1.5339    0.3841                   99.9995          0.0593       0.2297
 original  Delta-gamma no-trade       3020  -0.3120   0.7335 0.6354  1.6742    0.2236                    0.7830          0.0377       0.2317
 original         Deep RL agent       3020  -0.1585   0.5110 0.2862  0.9746    0.1872                   35.0641          0.0195       0.1506
 original Deep RL agent (no IV)       3020  -0.2108   0.3707 0.1819  0.8238    0.2108                   70.7637          0.0257       0.1321


## Block-bootstrap intervals (paired, blocks of 21, 63, 126 inception days)

                          problem simulator              strategy criterion  block  value  CI low  CI high                   vs  diff CI low  diff CI high
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Delta (daily)       MSE     21 1.6981  0.9864   2.6589       Delta no-trade      -0.0369        0.0376
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Delta (daily)       MSE     63 1.6981  0.7055   3.1486       Delta no-trade      -0.0475        0.0547
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Delta (daily)       MSE    126 1.6981  0.6873   3.1869       Delta no-trade      -0.0438        0.0533
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022        Delta no-trade       MSE     21 1.7010  1.0094   2.6120       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022        Delta no-trade       MSE     63 1.7010  0.7417   3.0873       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022        Delta no-trade       MSE    126 1.7010  0.7148   3.1415       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent       MSE     21 1.0446  0.6876   1.4918       Delta no-trade      -1.1714       -0.2350
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent       MSE     63 1.0446  0.5756   1.6801       Delta no-trade      -1.4528       -0.0484
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent       MSE    126 1.0446  0.6444   1.6261       Delta no-trade      -1.5478        0.0393
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE     21 1.1480  0.7689   1.6264       Delta no-trade      -1.0993       -0.0844
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE     63 1.1480  0.6478   1.7805       Delta no-trade      -1.3994        0.1286
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE    126 1.1480  0.7211   1.7101       Delta no-trade      -1.4977        0.2148
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent       MSE     21 1.0446  0.6876   1.4918        Delta (daily)      -1.1997       -0.2080
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent       MSE     63 1.0446  0.5756   1.6801        Delta (daily)      -1.4946       -0.0189
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent       MSE    126 1.0446  0.6444   1.6261        Delta (daily)      -1.5907        0.0601
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE     21 1.1480  0.7689   1.6264        Delta (daily)      -1.1214       -0.0591
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE     63 1.1480  0.6478   1.7805        Delta (daily)      -1.4528        0.1565
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE    126 1.1480  0.7211   1.7101        Delta (daily)      -1.5429        0.2424
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE     21 1.1480  0.7689   1.6264        Deep RL agent       0.0002        0.2015
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE     63 1.1480  0.6478   1.7805        Deep RL agent      -0.0039        0.2249
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)       MSE    126 1.1480  0.7211   1.7101        Deep RL agent      -0.0038        0.2233
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)       MSE     21 1.6981  0.9864   2.6589       Delta no-trade      -0.0004        0.0005
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)       MSE     63 1.6981  0.7055   3.1486       Delta no-trade      -0.0003        0.0005
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)       MSE    126 1.6981  0.6873   3.1869       Delta no-trade      -0.0003        0.0004
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade       MSE     21 1.6981  0.9864   2.6586       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade       MSE     63 1.6981  0.7055   3.1484       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade       MSE    126 1.6981  0.6874   3.1866       Delta no-trade          NaN           NaN
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE     21 1.0310  0.7051   1.4175       Delta no-trade      -1.3280       -0.1364
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE     63 1.0310  0.6202   1.5288       Delta no-trade      -1.6725        0.1017
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE    126 1.0310  0.7020   1.4284       Delta no-trade      -1.8069        0.2075
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     21 1.2983  0.8185   1.9135       Delta no-trade      -0.7729       -0.0862
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     63 1.2983  0.6669   2.1928       Delta no-trade      -0.9774        0.0487
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE    126 1.2983  0.7204   2.1651       Delta no-trade      -1.0380        0.1143
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE     21 1.0310  0.7051   1.4175        Delta (daily)      -1.3281       -0.1362
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE     63 1.0310  0.6202   1.5288        Delta (daily)      -1.6729        0.1018
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent       MSE    126 1.0310  0.7020   1.4284        Delta (daily)      -1.8072        0.2076
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     21 1.2983  0.8185   1.9135        Delta (daily)      -0.7734       -0.0861
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     63 1.2983  0.6669   2.1928        Delta (daily)      -0.9777        0.0488
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE    126 1.2983  0.7204   2.1651        Delta (daily)      -1.0381        0.1144
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     21 1.2983  0.8185   1.9135        Deep RL agent       0.0327        0.5811
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE     63 1.2983  0.6669   2.1928        Deep RL agent      -0.0646        0.7177
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)       MSE    126 1.2983  0.7204   2.1651        Deep RL agent      -0.0985        0.7650
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)    CVaR95     21 1.5339  1.3789   1.6645 Delta-gamma no-trade      -0.5992        0.2744
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)    CVaR95     63 1.5339  1.3546   1.6941 Delta-gamma no-trade      -0.6998        0.3419
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)    CVaR95    126 1.5339  1.3515   1.7087 Delta-gamma no-trade      -0.6173        0.3457
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade    CVaR95     21 1.6742  1.2935   2.0831 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade    CVaR95     63 1.6742  1.1822   2.1917 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade    CVaR95    126 1.6742  1.1903   2.1405 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95     21 0.8409  0.7762   0.9139 Delta-gamma no-trade      -1.2604       -0.4502
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95     63 0.8409  0.7712   0.9073 Delta-gamma no-trade      -1.3547       -0.3486
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95    126 0.8409  0.7793   0.8929 Delta-gamma no-trade      -1.3106       -0.3319
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     21 0.7805  0.7215   0.8490 Delta-gamma no-trade      -1.3037       -0.5268
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     63 0.7805  0.7215   0.8435 Delta-gamma no-trade      -1.3892       -0.4336
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95    126 0.7805  0.7258   0.8309 Delta-gamma no-trade      -1.3382       -0.4300
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95     21 0.8409  0.7762   0.9139  Delta-gamma (daily)      -0.8446       -0.5332
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95     63 0.8409  0.7712   0.9073  Delta-gamma (daily)      -0.8840       -0.4981
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95    126 0.8409  0.7793   0.8929  Delta-gamma (daily)      -0.9160       -0.4775
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     21 0.7805  0.7215   0.8490  Delta-gamma (daily)      -0.8984       -0.6040
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     63 0.7805  0.7215   0.8435  Delta-gamma (daily)      -0.9387       -0.5737
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95    126 0.7805  0.7258   0.8309  Delta-gamma (daily)      -0.9656       -0.5568
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     21 0.7805  0.7215   0.8490        Deep RL agent      -0.1033       -0.0221
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     63 0.7805  0.7215   0.8435        Deep RL agent      -0.1143       -0.0197
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95    126 0.7805  0.7258   0.8309        Deep RL agent      -0.1122       -0.0187
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)    CVaR95     21 1.5339  1.3789   1.6645 Delta-gamma no-trade      -0.5992        0.2744
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)    CVaR95     63 1.5339  1.3546   1.6941 Delta-gamma no-trade      -0.6998        0.3419
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)    CVaR95    126 1.5339  1.3515   1.7087 Delta-gamma no-trade      -0.6173        0.3457
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade    CVaR95     21 1.6742  1.2935   2.0831 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade    CVaR95     63 1.6742  1.1822   2.1917 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade    CVaR95    126 1.6742  1.1903   2.1405 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     21 0.9746  0.8519   1.1057 Delta-gamma no-trade      -1.0954       -0.3538
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     63 0.9746  0.8170   1.1409 Delta-gamma no-trade      -1.1179       -0.2968
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95    126 0.9746  0.8074   1.1523 Delta-gamma no-trade      -1.0736       -0.3258
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     21 0.8238  0.7535   0.9054 Delta-gamma no-trade      -1.2570       -0.4847
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     63 0.8238  0.7484   0.8996 Delta-gamma no-trade      -1.3472       -0.3920
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95    126 0.8238  0.7550   0.8827 Delta-gamma no-trade      -1.2971       -0.3811
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     21 0.9746  0.8519   1.1057  Delta-gamma (daily)      -0.7512       -0.3514
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     63 0.9746  0.8170   1.1409  Delta-gamma (daily)      -0.8012       -0.3008
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95    126 0.9746  0.8074   1.1523  Delta-gamma (daily)      -0.8260       -0.3038
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     21 0.8238  0.7535   0.9054  Delta-gamma (daily)      -0.8630       -0.5549
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     63 0.8238  0.7484   0.8996  Delta-gamma (daily)      -0.9055       -0.5236
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95    126 0.8238  0.7550   0.8827  Delta-gamma (daily)      -0.9366       -0.5025
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     21 0.8238  0.7535   0.9054        Deep RL agent      -0.2694       -0.0443
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     63 0.8238  0.7484   0.8996        Deep RL agent      -0.2893       -0.0126
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95    126 0.8238  0.7550   0.8827        Deep RL agent      -0.3021        0.0125

## By target moneyness

                          problem simulator              strategy  target moneyness  straddles    MSE  CVaR95  Avg P&L  Avg premium P0
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Delta (daily)              0.90        604 2.7896  5.1167   0.0343         12.5344
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Delta (daily)              0.95        604 2.4256  4.4231   0.1139          8.8998
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Delta (daily)              1.00        604 1.5788  2.8365  -0.0084          6.1031
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Delta (daily)              1.05        604 1.1329  2.3947  -0.1622          6.3119
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Delta (daily)              1.10        604 0.5636  1.7051  -0.1087          9.1463
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022        Delta no-trade              0.90        604 2.8178  5.1502   0.0520         12.5344
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022        Delta no-trade              0.95        604 2.4015  4.3925   0.1488          8.8998
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022        Delta no-trade              1.00        604 1.5555  2.7507   0.0110          6.1031
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022        Delta no-trade              1.05        604 1.1408  2.4251  -0.1537          6.3119
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022        Delta no-trade              1.10        604 0.5891  1.7855  -0.0944          9.1463
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent              0.90        604 1.9307  4.2745   0.0451         12.5344
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent              0.95        604 1.2278  3.0952   0.0164          8.8998
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent              1.00        604 0.9042  2.2360  -0.2442          6.1031
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent              1.05        604 0.7283  2.2027  -0.3046          6.3119
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022         Deep RL agent              1.10        604 0.4319  1.7261  -0.0860          9.1463
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)              0.90        604 1.7965  3.8937  -0.2464         12.5344
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)              0.95        604 1.3779  3.3376  -0.1329          8.8998
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)              1.00        604 1.1272  2.5231  -0.3605          6.1031
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)              1.05        604 0.8972  2.3231  -0.4124          6.3119
HO_C63ATM1_P63ATM1__HI_underlying wrds_2022 Deep RL agent (no IV)              1.10        604 0.5412  2.0543  -0.2549          9.1463
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)              0.90        604 2.7896  5.1167   0.0343         12.5344
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)              0.95        604 2.4256  4.4231   0.1139          8.8998
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)              1.00        604 1.5788  2.8365  -0.0084          6.1031
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)              1.05        604 1.1329  2.3947  -0.1622          6.3119
HO_C63ATM1_P63ATM1__HI_underlying  original         Delta (daily)              1.10        604 0.5636  1.7051  -0.1087          9.1463
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade              0.90        604 2.7904  5.1169   0.0348         12.5344
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade              0.95        604 2.4256  4.4229   0.1143          8.8998
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade              1.00        604 1.5790  2.8370  -0.0083          6.1031
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade              1.05        604 1.1324  2.3948  -0.1620          6.3119
HO_C63ATM1_P63ATM1__HI_underlying  original        Delta no-trade              1.10        604 0.5632  1.7057  -0.1078          9.1463
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent              0.90        604 1.5386  3.6811  -0.0396         12.5344
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent              0.95        604 1.1179  2.8368  -0.0265          8.8998
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent              1.00        604 1.0374  2.4288  -0.2907          6.1031
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent              1.05        604 0.9284  2.4966  -0.3996          6.3119
HO_C63ATM1_P63ATM1__HI_underlying  original         Deep RL agent              1.10        604 0.5326  2.0820  -0.2231          9.1463
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)              0.90        604 2.2612  4.6501   0.0599         12.5344
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)              0.95        604 1.5964  3.6719   0.0740          8.8998
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)              1.00        604 1.1773  2.5190  -0.2716          6.1031
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)              1.05        604 0.9497  2.4332  -0.3538          6.3119
HO_C63ATM1_P63ATM1__HI_underlying  original Deep RL agent (no IV)              1.10        604 0.5068  1.7907  -0.1617          9.1463
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)              0.90        604 0.5147  1.2781  -0.6722         12.5344
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)              0.95        604 0.5002  1.3896  -0.5931          8.8998
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)              1.00        604 0.4980  1.7853  -0.5173          6.1031
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)              1.05        604 0.3571  1.5699  -0.3767          6.3119
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)              1.10        604 0.2575  1.5711  -0.2812          9.1463
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade              0.90        604 0.3335  0.9492  -0.4655         12.5344
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade              0.95        604 0.3246  1.0525  -0.4570          8.8998
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade              1.00        604 0.3222  1.2284  -0.3868          6.1031
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade              1.05        604 0.3698  1.2377  -0.2601          6.3119
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade              1.10        604 1.8271  3.5976   0.0094          9.1463
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent              0.90        604 0.1678  0.6785  -0.3071         12.5344
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent              0.95        604 0.1708  0.6628  -0.3067          8.8998
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent              1.00        604 0.2030  0.8948  -0.2791          6.1031
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent              1.05        604 0.2698  0.9266  -0.1424          6.3119
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent              1.10        604 0.3076  0.8926  -0.1668          9.1463
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)              0.90        604 0.1458  0.6587  -0.2840         12.5344
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)              0.95        604 0.1530  0.6922  -0.2917          8.8998
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)              1.00        604 0.1612  0.8302  -0.2308          6.1031
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)              1.05        604 0.2100  0.8353  -0.1001          6.3119
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)              1.10        604 0.2080  0.8308  -0.1229          9.1463
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)              0.90        604 0.5147  1.2781  -0.6722         12.5344
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)              0.95        604 0.5002  1.3896  -0.5931          8.8998
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)              1.00        604 0.4980  1.7853  -0.5173          6.1031
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)              1.05        604 0.3571  1.5699  -0.3767          6.3119
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)              1.10        604 0.2575  1.5711  -0.2812          9.1463
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade              0.90        604 0.3335  0.9492  -0.4655         12.5344
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade              0.95        604 0.3246  1.0525  -0.4570          8.8998
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade              1.00        604 0.3222  1.2284  -0.3868          6.1031
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade              1.05        604 0.3698  1.2377  -0.2601          6.3119
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade              1.10        604 1.8271  3.5976   0.0094          9.1463
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent              0.90        604 0.1760  1.0847  -0.2410         12.5344
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent              0.95        604 0.1964  0.8677  -0.2556          8.8998
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent              1.00        604 0.2666  1.0718  -0.2399          6.1031
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent              1.05        604 0.3973  0.9990  -0.0304          6.3119
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent              1.10        604 0.3948  0.8410  -0.0253          9.1463
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)              0.90        604 0.1288  0.6859  -0.2835         12.5344
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)              0.95        604 0.1376  0.7072  -0.2741          8.8998
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)              1.00        604 0.1730  0.8735  -0.2340          6.1031
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)              1.05        604 0.2308  0.8871  -0.1155          6.3119
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)              1.10        604 0.2391  0.8682  -0.1469          9.1463