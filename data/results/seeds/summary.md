# Seed repetitions: full vs no-IV deep agent

diff = no-IV minus full (positive: IV information helps). seed-t CI: t-interval over seeds; boot CI: bootstrap over test paths / inception days of the seed-averaged difference.

   simulator                           problem  option cost %     evaluation criterion  full mean  full sd  no_iv mean  no_iv sd  diff mean  diff seed-t CI low  diff seed-t CI high  diff boot CI low  diff boot CI high  seeds IV helps (diff > 0)  seeds IV helps significantly  seeds IV hurts significantly
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     4.0080   0.6587      7.6657    8.7536     3.6577             -7.5536              14.8690            0.3011            10.2185                          2                             2                             0
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     0.9516   0.0459      1.0765    0.0706     0.1249              0.0344               0.2154           -0.0052             0.3110                          5                             2                             0
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     0.9924   0.0477      1.2632    0.2220     0.2709             -0.0011               0.5428            0.0576             0.5866                          5                             4                             0
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     1.5066   0.0496      1.5507    0.1728     0.0441             -0.1533               0.2415            0.0204             0.0686                          2                             1                             2
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     1.1341   0.0532      1.1386    0.1358     0.0045             -0.1435               0.1526           -0.0136             0.0378                          1                             0                             1
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     1.1396   0.0307      1.2166    0.1115     0.0770             -0.0854               0.2394            0.0629             0.0915                          4                             3                             1
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     0.8376   0.0261      0.8558    0.1081     0.0183             -0.1357               0.1723           -0.0150             0.0487                          2                             2                             2
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     2.7097   0.3372      2.8762    0.5134     0.1665             -0.7971               1.1300            0.0476             0.2839                          3                             2                             2
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     0.8922   0.0492      1.0871    0.1602     0.1948              0.0020               0.3877            0.0544             0.3620                          5                             1                             0
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     0.8758   0.0388      1.2134    0.2996     0.3376             -0.0045               0.6796            0.1321             0.6083                          5                             4                             0
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     1.4333   0.0689      1.3392    0.0429    -0.0940             -0.1374              -0.0507           -0.1217            -0.0587                          0                             0                             3
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     1.1271   0.0602      1.0816    0.0519    -0.0456             -0.1468               0.0556           -0.1031             0.0101                          1                             0                             2
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     1.1426   0.1419      1.0471    0.0513    -0.0955             -0.2286               0.0376           -0.1149            -0.0740                          0                             0                             3
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     0.8854   0.0736      0.8266    0.0549    -0.0588             -0.1029              -0.0148           -0.0906            -0.0268                          0                             0                             3


## Per seed

   simulator                           problem  option cost %     evaluation criterion  seed   full   no_iv    diff  diff CI low  diff CI high
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     0 4.5601  3.3248 -1.2352      -3.9493        0.1791
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     1 3.5702 23.0978 19.5277       0.5910       57.0919
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     2 4.7556  2.6180 -2.1376      -6.4194        0.0106
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     3 3.9701  6.3420  2.3719       0.6535        5.0687
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     4 3.1841  2.9459 -0.2382      -1.5255        0.6534
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     0 0.9042  1.1272  0.2230       0.0882        0.3862
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     1 0.9430  1.0464  0.1034      -0.2277        0.5172
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     2 0.9200  1.0477  0.1277       0.0365        0.2533
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     3 1.0205  1.1690  0.1485      -0.0869        0.4589
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     4 0.9705  0.9923  0.0218      -0.0422        0.1039
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     0 1.0446  1.1480  0.1034       0.0002        0.2015
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     1 1.0117  1.4725  0.4608      -0.0145        1.1802
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     2 0.9157  1.1006  0.1849       0.0694        0.3398
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     3 0.9875  1.5334  0.5460       0.0953        1.2218
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     4 1.0023  1.0616  0.0593       0.0017        0.1344
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     0 1.5812  1.5398 -0.0414      -0.0696       -0.0123
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     1 1.4988  1.4429 -0.0560      -0.0937       -0.0174
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     2 1.4606  1.4438 -0.0169      -0.0868        0.0656
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     3 1.5266  1.8516  0.3250       0.2744        0.3855
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     4 1.4656  1.4755  0.0099      -0.0119        0.0328
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     0 1.2010  1.1192 -0.0818      -0.1695        0.0280
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     1 1.1313  1.1021 -0.0293      -0.1748        0.0910
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     2 1.1179  1.0551 -0.0629      -0.0924       -0.0245
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     3 1.1621  1.3747  0.2126      -0.0638        0.4591
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     4 1.0579  1.0419 -0.0160      -0.1093        0.0743
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     0 1.1321  1.1733  0.0411      -0.0025        0.0822
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     1 1.1171  1.1784  0.0612       0.0323        0.0913
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     2 1.1914  1.1373 -0.0541      -0.0980       -0.0049
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     3 1.1167  1.4136  0.2969       0.2449        0.3479
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     4 1.1406  1.1805  0.0400       0.0203        0.0594
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     0 0.8409  0.7805 -0.0604      -0.1033       -0.0221
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     1 0.8287  0.8717  0.0429       0.0290        0.0577
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     2 0.8810  0.7981 -0.0829      -0.1693       -0.0039
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     3 0.8149  1.0382  0.2233       0.1180        0.3220
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     4 0.8222  0.7907 -0.0315      -0.0750        0.0198
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     0 2.5437  2.6184  0.0747      -0.0376        0.1995
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     1 2.3911  3.5684  1.1772       0.8360        1.6327
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     2 3.2734  2.4641 -0.8093      -1.3094       -0.4203
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     3 2.6203  3.2766  0.6563       0.3957        0.9728
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     4 2.7202  2.4537 -0.2665      -0.4402       -0.1226
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     0 0.9486  1.0078  0.0592      -0.0877        0.2354
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     1 0.9239  1.3698  0.4458      -0.0222        1.0726
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     2 0.8200  1.0607  0.2407       0.0183        0.4713
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     3 0.8935  1.0060  0.1125      -0.1096        0.3311
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     4 0.8752  0.9911  0.1159      -0.0470        0.3088
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     0 0.8979  1.0505  0.1525      -0.0432        0.4020
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     1 0.9202  1.7248  0.8047       0.2681        1.5299
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     2 0.8169  1.0531  0.2361       0.0121        0.4933
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     3 0.8786  1.2368  0.3582       0.1346        0.6506
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     4 0.8655  1.0017  0.1363       0.0437        0.2488
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     0 1.4129  1.3265 -0.0864      -0.1172       -0.0526
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     1 1.4601  1.3322 -0.1278      -0.1706       -0.0849
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     2 1.3885  1.3019 -0.0866      -0.1606        0.0113
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     3 1.3656  1.3224 -0.0432      -0.0792        0.0004
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     4 1.5394  1.4132 -0.1262      -0.1642       -0.0915
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     0 1.1308  1.0529 -0.0779      -0.1778        0.0157
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     1 1.0992  1.1660  0.0668      -0.0240        0.1600
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     2 1.0858  1.0286 -0.0572      -0.0970       -0.0305
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     3 1.0898  1.0823 -0.0075      -0.0625        0.0351
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     4 1.2300  1.0780 -0.1520      -0.3157       -0.0022
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     0 1.0501  1.0424 -0.0078      -0.0296        0.0136
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     1 1.0369  0.9981 -0.0388      -0.0726       -0.0023
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     2 1.2095  1.0178 -0.1917      -0.2396       -0.1361
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     3 1.0538  1.0453 -0.0085      -0.0339        0.0206
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     4 1.3627  1.1321 -0.2306      -0.2653       -0.1966
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     0 0.8634  0.8215 -0.0419      -0.0840        0.0063
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     1 0.8044  0.7805 -0.0239      -0.0550        0.0077
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     2 0.9089  0.7977 -0.1112      -0.2351       -0.0016
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     3 0.8513  0.8124 -0.0389      -0.0618       -0.0192
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     4 0.9991  0.9208 -0.0783      -0.1368       -0.0126