# Historical backtest, SPX straddles from 2023

Inceptions 2023-01-03 to 2025-05-30, horizon 63 trading days, observed index and option mid-quotes. Strikes: range; option cost 2%; maturity clock trading; contract selection ex_post; stock liquidated at a cost: False.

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
wrds_2022   Delta-gamma (daily)       3020  -1.0905   0.7211 1.7092  2.4888    0.9810                   99.9995          0.1281       0.3411
wrds_2022  Delta-gamma no-trade       3020  -0.7314   0.8597 1.2742  2.1570    0.6394                    0.7830          0.0842       0.2687
wrds_2022         Deep RL agent       3020  -0.3945   0.4774 0.3836  1.3210    0.5046                   41.3827          0.0471       0.1780
wrds_2022 Deep RL agent (no IV)       3020  -0.4202   0.4471 0.3764  1.2334    0.5133                   45.7536          0.0501       0.1704
 original   Delta-gamma (daily)       3020  -1.0905   0.7211 1.7092  2.4888    0.9810                   99.9995          0.1281       0.3411
 original  Delta-gamma no-trade       3020  -0.7314   0.8597 1.2742  2.1570    0.6394                    0.7830          0.0842       0.2687
 original         Deep RL agent       3020  -0.3692   0.4468 0.3359  1.3503    0.5086                   43.1772          0.0446       0.1712
 original Deep RL agent (no IV)       3020  -0.3918   0.5013 0.4048  1.5205    0.5239                   28.6776          0.0461       0.1859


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
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)    CVaR95     21 2.4888  2.3467   2.6141 Delta-gamma no-trade       0.0025        0.6236
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)    CVaR95     63 2.4888  2.3465   2.5942 Delta-gamma no-trade      -0.0635        0.6672
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)    CVaR95    126 2.4888  2.3891   2.5597 Delta-gamma no-trade      -0.0362        0.7023
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade    CVaR95     21 2.1570  1.8779   2.4812 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade    CVaR95     63 2.1570  1.8304   2.5426 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade    CVaR95    126 2.1570  1.8047   2.5269 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95     21 1.3210  1.0546   1.5746 Delta-gamma no-trade      -1.0561       -0.6263
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95     63 1.3210  0.9777   1.6713 Delta-gamma no-trade      -1.0885       -0.6354
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95    126 1.3210  0.9786   1.6774 Delta-gamma no-trade      -1.1274       -0.6072
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     21 1.2334  1.0164   1.4397 Delta-gamma no-trade      -1.1617       -0.7120
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     63 1.2334  0.9617   1.5016 Delta-gamma no-trade      -1.1856       -0.7116
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95    126 1.2334  0.9650   1.5043 Delta-gamma no-trade      -1.2150       -0.6569
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95     21 1.3210  1.0546   1.5746  Delta-gamma (daily)      -1.4463       -0.8825
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95     63 1.3210  0.9777   1.6713  Delta-gamma (daily)      -1.5077       -0.7881
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent    CVaR95    126 1.3210  0.9786   1.6774  Delta-gamma (daily)      -1.5154       -0.8230
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     21 1.2334  1.0164   1.4397  Delta-gamma (daily)      -1.4857       -1.0290
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     63 1.2334  0.9617   1.5016  Delta-gamma (daily)      -1.5379       -0.9691
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95    126 1.2334  0.9650   1.5043  Delta-gamma (daily)      -1.5434       -0.9915
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     21 1.2334  1.0164   1.4397        Deep RL agent      -0.1731       -0.0120
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95     63 1.2334  0.9617   1.5016        Deep RL agent      -0.1845        0.0079
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)    CVaR95    126 1.2334  0.9650   1.5043        Deep RL agent      -0.1773        0.0158
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)    CVaR95     21 2.4888  2.3467   2.6141 Delta-gamma no-trade       0.0025        0.6236
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)    CVaR95     63 2.4888  2.3465   2.5942 Delta-gamma no-trade      -0.0635        0.6672
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)    CVaR95    126 2.4888  2.3891   2.5597 Delta-gamma no-trade      -0.0362        0.7023
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade    CVaR95     21 2.1570  1.8779   2.4812 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade    CVaR95     63 2.1570  1.8304   2.5426 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade    CVaR95    126 2.1570  1.8047   2.5269 Delta-gamma no-trade          NaN           NaN
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     21 1.3503  0.9810   1.7336 Delta-gamma no-trade      -1.0951       -0.5541
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     63 1.3503  0.9190   1.8038 Delta-gamma no-trade      -1.1347       -0.5442
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95    126 1.3503  0.9376   1.7984 Delta-gamma no-trade      -1.1726       -0.4925
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     21 1.5205  1.1532   1.8357 Delta-gamma no-trade      -0.8805       -0.4178
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     63 1.5205  1.0528   1.9476 Delta-gamma no-trade      -0.9453       -0.4073
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95    126 1.5205  1.0493   1.9545 Delta-gamma no-trade      -0.9687       -0.3890
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     21 1.3503  0.9810   1.7336  Delta-gamma (daily)      -1.4922       -0.7532
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95     63 1.3503  0.9190   1.8038  Delta-gamma (daily)      -1.5402       -0.6880
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent    CVaR95    126 1.3503  0.9376   1.7984  Delta-gamma (daily)      -1.5460       -0.6911
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     21 1.5205  1.1532   1.8357  Delta-gamma (daily)      -1.3295       -0.6170
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     63 1.5205  1.0528   1.9476  Delta-gamma (daily)      -1.4129       -0.5090
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95    126 1.5205  1.0493   1.9545  Delta-gamma (daily)      -1.4351       -0.5479
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     21 1.5205  1.1532   1.8357        Deep RL agent       0.0116        0.3561
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95     63 1.5205  1.0528   1.9476        Deep RL agent       0.0454        0.3093
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)    CVaR95    126 1.5205  1.0493   1.9545        Deep RL agent       0.0463        0.2747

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
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)              0.90        604 3.4313  2.6349  -1.8162         12.5344
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)              0.95        604 2.3602  2.4009  -1.4549          8.8998
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)              1.00        604 1.4267  2.5046  -1.0374          6.1031
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)              1.05        604 0.8225  2.1178  -0.7107          6.3119
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022   Delta-gamma (daily)              1.10        604 0.5053  2.1606  -0.4334          9.1463
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade              0.90        604 1.9335  1.9062  -1.3179         12.5344
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade              0.95        604 1.3426  1.7102  -1.0779          8.8998
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade              1.00        604 0.7562  1.6287  -0.7317          6.1031
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade              1.05        604 0.5445  1.4739  -0.4518          6.3119
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022  Delta-gamma no-trade              1.10        604 1.7940  3.6581  -0.0778          9.1463
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent              0.90        604 0.6400  1.8678  -0.6955         12.5344
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent              0.95        604 0.3626  1.1557  -0.5342          8.8998
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent              1.00        604 0.3012  1.2010  -0.4030          6.1031
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent              1.05        604 0.3095  1.0212  -0.1932          6.3119
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022         Deep RL agent              1.10        604 0.3047  0.8616  -0.1468          9.1463
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)              0.90        604 0.5990  1.6473  -0.7031         12.5344
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)              0.95        604 0.3935  1.1274  -0.5792          8.8998
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)              1.00        604 0.3157  1.1192  -0.4213          6.1031
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)              1.05        604 0.3034  1.0071  -0.2280          6.3119
    HO_C63ATM1_P63ATM1__HI_C84ATM wrds_2022 Deep RL agent (no IV)              1.10        604 0.2706  0.9196  -0.1694          9.1463
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)              0.90        604 3.4313  2.6349  -1.8162         12.5344
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)              0.95        604 2.3602  2.4009  -1.4549          8.8998
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)              1.00        604 1.4267  2.5046  -1.0374          6.1031
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)              1.05        604 0.8225  2.1178  -0.7107          6.3119
    HO_C63ATM1_P63ATM1__HI_C84ATM  original   Delta-gamma (daily)              1.10        604 0.5053  2.1606  -0.4334          9.1463
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade              0.90        604 1.9335  1.9062  -1.3179         12.5344
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade              0.95        604 1.3426  1.7102  -1.0779          8.8998
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade              1.00        604 0.7562  1.6287  -0.7317          6.1031
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade              1.05        604 0.5445  1.4739  -0.4518          6.3119
    HO_C63ATM1_P63ATM1__HI_C84ATM  original  Delta-gamma no-trade              1.10        604 1.7940  3.6581  -0.0778          9.1463
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent              0.90        604 0.6092  2.0941  -0.6195         12.5344
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent              0.95        604 0.3118  1.1867  -0.4914          8.8998
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent              1.00        604 0.2621  1.0650  -0.3811          6.1031
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent              1.05        604 0.2597  0.9673  -0.2027          6.3119
    HO_C63ATM1_P63ATM1__HI_C84ATM  original         Deep RL agent              1.10        604 0.2369  0.8679  -0.1512          9.1463
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)              0.90        604 0.7916  2.1959  -0.7324         12.5344
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)              0.95        604 0.3895  1.3520  -0.5363          8.8998
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)              1.00        604 0.2863  1.2247  -0.3584          6.1031
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)              1.05        604 0.2956  1.0457  -0.1853          6.3119
    HO_C63ATM1_P63ATM1__HI_C84ATM  original Deep RL agent (no IV)              1.10        604 0.2609  0.9000  -0.1464          9.1463