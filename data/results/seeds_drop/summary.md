# Seed repetitions: full vs no-IV deep agent

diff = no-IV minus full (positive: IV information helps). seed-t CI: t-interval over seeds; boot CI: bootstrap over test paths / inception days of the seed-averaged difference.

   simulator                           problem  option cost %     evaluation criterion  full mean  full sd  no_iv mean  no_iv sd  diff mean  diff seed-t CI low  diff seed-t CI high  diff boot CI low  diff boot CI high  seeds IV helps (diff > 0)  seeds IV helps significantly  seeds IV hurts significantly
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     3.9316   0.7525      3.6147    0.7309    -0.3169             -1.5554               0.9216           -1.3749             0.2852                          2                             1                             0
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     1.0030   0.0685      1.1061    0.1269     0.1031             -0.1066               0.3129            0.0232             0.1928                          3                             3                             0
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     1.0555   0.0623      1.1953    0.0927     0.1398              0.0210               0.2586            0.0298             0.2935                          5                             2                             0
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     2.8258   0.2205      2.7111    0.1128    -0.1146             -0.5153               0.2860           -0.2469             0.0018                          1                             1                             2
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     2.6818   0.1943      2.7211    0.0875     0.0393             -0.2401               0.3187           -0.0160             0.4283                          3                             3                             0
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     1.9082   0.0779      1.9082    0.1285    -0.0000             -0.2078               0.2077           -0.0435             0.0365                          2                             2                             3
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     1.6939   0.0334      1.7689    0.1216     0.0750             -0.1008               0.2508           -0.0033             0.1402                          4                             2                             1
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     2.8631   0.2244      2.9069    0.2831     0.0438             -0.4211               0.5087           -0.1118             0.2504                          3                             2                             2
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     1.0254   0.0773      1.0123    0.0906    -0.0131             -0.1554               0.1292           -0.0706             0.0523                          3                             0                             1
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     1.0644   0.0288      1.0803    0.1270     0.0160             -0.1671               0.1991           -0.0477             0.0878                          2                             1                             0
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     2.5342   0.1603      2.6031    0.2494     0.0689             -0.1728               0.3106           -0.0274             0.1875                          4                             1                             1
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     2.6682   0.1537      2.6161    0.1600    -0.0521             -0.2238               0.1197           -0.0733             0.0499                          2                             1                             1
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     1.8021   0.0575      1.8593    0.0998     0.0572             -0.1254               0.2398            0.0000             0.1327                          3                             1                             1
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     1.6650   0.1145      1.6875    0.1745     0.0225             -0.2103               0.2553           -0.0174             0.0507                          2                             1                             2


## Per seed

   simulator                           problem  option cost %     evaluation criterion  seed   full  no_iv    diff  diff CI low  diff CI high
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     0 3.0867 3.3470  0.2603      -0.0133        0.6640
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     1 3.9929 4.8405  0.8476       0.0625        2.0404
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     2 3.2473 3.1709 -0.0763      -0.3848        0.1444
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     3 4.6407 3.6993 -0.9415      -3.2254        0.3259
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     4 4.6906 3.0158 -1.6747      -5.4313        0.3105
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     0 1.0719 1.0421 -0.0299      -0.1385        0.0887
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     1 0.9485 1.2814  0.3329       0.0443        0.6429
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     2 1.0546 1.1552  0.1006       0.0115        0.2085
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     3 0.9144 1.1103  0.1960       0.0511        0.3928
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     4 1.0254 0.9413 -0.0841      -0.1923        0.0257
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     0 1.1354 1.1742  0.0387      -0.0613        0.1649
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     1 1.0326 1.2704  0.2378      -0.0132        0.5126
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     2 1.1049 1.2861  0.1812       0.0251        0.4024
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     3 0.9867 1.1920  0.2053       0.0336        0.4652
   wrds_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     4 1.0178 1.0537  0.0359      -0.0615        0.1350
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     0 3.1217 2.5362 -0.5856      -0.9550       -0.2642
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     1 2.8767 2.7895 -0.0872      -0.2465        0.0582
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     2 2.8600 2.6836 -0.1763      -0.3905       -0.0164
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     3 2.7590 2.7200 -0.0390      -0.2180        0.0967
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     4 2.5115 2.8264  0.3149       0.1859        0.4699
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     0 2.3710 2.7023  0.3313       0.1215        0.6030
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     1 2.6230 2.7650  0.1420       0.0294        0.6090
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     2 2.8622 2.6189 -0.2433      -0.3153        0.1554
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     3 2.7916 2.6733 -0.1183      -0.2111        0.3645
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     4 2.7614 2.8461  0.0848       0.0043        0.4746
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     0 1.8185 2.0252  0.2067       0.1294        0.2999
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     1 2.0225 1.9384 -0.0841      -0.1495       -0.0313
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     2 1.9428 1.8256 -0.1172      -0.2827       -0.0045
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     3 1.8688 2.0217  0.1530       0.0754        0.2382
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     4 1.8885 1.7301 -0.1585      -0.2350       -0.0991
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     0 1.6598 1.7429  0.0831      -0.0444        0.2066
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     1 1.7128 1.8310  0.1181      -0.0301        0.2243
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     2 1.6988 1.8667  0.1680       0.0702        0.2476
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     3 1.6611 1.8361  0.1749       0.1072        0.2316
   wrds_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     4 1.7368 1.5675 -0.1692      -0.2625       -0.0986
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     0 2.8155 3.2514  0.4360       0.0175        1.2314
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     1 2.6770 2.5663 -0.1107      -0.2199       -0.0186
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     2 2.8564 3.1298  0.2735       0.1324        0.4238
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     3 3.2437 2.7212 -0.5225      -0.8177       -0.2707
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN      simulated       MSE     4 2.7229 2.8658  0.1429      -0.0976        0.3439
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     0 0.9108 1.0061  0.0953      -0.1050        0.3066
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     1 1.1060 0.9094 -0.1966      -0.3385       -0.0465
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     2 1.0321 1.0373  0.0052      -0.1807        0.2227
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     3 1.0831 1.1492  0.0661      -0.1244        0.2819
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN   backtest ATM       MSE     4 0.9950 0.9593 -0.0357      -0.1954        0.1277
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     0 1.0615 1.1143  0.0528      -0.1840        0.2968
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     1 1.1098 1.0016 -0.1083      -0.2549        0.0314
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     2 1.0305 1.2862  0.2557       0.0802        0.4717
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     3 1.0541 0.9702 -0.0839      -0.2341        0.0477
wrds_sp_2022 HO_C63ATM1_P63ATM1__HI_underlying            NaN backtest +-10%       MSE     4 1.0658 1.0294 -0.0364      -0.2104        0.1307
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     0 2.7227 2.5288 -0.1939      -0.3646       -0.0438
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     1 2.6739 3.0253  0.3514       0.0936        0.6793
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     2 2.4235 2.4991  0.0755      -0.1097        0.3208
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     3 2.5020 2.5917  0.0897      -0.0567        0.2671
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0      simulated    CVaR95     4 2.3486 2.3705  0.0218      -0.0854        0.1154
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     0 2.5539 2.4636 -0.0902      -0.1796        0.4072
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     1 2.8757 2.8083 -0.0674      -0.1363        0.1203
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     2 2.7402 2.4840 -0.2562      -0.2797       -0.1725
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     3 2.6843 2.7635  0.0792      -0.2663        0.2300
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            2.0   backtest ATM    CVaR95     4 2.4866 2.5609  0.0743       0.0088        0.2265
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     0 1.8740 1.7924 -0.0816      -0.1702       -0.0042
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     1 1.7287 2.0312  0.3025       0.2240        0.3916
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     2 1.7785 1.7883  0.0097      -0.1071        0.1575
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     3 1.8444 1.8330 -0.0114      -0.1189        0.1122
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5      simulated    CVaR95     4 1.7849 1.8516  0.0668      -0.0087        0.1588
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     0 1.4749 1.5542  0.0793      -0.0238        0.1610
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     1 1.6761 1.9927  0.3166       0.2074        0.3932
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     2 1.6802 1.6313 -0.0489      -0.1157        0.0032
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     3 1.7823 1.6072 -0.1751      -0.2509       -0.0908
wrds_sp_2022     HO_C63ATM1_P63ATM1__HI_C84ATM            0.5 backtest +-10%    CVaR95     4 1.7117 1.6523 -0.0594      -0.1402       -0.0038