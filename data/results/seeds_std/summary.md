# Seed repetitions: full vs no-IV deep agent

diff = no-IV minus full (positive: IV information helps). seed-t CI: t-interval over seeds; boot CI: bootstrap over test paths / inception days of the seed-averaged difference.

simulator                           problem  option cost %     evaluation criterion  full mean  full sd  no_iv mean  no_iv sd  diff mean  diff seed-t CI low  diff seed-t CI high  diff boot CI low  diff boot CI high  seeds IV helps (diff > 0)  seeds IV helps significantly  seeds IV hurts significantly
wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     3.1608   0.1993      2.8900    0.1775    -0.2708             -0.5059              -0.0357           -0.8433             0.0785                          0                             0                             0
wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     1.0225   0.0665      1.0924    0.0328     0.0700              0.0029               0.1371           -0.0221             0.1634                          5                             1                             0
wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     3.0638   0.4873      3.0673    1.0570     0.0035             -1.3034               1.3104           -0.1092             0.1189                          2                             2                             2
wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     1.4893   0.0862      1.6003    0.1424     0.1110             -0.1302               0.3521            0.0859             0.1363                          4                             4                             1
wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     1.1017   0.1321      1.2559    0.2218     0.1542             -0.1866               0.4951            0.0136             0.2482                          4                             3                             1
wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     1.1048   0.0344      1.1159    0.0553     0.0111             -0.0905               0.1126           -0.0062             0.0260                          2                             1                             1
wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     0.9848   0.1849      1.0575    0.1145     0.0726             -0.1991               0.3444            0.0478             0.0994                          4                             3                             1


## Per seed

simulator                           problem  option cost %     evaluation criterion  seed   full  no_iv    diff  diff CI low  diff CI high
wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     0 3.3293 2.8847 -0.4446      -1.3770        0.0996
wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     1 3.0339 2.9077 -0.1262      -0.3247        0.0186
wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     2 3.2661 2.7575 -0.5085      -1.5508        0.0468
wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     3 3.3025 3.1747 -0.1278      -0.6905        0.3707
wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     4 2.8723 2.7253 -0.1470      -0.4560        0.0565
wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     0 0.9129 1.0738  0.1609       0.0245        0.3108
wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     1 1.0522 1.0786  0.0265      -0.0903        0.1447
wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     2 1.0216 1.0930  0.0714      -0.0024        0.1540
wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     3 1.0351 1.0681  0.0330      -0.1084        0.1768
wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     4 1.0905 1.1487  0.0582      -0.0665        0.1768
wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     0 3.1251 2.2956 -0.8295      -1.1220       -0.5309
wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     1 3.0154 3.0032 -0.0122      -0.1454        0.1051
wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     2 3.8302 4.1405  0.3104       0.0884        0.5427
wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     3 2.8370 1.7891 -1.0480      -1.4464       -0.7247
wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     4 2.5114 4.1083  1.5969       1.1708        2.0562
wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     0 1.4350 1.4967  0.0618       0.0376        0.0856
wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     1 1.4450 1.5616  0.1166       0.0756        0.1614
wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     2 1.4790 1.8033  0.3242       0.2599        0.3847
wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     3 1.6407 1.4564 -0.1844      -0.2288       -0.1408
wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     4 1.4469 1.6835  0.2366       0.1992        0.2744
wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     0 1.0230 1.1679  0.1449      -0.0484        0.2507
wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     1 1.0263 1.1649  0.1385       0.0328        0.1845
wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     2 1.1474 1.6226  0.4752       0.1298        0.6774
wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     3 1.3140 1.0424 -0.2716      -0.3583       -0.1414
wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     4 0.9980 1.2820  0.2840       0.1716        0.3836
wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     0 1.1617 1.0717 -0.0900      -0.1177       -0.0616
wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     1 1.0712 1.2050  0.1338       0.1096        0.1565
wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     2 1.1064 1.0971 -0.0093      -0.0347        0.0149
wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     3 1.0979 1.1314  0.0335      -0.0048        0.0627
wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     4 1.0869 1.0743 -0.0126      -0.0358        0.0098
wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     0 0.9140 1.0849  0.1709       0.1213        0.2110
wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     1 0.9179 1.0613  0.1434       0.0271        0.2809
wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     2 0.8659 0.8931  0.0272      -0.0263        0.0807
wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     3 1.3135 1.0351 -0.2784      -0.3718       -0.1708
wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     4 0.9129 1.2130  0.3001       0.2062        0.3914